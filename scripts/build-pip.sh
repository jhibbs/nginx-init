#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

python3 -m pip install -U pip build twine >/dev/null

rm -rf dist/
python3 -m build
python3 -m twine check dist/*

echo "Built dist/*"
echo "Upload to TestPyPI: python3 -m twine upload --repository testpypi dist/*"
echo "Upload to PyPI:     python3 -m twine upload dist/*"
