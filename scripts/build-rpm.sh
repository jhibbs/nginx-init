#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

if ! command -v rpmbuild >/dev/null 2>&1; then
  echo "rpmbuild not found. On Fedora:" >&2
  echo "  sudo dnf install -y rpm-build python3-devel python3-pip python3-setuptools python3-wheel python3-build" >&2
  exit 1
fi

TARBALL="$(./scripts/make-source-tarball.sh | sed -n 's/^Wrote: //p')"
if [[ -z "$TARBALL" ]]; then
  # fallback
  VERSION="$(PYTHONPATH=src python3 -c 'from nginx_init import __version__; print(__version__)')"
  TARBALL="nginx-init-${VERSION}.tar.gz"
fi

echo "Building RPM from $TARBALL ..."

# -ta builds from a source tarball that includes the spec in-tree.
# Our spec lives at packaging/rpm/nginx-init.spec; rpmbuild expects it under SPECS.
# The simplest cross-distro approach is to use the spec as the build entry point.

TOPDIR="$(pwd)/rpmbuild"
mkdir -p "$TOPDIR"/{BUILD,BUILDROOT,RPMS,SOURCES,SPECS,SRPMS}

cp -f "$TARBALL" "$TOPDIR/SOURCES/"
cp -f packaging/rpm/nginx-init.spec "$TOPDIR/SPECS/"

rpmbuild --define "_topdir $TOPDIR" -ba "$TOPDIR/SPECS/nginx-init.spec"

echo "Done. RPMS are under: $TOPDIR/RPMS"
