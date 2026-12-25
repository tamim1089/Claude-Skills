#!/usr/bin/env bash
# Which Colab GPUs can I get right now? Asks for each one at the same time and stops it at once.
# Usage: gpus.sh [T4 L4 G4 A100]
C=${COLAB:-$(command -v colab || echo ~/.local/bin/colab)}; W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
export COLAB_CLI_ASSIGN_RETRIES=0 COLAB_CLI_REQUEST_TIMEOUT=${WAIT:-15} COLUMNS=250
[ $# -gt 0 ] || set -- T4 L4 G4 A100
timeout 15 "$C" sessions </dev/null >"$W/before" 2>&1
for g in "$@"; do (
  hm=(); [ "$g" = A100 ] && hm=(--high-mem)
  timeout 60 "$C" --config "$W/$g.json" new -s "probe-$g" --gpu "$g" "${hm[@]}" </dev/null >"$W/$g" 2>&1
  if grep -q READY "$W/$g"; then
    timeout 30 "$C" --config "$W/$g.json" stop -s "probe-$g" </dev/null 2>&1 | grep -q terminated && echo "$g free (switched off again)" || echo "$g free, BUT IT DID NOT STOP: run colab sessions"
  elif grep -q "timed out" "$W/$g"; then echo "$g no answer in ${COLAB_CLI_REQUEST_TIMEOUT} s, probably full"
  else echo "$g no: $(grep -v Creating "$W/$g" | tr '\n' ' ' | cut -c1-160)"; fi ) & done; wait
echo "on before:"; grep -E "Hardware|No active" "$W/before"; echo "on now:"; timeout 15 "$C" sessions </dev/null 2>&1 | grep -E "Hardware|No active"
timeout 15 "$C" usage </dev/null 2>&1 | grep -iE "balance|rate"
