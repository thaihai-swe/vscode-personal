#!/usr/bin/env bash
# Link the Zed config in this repo to ~/.config/zed.
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source_dir="$repo/zed"
target="${XDG_CONFIG_HOME:-$HOME/.config}/zed"

if [ ! -d "$source_dir" ]; then
  echo "Missing $source_dir" >&2
  exit 1
fi

if [ -L "$target" ] && [ "$(readlink "$target")" = "$source_dir" ]; then
  echo "Already restored: $target -> $source_dir"
else
  if [ -e "$target" ] && [ ! -L "$target" ]; then
    backup="$target.backup-$(date '+%Y%m%d-%H%M%S')"
    mv "$target" "$backup"
    echo "Moved existing config to $backup"
  fi
  mkdir -p "$(dirname "$target")"
  ln -sfn "$source_dir" "$target"
  echo "Restored: $target -> $source_dir"
fi

cat <<'MSG'

Next steps:
  1. Install Zed if needed.
  2. Reinstall the html and nord extensions (cmd-shift-x).
  3. Restart Zed. It will use Nord Arctic (dark) and Zed Light (light).
MSG
