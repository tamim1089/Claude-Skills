#!/usr/bin/env python3
"""Find real footage or pictures with their licences, in five open archives at once.

    python3 find.py out_folder video "astronaut floating station" "weightless water bubble"
    python3 find.py out_folder image "pyramidal neuron"

Give two or three wordings of two or three words each. Every word must match, and archives use their own names for things.
Writes found.json and sheet.jpg (numbered thumbnails). Look at the sheet, then open the item's own page and read its licence before using it."""
import io, json, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
UA = {"User-Agent": "TeachingFilmFinder/1.0 (educational)"}
q, N = urllib.parse.quote, 12


def get(url, raw=False):
    for wait in (3, 8, 0):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=12) as r: b = r.read(8_000_000)
            d = b if raw else json.loads(b)
            if raw or "error" not in d: return d
            err = d["error"].get("code", "error") if isinstance(d["error"], dict) else str(d["error"])
        except Exception as e: err = str(e)[:80]
        if wait: time.sleep(wait)
    raise RuntimeError(err)


def use(l):
    l = l.lower()
    if re.search(r"public domain|publicdomain|\bpdm\b|cc0|/zero/|^pd", l): return "free"
    if re.search(r"\bnd\b|-nd|noderiv", l): return "no edits allowed"
    if re.search(r"\bnc\b|-nc|noncommercial", l): return "non-commercial only"
    if re.search(r"\bby\b|by-sa|attribution|/by/", l): return "free with credit"
    return "free, credit NASA" if l.startswith("nasa") else "check licence"


def item(where, title, page, file, thumb, by, licence, note=""):
    return dict(where=where, title=re.sub(r"<[^>]+>|\s+", " ", title or "")[:120].strip(), page=page, file=file, thumb=thumb, by=re.sub(r"<[^>]+>|\s+", " ", by or "")[:80].strip(), licence=licence, use=use(licence), note=note)


def commons(kind, s):
    f = "filetype:video" if kind == "video" else "filetype:bitmap|drawing"
    d = get(f"https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit={N}&gsrsearch={q(f + ' ' + s)}&prop=imageinfo&iiprop=url&iiurlwidth=320&iiextmetadatafilter=LicenseShortName|Artist&iiprop=url|extmetadata")
    for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
        i = p["imageinfo"][0]; m = i.get("extmetadata", {})
        yield item("Wikimedia Commons", p["title"][5:], i["descriptionurl"], i["url"], i.get("thumburl"), m.get("Artist", {}).get("value"), m.get("LicenseShortName", {}).get("value", "not stated"))


def archive(kind, s):
    d = get(f"https://archive.org/advancedsearch.php?q={q(f'mediatype:({chr(34)}movies{chr(34)}) AND ({s}) AND (licenseurl:* OR collection:prelinger OR collection:nasa)' if kind == 'video' else f'mediatype:image AND ({s}) AND licenseurl:*')}&fl[]=identifier&fl[]=title&fl[]=licenseurl&fl[]=creator&fl[]=collection&rows={N}&output=json")
    for x in d["response"]["docs"]:
        c, i = x.get("collection", []), x["identifier"]; by = x.get("creator", ""); by = ", ".join(by) if isinstance(by, list) else by
        r = item("Internet Archive", x.get("title", i), f"https://archive.org/details/{i}", f"https://archive.org/download/{i}", f"https://archive.org/services/img/{i}", by, x.get("licenseurl", "not stated"), "" if {"prelinger", "nasa"} & set(c) else "licence is only what the uploader said")
        if r["note"] and r["use"].startswith("free"): r["use"] = "check licence"
        yield r


def nasa(kind, s):
    for x in get(f"https://images-api.nasa.gov/search?media_type={kind}&page_size={N}&q={q(s)}")["collection"]["items"]:
        d = x["data"][0]
        yield item("NASA", d["title"], f"https://images.nasa.gov/details/{q(d['nasa_id'])}", x["href"], next((l["href"] for l in x.get("links", []) if l.get("render") == "image"), None), d.get("center", "NASA"), "NASA media rules", "free for teaching with credit to NASA, unless the item names another owner")


def openverse(kind, s):
    if kind == "image":
        for x in get(f"https://api.openverse.org/v1/images/?page_size={N}&q={q(s)}")["results"]:
            if x["source"] == "wikimedia": continue        # already asked directly
            yield item("Openverse", x["title"], x["foreign_landing_url"], x["url"], x["thumbnail"], x["creator"], f"{x['license']} {x['license_version'] or ''}")


def wellcome(kind, s):
    if kind == "image":
        for x in get(f"https://api.wellcomecollection.org/catalogue/v2/images?pageSize={N}&query={q(s)}")["results"]:
            l = x["locations"][0]; u = l["url"].replace("/info.json", "")
            yield item("Wellcome Collection", x["source"]["title"], f"https://wellcomecollection.org/works/{x['source']['id']}/images?id={x['id']}", u + "/full/full/0/default.jpg", u + "/full/320,/0/default.jpg", l.get("credit"), l["license"]["label"])


def main():
    if len(sys.argv) < 4 or sys.argv[2] not in ("video", "image"): sys.exit(__doc__)
    from PIL import Image, ImageDraw, ImageFont
    out, kind, words = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]; out.mkdir(parents=True, exist_ok=True)
    def source(f):          # one archive at a time per thread, so no archive gets a burst from us
        got = []
        for s in words:
            try: got += list(f(kind, s))
            except Exception as e: print(f"{f.__name__}: NOT SEARCHED, no answer for '{s}' ({e})")
        return got
    with ThreadPoolExecutor(5) as ex: groups = list(ex.map(source, (commons, archive, nasa, openverse, wellcome)))
    seen, L = set(), []
    for n in range(max(map(len, groups), default=0)):
        for g in groups:
            if n < len(g) and g[n]["page"] not in seen: seen.add(g[n]["page"]); L.append(g[n])
    order = ["free", "free with credit", "free, credit NASA", "check licence", "non-commercial only", "no edits allowed"]; L = sorted(L, key=lambda x: order.index(x["use"]))[:60]
    def thumb(x):
        try: return Image.open(io.BytesIO(get(x["thumb"], True))).convert("RGB")
        except Exception: return None
    with ThreadPoolExecutor(6) as ex: T = list(ex.map(thumb, L))
    W, H, C = 300, 232, 6; font = ImageFont.load_default(15); S = Image.new("RGB", (W * C, H * max(1, -(-len(L) // C))), "#faf7f0"); d = ImageDraw.Draw(S)
    for i, (x, t) in enumerate(zip(L, T)):
        x["n"] = i + 1; a, b = i % C * W, i // C * H
        if t: t.thumbnail((W - 12, 180)); S.paste(t, (a + 6, b + 4))
        d.text((a + 6, b + 188), f"{i + 1}. {x['title'][:34]}\n{x['where'][:17]}, {x['use']}", "#191919", font)
    S.save(out / "sheet.jpg", quality=88); (out / "found.json").write_text(json.dumps(L, indent=1, ensure_ascii=False))
    print(f"{len(L)} found, " + ", ".join(f"{f}: {len(g)}" for f, g in zip(("Commons", "Archive", "NASA", "Openverse", "Wellcome"), groups)) + f"\nLook at {out / 'sheet.jpg'}")


if __name__ == "__main__": main()
