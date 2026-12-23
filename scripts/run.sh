#!/usr/bin/env bash
# Install the dependencies and launch the MarketPulse dashboard.
# Usage: bash scripts/run.sh
set -euo pipefail

# Always run from the repository root
cd "$(dirname "$0")/.."

# Create the virtual environment on first launch only
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

source .venv/bin/activate

echo "Installing dependencies..."
python -m pip install --quiet -r requirements.txt

echo "Starting MarketPulse on http://127.0.0.1:8050 (Ctrl+C to stop)"
python -m src.app.main
