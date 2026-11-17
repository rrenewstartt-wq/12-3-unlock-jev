#!/usr/bin/env bash
# Make an episode's thumbnails: shoot thumbnail/thumb.html (3D still) → amber duotone with and without text.
#   bash scripts/thumbnail.sh episodes/ep01-somerton "73년" "이름 없던 남자"
set -euo pipefail
EP="$(cd "$1" && pwd)"; shift
HERE="$(cd "$(dirname "$0")" && pwd)"
PORT="${PORT:-8765}"
python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$EP" >/dev/null 2>&1 &
SRV=$!
trap 'kill $SRV 2>/dev/null' EXIT
sleep 1
NODE_PATH="$(npm root -g)" node "$HERE/shoot_thumb.cjs" "http://127.0.0.1:$PORT/thumbnail/thumb.html" "$EP/thumbnail/raw.png"
(cd "$EP" && python3 thumbnail/make_thumb.py "$@")
ls -la "$EP/thumbnail"
