#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON_BIN="$ROOT_DIR/.venv/bin/python"

if [ ! -x "$PYTHON_BIN" ]; then
  echo "找不到專案內 Python：$PYTHON_BIN"
  echo "請先執行 scripts/check_env.sh 確認環境。"
  exit 1
fi

cd "$ROOT_DIR"

"$PYTHON_BIN" -m pytest