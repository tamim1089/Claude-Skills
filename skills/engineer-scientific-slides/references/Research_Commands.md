# Research commands

Use these with the research workflow in the design manual. Python 3.10+ and network access are required. Discovery retrieves metadata. Acquisition saves PDF files from a reviewed input list.

## Search Crossref

```sh
python3 scripts/research.py discover \
  --query "centrifugal pump system curve throttling" \
  --query "centrifugal pump operating point measurement" \
  --limit-per-query 75 \
  --output research/crossref.jsonl
```

Set `--mailto` to a contact you can use for API access if appropriate. Keep independent search notes for the other indexes, archives, standards, books and web searches. Crossref results contain DOI, title, year, type, landing URL and query matches. They are leads. Read the original material before using it as support.

## Find open full-text leads

```sh
python3 scripts/research.py openalex \
  --query "wind tunnel schlieren X-59" \
  --query "sonic boom CFD experimental validation" \
  --limit-per-query 100 \
  --output research/open-access.jsonl
```

The records include possible PDF locations and license hints. Open the landing page and check relevance, public access, version and rights before copying a record into the reviewed input for acquisition. Use your own `OPENALEX_API_KEY` environment variable if you need to go beyond the first page per query.

## Save reviewed PDFs

Make a UTF-8 JSON Lines file with one source per line. Required fields are `id`, `url`, `source_url` and `access_basis`. Use a direct PDF URL from the permitted publisher or repository, the canonical landing URL, and a factual note on why the download is permitted. Use a stable local ID. Optional fields include `title` and `doi`.

```json
{"id":"doe-pump","title":"Improving Pumping System Performance","url":"https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf","source_url":"https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf","access_basis":"Public report served by the U.S. Department of Energy"}
```

```sh
python3 scripts/research.py fetch research/reviewed-pdfs.jsonl \
  --directory research/pdfs \
  --output research/acquisition.jsonl \
  --workers 4
```

By default the fetch command keeps each PDF at or below 64 MiB. Override that bound for a justified book or large report. The command keeps existing valid local PDFs, records a SHA-256 hash, and writes a status per candidate. Give a different ID to a different edition, revision, or URL whose content you need to keep separately. Retries cover transient connection and server errors. Review failures and use the publisher landing page or another authorized copy where available.

Record whether you read the full item or a specific section and which claim it supports. Keep metadata, access, downloads, source inspection and citation counts distinct. Acquire non-PDF sources with the relevant provider's approved route.
