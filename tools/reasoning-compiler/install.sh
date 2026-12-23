#!/usr/bin/env bash
set -euo pipefail
here="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
bin="${RC_BIN_DIR:-$HOME/.local/bin}"
mkdir -p "$bin"
target="$bin/reasoning-compiler"
if [[ -e "$target" || -L "$target" ]]; then
  if [[ "$(readlink -f -- "$target" || true)" != "$here/compiler.py" ]]; then
    printf 'Refusing to overwrite %s. Choose RC_BIN_DIR or move the existing program.\n' "$target" >&2
    exit 1
  fi
else
  ln -s -- "$here/compiler.py" "$target"
fi
chmod u+x "$here/compiler.py"
printf 'Installed: %s\n' "$target"
printf 'If your PATH does not include %s, export PATH="%s:$PATH"\n' "$bin" "$bin"
"$target" --version
