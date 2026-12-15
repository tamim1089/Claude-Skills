#!/usr/bin/env bash
# One image showing every page, for layout review.  Usage: contact_sheet.sh doc.pdf [out.png]
set -eu
pdf="$1"; out="${2:-${pdf%.pdf}-sheet.png}"
tmp="$(mktemp -d)"
pdftoppm -r 30 -png "$pdf" "$tmp/pg"
if command -v montage >/dev/null; then
  n=$(ls "$tmp"/pg-*.png | wc -l); cols=$(( n < 8 ? n : 8 ))
  montage "$tmp"/pg-*.png -tile "${cols}x" -geometry +4+4 "$out"
else
  cp "$(ls "$tmp"/pg-*.png | head -1)" "$out"; echo "montage not found: wrote first page only"
fi
rm -rf "$tmp"; echo "$out"
