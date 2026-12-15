#!/usr/bin/env bash
# slide-guard check: lint -> export PNGs -> rendered checks -> contact sheet -> print the PNG paths.
# Usage: check.sh <deck.md> [out-dir]
# Output goes to <deck dir>/.slide-guard/<deck name>/ by default (git-ignored by a local .gitignore).
# Exit 1 if lint finds errors or the export fails.
set -u
here="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
[ $# -ge 1 ] || { echo "usage: check.sh <deck.md> [out-dir]" >&2; exit 2; }
deck="$(readlink -f "$1")"
[ -f "$deck" ] || { echo "slide-guard: no such file: $1" >&2; exit 2; }
dir="$(dirname "$deck")"
name="$(basename "$deck" .md)"
if [ $# -ge 2 ]; then
  out="$(readlink -m "$2")"
else
  mkdir -p "$dir/.slide-guard" && printf '*\n' > "$dir/.slide-guard/.gitignore"
  out="$dir/.slide-guard/$name"
fi
status=0

echo "== 1. lint (source)"
node "$here/lint.mjs" --force "$deck" || status=1

# Slidev: the deck's own node_modules first, then parent folders, then PATH.
sv=""
d="$dir"
while :; do
  if [ -x "$d/node_modules/.bin/slidev" ]; then sv="$d/node_modules/.bin/slidev"; break; fi
  [ "$d" = "/" ] && break
  d="$(dirname "$d")"
done
[ -n "$sv" ] || sv="$(command -v slidev || true)"
if [ -z "$sv" ]; then
  echo "slide-guard: slidev not found in $dir/node_modules/.bin, its parents or PATH. Install it in the deck folder." >&2
  exit 1
fi

echo "== 2. export ($sv)"
rm -rf "$out" && mkdir -p "$out"
if ! (cd "$dir" && timeout 300 "$sv" export "$deck" --format png --output "$out" --timeout 60000 </dev/null) >"$out/export.log" 2>&1; then
  echo "slide-guard: export failed. Last lines of $out/export.log:" >&2
  tail -n 20 "$out/export.log" >&2
  exit 1
fi
mapfile -t pngs < <(ls "$out"/*.png 2>/dev/null | grep -E '/[0-9]+\.png$' | sort -V)
if [ "${#pngs[@]}" -eq 0 ]; then echo "slide-guard: export wrote no PNGs; see $out/export.log" >&2; exit 1; fi

echo "== 3. lint (rendered PNGs)"
node "$here/lint.mjs" --force "$deck" --png "$out" | grep -E '^(.*\.png:|slide-guard:)' || true

echo "== 4. contact sheet"
tile="1x"; [ "${#pngs[@]}" -gt 4 ] && tile="2x"
if command -v montage >/dev/null; then
  montage "${pngs[@]}" -tile "$tile" -geometry 960x540+8+8 -background '#9a9a9a' "$out/contact.png" && echo "$out/contact.png"
else
  echo "ImageMagick montage not found; skipping the contact sheet."
fi

echo "== 5. look at these (Read each PNG, then answer the checklist in $here/SKILL.md)"
printf '%s\n' "${pngs[@]}"
exit $status
