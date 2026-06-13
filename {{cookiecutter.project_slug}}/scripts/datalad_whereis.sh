#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
  echo "usage: $0 <filename>" >&2
  exit 1
fi

git annex whereis "$1"
