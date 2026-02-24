#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

if ! command -v dpkg-buildpackage >/dev/null 2>&1; then
  echo "dpkg-buildpackage not found. On Debian/Ubuntu:" >&2
  echo "  sudo apt-get install -y build-essential devscripts debhelper-compat dh-python python3-all pybuild-plugin-pyproject" >&2
  exit 1
fi

echo "Building .deb (unsigned)..."
# Output artifacts are written to the parent directory
# -us -uc: do not sign source or changes
# -b: binary-only build (faster for iteration)
dpkg-buildpackage -us -uc -b

echo "Done. Look for .deb in the parent directory."
