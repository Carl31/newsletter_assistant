#!/usr/bin/env sh
# Picks whichever Python exists (python3 on Linux/macOS, python on Windows) and runs the guard.
PY=$(command -v python3 || command -v python) || exit 0
exec "$PY" "$(dirname "$0")/guard.py"
