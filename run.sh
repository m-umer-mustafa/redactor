#!/usr/bin/env sh
# The Redactor on macOS or Linux: sets itself up on the first run, then starts the app.
set -e
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then
  PY=""
  for v in python3.12 python3.11 python3.10 python3; do
    if command -v "$v" >/dev/null 2>&1; then PY="$v"; break; fi
  done
  [ -n "$PY" ] || { echo "Python 3.10-3.12 is needed: https://www.python.org/downloads/"; exit 1; }
  echo "First run: setting up The Redactor (about 600 MB, once)."
  "$PY" -m venv .venv
  .venv/bin/python -m pip install --upgrade pip >/dev/null
  .venv/bin/python -m pip install -r requirements.txt
  .venv/bin/python -m spacy download en_core_web_lg
  .venv/bin/python generate_demo_data.py >/dev/null 2>&1 || true
fi
exec .venv/bin/python main.py