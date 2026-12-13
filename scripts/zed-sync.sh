#!/usr/bin/env bash
set -euo pipefail
repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo"

git add zed
if git diff --cached --quiet -- zed; then
  echo "No Zed config changes to commit."
else
  git commit -m "chore(zed): sync config $(date '+%Y-%m-%d %H:%M')"
fi

branch="$(git branch --show-current)"
if git rev-parse --abbrev-ref --symbolic-full-name '@{u}' >/dev/null 2>&1; then
  git push
else
  git push -u origin "$branch"
fi
