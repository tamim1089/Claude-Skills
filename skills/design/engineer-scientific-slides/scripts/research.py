#!/usr/bin/env python3
"""Discover scholarly records and download reviewed public PDFs."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen


def request(url, email=None):
    agent = "ScientificSlideResearch/1.0"
    if email:
        agent += f" (mailto:{email})"
    return Request(url, headers={"User-Agent": agent})


def with_retry(action):
    for attempt in range(3):
        try:
            return action()
        except HTTPError as exc:
            if exc.code not in {429, 500, 502, 503, 504} or attempt == 2:
                raise
            delay = exc.headers.get("Retry-After", "")
            time.sleep(min(int(delay), 60) if delay.isdecimal() else 2**attempt)
        except (TimeoutError, URLError):
            if attempt == 2:
                raise
            time.sleep(2**attempt)


def write_jsonl(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    temporary.replace(path)


def discover(args):
    records = {}
    for query in dict.fromkeys(args.query):
        cursor = "*"
        reviewed = 0
        while reviewed < args.limit_per_query:
            page_size = min(args.limit_per_query - reviewed, 100)
            params = {"query.bibliographic": query, "rows": page_size, "cursor": cursor}
            if args.mailto:
                params["mailto"] = args.mailto
            url = "https://api.crossref.org/works?" + urlencode(params)

            def get_page():
                with urlopen(request(url, args.mailto), timeout=25) as response:
                    return json.load(response)["message"]

            page = with_retry(get_page)
            items = page["items"]
            for item in items:
                title = next(iter(item.get("title", [])), "")
                doi = item.get("DOI", "").lower()
                year = (item.get("issued", {}).get("date-parts") or [[None]])[0][0]
                key = doi or (re.sub(r"\W+", " ", title.casefold()).strip(), year)
                row = records.setdefault(key, {
                    "doi": doi, "title": title, "year": year, "type": item.get("type"),
                    "source_url": item.get("URL"), "status": "metadata", "queries": [],
                })
                if query not in row["queries"]:
                    row["queries"].append(query)
            reviewed += len(items)
            next_cursor = page.get("next-cursor")
            if len(items) < page_size or not next_cursor:
                break
            cursor = next_cursor
    write_jsonl(args.output, records.values())
    print(f"{len(records)} distinct metadata records written to {args.output}")


def openalex(args):
    records = {}
    api_key = os.environ.get("OPENALEX_API_KEY")
    if args.limit_per_query > 200 and not api_key:
        raise ValueError("Set OPENALEX_API_KEY to fetch more than one page per query")

    for query in dict.fromkeys(args.query):
        cursor = "*"
        reviewed = 0
        while reviewed < args.limit_per_query:
            page_size = min(args.limit_per_query - reviewed, 200)
            params = {
                "search": query, "filter": "is_oa:true", "per_page": page_size,
                "cursor": cursor,
                "select": "id,doi,display_name,publication_year,type,best_oa_location,open_access",
            }
            if api_key:
                params["api_key"] = api_key
            url = "https://api.openalex.org/works?" + urlencode(params)

            def get_page():
                with urlopen(request(url), timeout=25) as response:
                    return json.load(response)

            try:
                page = with_retry(get_page)
            except HTTPError as exc:
                raise ValueError(f"OpenAlex returned HTTP {exc.code}. Check access or try smaller batches.") from None
            items = page["results"]
            for item in items:
                location = item.get("best_oa_location") or {}
                doi = (item.get("doi") or "").removeprefix("https://doi.org/").lower()
                key = doi or item["id"]
                record = records.setdefault(key, {
                    "id": item["id"], "doi": doi, "title": item.get("display_name"),
                    "year": item.get("publication_year"), "type": item.get("type"),
                    "source_url": location.get("landing_page_url") or item["id"],
                    "pdf_candidate_url": location.get("pdf_url"), "license_hint": location.get("license"),
                    "oa_status": (item.get("open_access") or {}).get("oa_status"),
                    "status": "metadata", "queries": [],
                })
                if query not in record["queries"]:
                    record["queries"].append(query)
            reviewed += len(items)
            cursor = page["meta"].get("next_cursor")
            if len(items) < page_size or not cursor:
                break
    write_jsonl(args.output, records.values())
    print(f"{len(records)} distinct open-access leads written to {args.output}")


def reviewed_records(path):
    records = []
    ids = set()
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        item = json.loads(line)
        for key in ("id", "url", "source_url", "access_basis"):
            if not isinstance(item.get(key), str) or not item[key].strip():
                raise ValueError(f"Line {number} needs {key}")
        slug = item["id"]
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,95}", slug) or slug.casefold() in ids:
            raise ValueError(f"Line {number} needs a valid, unique id")
        ids.add(slug.casefold())
        for key in ("url", "source_url"):
            url = urlparse(item[key])
            if url.scheme not in {"http", "https"} or not url.hostname or url.username or url.password:
                raise ValueError(f"Line {number} needs a public web URL in {key}")
        records.append(item)
    return records


def digest(path):
    checksum = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            checksum.update(chunk)
    return checksum.hexdigest()


def has_pdf_header(data):
    return b"%PDF-" in data[:1024]


def fetch_one(item, directory, max_bytes):
    output = directory / (item["id"] + ".pdf")
    if output.exists():
        with output.open("rb") as handle:
            valid = has_pdf_header(handle.read(1024))
        if valid:
            return {**item, "status": "existing", "path": str(output), "sha256": digest(output)}
        return {**item, "status": "failed", "error": "Existing file has an invalid PDF header"}

    def download():
        temporary = None
        try:
            with urlopen(request(item["url"]), timeout=35) as response:
                first = response.read(65536)
                if not has_pdf_header(first):
                    raise ValueError("Response did not contain a PDF header")
                size = 0
                with tempfile.NamedTemporaryFile(dir=directory, delete=False) as handle:
                    temporary = Path(handle.name)
                    chunk = first
                    while chunk:
                        size += len(chunk)
                        if size > max_bytes:
                            raise ValueError(f"PDF exceeded the {max_bytes}-byte limit")
                        handle.write(chunk)
                        chunk = response.read(65536)
                expected = response.headers.get("Content-Length", "")
                if expected.isdecimal() and size != int(expected):
                    raise ValueError("Download length differs from Content-Length")
                temporary.replace(output)
                return {
                    **item, "status": "downloaded", "path": str(output), "bytes": size,
                    "sha256": digest(output), "resolved_url": response.geturl(),
                }
        finally:
            if temporary:
                temporary.unlink(missing_ok=True)

    try:
        return with_retry(download)
    except (OSError, ValueError) as exc:
        return {**item, "status": "failed", "error": str(exc)}


def fetch(args):
    records = reviewed_records(args.reviewed_list)
    args.directory.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        results = list(executor.map(
            lambda row: fetch_one(row, args.directory, args.max_mib * 1024 * 1024), records
        ))
    write_jsonl(args.output, results)
    counts = {status: sum(row["status"] == status for row in results) for status in ("downloaded", "existing", "failed")}
    print(f"PDF acquisition {counts}. Manifest written to {args.output}")
    return 1 if counts["failed"] else 0


def positive(value):
    integer = int(value)
    if integer < 1:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return integer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    search = commands.add_parser("discover")
    search.add_argument("--query", action="append", required=True)
    search.add_argument("--limit-per-query", type=positive, default=50)
    search.add_argument("--mailto")
    search.add_argument("--output", type=Path, required=True)
    search.set_defaults(run=discover)
    oa = commands.add_parser("openalex")
    oa.add_argument("--query", action="append", required=True)
    oa.add_argument("--limit-per-query", type=positive, default=100)
    oa.add_argument("--output", type=Path, required=True)
    oa.set_defaults(run=openalex)
    download = commands.add_parser("fetch")
    download.add_argument("reviewed_list", type=Path)
    download.add_argument("--directory", type=Path, required=True)
    download.add_argument("--output", type=Path, required=True)
    download.add_argument("--workers", type=positive, default=4)
    download.add_argument("--max-mib", type=positive, default=64)
    download.set_defaults(run=fetch)
    args = parser.parse_args()
    try:
        return args.run(args) or 0
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
