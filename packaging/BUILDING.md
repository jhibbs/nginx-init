# Building & Installing

This repo supports:
- pip install (wheel/sdist)
- Debian/Ubuntu `.deb` builds (apt-installable)
- RPM `.rpm` builds

## pip

From the repo root:

```bash
python -m pip install .
```

Build a wheel:

```bash
python -m pip install --upgrade build
python -m build
```

## Debian/Ubuntu (.deb)

The Debian packaging is in `debian/`.

1) Install build tools (package names vary by distro):

```bash
sudo apt-get update
sudo apt-get install -y build-essential devscripts debhelper-compat dh-python python3-all pybuild-plugin-pyproject
```

2) Build:

```bash
dpkg-buildpackage -us -uc
```

3) Install the resulting `.deb` from the parent directory:

```bash
sudo apt-get install ../nginx-init_*_all.deb
```

Note: `debian/control` contains placeholder Maintainer/Homepage values you may want to edit.

## RPM (.rpm)

An RPM spec is provided at `packaging/rpm/nginx-init.spec`.

Typical workflow (varies by distro):

```bash
# Create a source tarball named nginx-init-<version>.tar.gz
# (one simple way)
VERSION=0.2.0
git archive --format=tar.gz --prefix=nginx-init-$VERSION/ -o nginx-init-$VERSION.tar.gz HEAD

# Build
rpmbuild -ta nginx-init-$VERSION.tar.gz --define "_specdir $(pwd)/packaging/rpm"
```

Note: RPM build requirements and macros differ across Fedora/RHEL/openSUSE; adjust BuildRequires as needed.
