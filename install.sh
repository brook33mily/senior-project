#!/usr/bin/env bash
set -e

echo "Installing P2E dependencies..."

if ! command -v brew &> /dev/null; then
  echo "Homebrew not found. Please install Homebrew first."
  exit 1
fi

brew install python ollama

python3 -m venv .venv
source .venv/bin/activate
pip install -U pip typer rich pygments pydantic

echo "Done."
