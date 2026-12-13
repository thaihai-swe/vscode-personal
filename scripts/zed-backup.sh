#!/usr/bin/env bash
# Back up the live Zed config into this repo and push it.
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
live="${XDG_CONFIG_HOME:-$HOME/.config}/zed"
dest="$repo/zed"

same_dir() {
  [ -d "$1" ] && [ -d "$2" ] &&
    [ "$(cd "$1" && pwd -P)" = "$(cd "$2" && pwd -P)" ]
}

# If ~/.config/zed is not already this repo, copy the tracked config in.
if same_dir "$live" "$dest"; then
  echo "Live config already points at $dest"
else
  echo "Copying live config from $live"
  mkdir -p "$dest"
  for item in settings.json keymap.json tasks.json debug.json snippets; do
    if [ -e "$live/$item" ]; then
      cp -pR "$live/$item" "$dest/"
    fi
  done
  if [ -d "$live/themes" ]; then
    mkdir -p "$dest/themes"
    rsync -a --delete --exclude '.DS_Store' "$live/themes/" "$dest/themes/"
  fi
fi

cd "$repo"
git add zed

if git diff --cached --quiet -- zed; then
  echo "No Zed config changes to back up."
else
  git commit -m "chore(zed): backup config $(date '+%Y-%m-%d %H:%M')"
fi

if git remote get-url origin >/dev/null 2>&1; then
  branch="$(git branch --show-current)"
  if git rev-parse --abbrev-ref --symbolic-full-name '@{u}' >/dev/null 2>&1; then
    git push
  else
    git push -u origin "$branch"
  fi
else
  echo "No 'origin' remote configured; backup is committed locally only."
fi
