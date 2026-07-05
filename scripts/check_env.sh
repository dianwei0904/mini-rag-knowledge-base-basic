#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON_BIN="$ROOT_DIR/.venv/bin/python"

if [ ! -x "$PYTHON_BIN" ]; then
  echo "找不到專案內 Python：$PYTHON_BIN"
  echo "請先執行："
  echo "cd $ROOT_DIR"
  echo "uv venv --python 3.12"
  echo "source .venv/bin/activate"
  echo "uv pip install fastapi \"uvicorn[standard]\" pytest httpx"
  exit 1
fi

echo "Project root: $ROOT_DIR"
echo "Python executable: $PYTHON_BIN"
"$PYTHON_BIN" --version

"$PYTHON_BIN" - <<'PY'
import sys
from importlib.metadata import PackageNotFoundError, version

print(f"Runtime executable: {sys.executable}")

packages = ["fastapi", "uvicorn", "pytest", "httpx"]

for package in packages:
    try:
        print(f"{package}: {version(package)}")
    except PackageNotFoundError:
        raise SystemExit(f"Missing package: {package}")
PY

echo "環境檢查完成"