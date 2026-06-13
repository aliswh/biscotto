#!/usr/bin/env bash
set -euo pipefail

if ! command -v datalad >/dev/null 2>&1; then
  echo "datalad is required for this project template." >&2
  exit 1
fi

if ! command -v uv >/dev/null 2>&1; then
  echo "uv is required for this project template." >&2
  exit 1
fi

if [ ! -d ".datalad" ]; then
  datalad create --force -c text2git .
fi

git annex version
uv sync
uv run pre-commit install

if uv run hf auth whoami >/dev/null 2>&1; then
  echo "Hugging Face auth detected."
else
  echo "warning: no Hugging Face login detected. Run 'uv run hf auth login' if you need Hub access." >&2
fi

echo "Bootstrap complete."
