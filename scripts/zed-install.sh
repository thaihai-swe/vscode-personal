#!/usr/bin/env bash
set -euo pipefail
repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
target="${XDG_CONFIG_HOME:-$HOME/.config}/zed"

if [ -e "$target" ] && [ ! -L "$target" ]; then
  echo "Refusing to replace $target: it is a real directory, not a symlink." >&2
  echo "Move it aside first, then run this script again." >&2
  exit 1
fi

mkdir -p "$(dirname "$target")"
ln -sfn "$repo/zed" "$target"
printf 'Linked %s -> %s\n' "$target" "$repo/zed"
echo "Restart Zed, then reinstall the extensions listed in zed/README.md."
