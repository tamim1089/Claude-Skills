#!/bin/bash
# Wait for the free daily voice quota to reset (midnight Pacific = 08:00 UTC), then record and check the rest.
cd "$(dirname "$0")"
T=$(date -u -d "2026-12-20 08:03" +%s); now=$(date -u +%s); [ $T -gt $now ] && sleep $((T - now))
python3 rec.py 2 3 4 5 6 7
python3 -c "import cut; cut.main()" 2>&1 | grep -vE "^\s*$|Warning|warn"
ls -la s*.wav
