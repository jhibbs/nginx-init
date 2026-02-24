#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

VERSION="$(PYTHONPATH=src python3 -c 'from nginx_init import __version__; print(__version__)')"
NAME="nginx-init"
OUT="${NAME}-${VERSION}.tar.gz"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "ERROR: must be run from a git checkout." >&2
  exit 1
fi

git archive --format=tar.gz --prefix="${NAME}-${VERSION}/" -o "$OUT" HEAD

echo "Wrote: $OUT"
