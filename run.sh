#!/bin/bash
set -e

SCRIPT_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "Starting Hello World Test Service"
echo "Directory: $(pwd)"
echo "Port: ${PORT:-8787}"

# Ensure Python output is unbuffered for proper log visibility
export PYTHONUNBUFFERED=1
python3 main.py
