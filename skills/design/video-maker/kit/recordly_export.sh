#!/usr/bin/env bash
# Turn a .recordly project into a finished mp4, with no window on the desktop.
# usage: recordly_export.sh demo.recordly demo-final.mp4 [fps]
set -euo pipefail
app="${RECORDLY_DIR:-$HOME/University/CyberClub/recordly}"
project=$(realpath "$1"); out=$(realpath -m "$2"); fps="${3:-60}"
electron="$app/node_modules/electron/dist/electron"
[ -x "$electron" ] || { echo "Run 'npm ci' in $app first (about 1.5 GB)"; exit 1; }

# Work in a temporary folder: Recordly rewrites the project it opens, and this leaves the user's settings alone.
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
cp "$project" "$tmp/project.recordly"; rm -f "$out" "$out.report.json"

# A hidden screen has no WebGL by default and Recordly cannot draw without it. gl-egl uses the real graphics chip.
mkdir "$tmp/bin"
printf '#!/bin/sh\nexec "%s" --ozone-platform=x11 --use-angle=gl-egl "$@"\n' "$electron" > "$tmp/bin/electron"
chmod +x "$tmp/bin/electron"

# OZONE_PLATFORM=wayland is read only by Recordly, and stops it forcing a graphics mode its Electron no longer has.
# The empty XDG_RUNTIME_DIR means it cannot reach the real desktop.
cd "$app"
env -u WAYLAND_DISPLAY XDG_CONFIG_HOME="$tmp" XDG_RUNTIME_DIR="$tmp" XDG_SESSION_TYPE=x11 OZONE_PLATFORM=wayland \
  ELECTRON_OVERRIDE_DIST_PATH="$tmp/bin" RECORDLY_DISABLE_AUTO_UPDATES=1 RECORDLY_SMOKE_EXPORT=1 \
  RECORDLY_SMOKE_EXPORT_PROJECT="$tmp/project.recordly" RECORDLY_SMOKE_EXPORT_OUTPUT="$out" \
  RECORDLY_SMOKE_EXPORT_QUALITY=source RECORDLY_SMOKE_EXPORT_FPS="$fps" \
  timeout "${RECORDLY_TIMEOUT:-900}" xvfb-run -a -s "-screen 0 1920x1080x24" npx vite --config vite.config.ts \
  > "$out.log" 2>&1 || true

[ -s "$out" ] || { echo "Export failed, see $out.log"; cat "$out.report.json" 2>/dev/null; exit 1; }
rm -f "$out.log" "$out.report.json"
ffprobe -v error -select_streams v -show_entries stream=width,height,avg_frame_rate,duration -of default=nw=1 "$out"
