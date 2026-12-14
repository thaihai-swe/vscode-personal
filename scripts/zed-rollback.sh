#!/usr/bin/env bash
set -euo pipefail
exec python3 "$(dirname "$0")/lib/zed-sync.py" rollback "$@"
