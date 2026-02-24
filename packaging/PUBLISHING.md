# Publishing / Submitting Packages

This document covers how to publish `nginx-init` via:
- PyPI (pip)
- Debian/Ubuntu apt repos (`.deb`)
- RPM repos (`.rpm`) and common submission options

It intentionally does **not** include Certbot automation; Certbot is recommended for SSL/HTTPS but should manage its own Nginx changes.

## 1) PyPI (pip)

### Build

From the repo root:

```bash
python -m pip install -U pip build twine
python -m build
python -m twine check dist/*
```

Or use the helper scripts:
- `scripts/build-pip.ps1` (Windows)
- `scripts/build-pip.sh` (Linux)

### Upload

1) Create accounts on PyPI and TestPyPI.
2) Create an API token (recommended over password auth).
3) Upload:

TestPyPI:

```bash
python -m twine upload --repository testpypi dist/*
```

PyPI:

```bash
python -m twine upload dist/*
```

Notes:
- Consider configuring `~/.pypirc` for repository aliases.
- Consider enabling 2FA on PyPI.

## 2) Debian/Ubuntu (apt)

There isn’t a single “apt registry”. You typically pick one of these routes:

### Option A: Host your own apt repo (common for internal tools)

High-level flow:
1) Build `.deb` packages (see `scripts/build-deb.sh`).
2) Create a repository with a tool like `aptly` or `reprepro`.
3) Sign the repo metadata with GPG.
4) Host it (S3, nginx, GitHub Pages, etc.).
5) Provide installation instructions:

```bash
# Example structure (varies by repo tool)
# deb [signed-by=/usr/share/keyrings/yourrepo.gpg] https://your.repo.url stable main
sudo apt-get update
sudo apt-get install nginx-init
```

### Option B: Launchpad PPA (Ubuntu)

If you want users to install via `apt add-apt-repository ppa:...`:
1) Create a Launchpad account and upload your GPG key.
2) Ensure your source package builds cleanly on Launchpad.
3) Upload a signed source package (`.dsc` + `.changes`).

Launchpad requires more Debian-specific setup and signing; it’s great once you’re ready for a public Ubuntu distribution channel.

### Option C: Debian official repositories

This is the most rigorous path (packaging review + sponsorship/mentorship). It’s doable but has the highest process overhead.

### Files to edit before publishing

The Debian metadata currently includes placeholders you should update:
- `debian/control` (Maintainer/Homepage)
- `debian/changelog` (version and entry)

## 3) RPM (RedHat/Fedora/openSUSE)

### Option A: COPR (Fedora) / community build services

For a fast public RPM repository:
- Fedora COPR is commonly used for third-party RPM repos.

High-level flow:
1) Ensure `packaging/rpm/nginx-init.spec` matches your release.
2) Produce source tarballs (script: `scripts/make-source-tarball.sh`).
3) Configure the build service to build from your Git repo or source tarball.

### Option B: Fedora official repositories

This is similar to Debian official: packaging guidelines + review process + sponsorship.
Best if you want distribution-native availability.

### Self-hosted RPM repo

For internal environments, you can host your own RPM repo:
1) Build RPMs (script: `scripts/build-rpm.sh`).
2) Create repository metadata with `createrepo_c`.
3) Sign RPMs and/or repo metadata.
4) Host it behind HTTP.

### Files to edit before publishing

The RPM spec currently includes placeholder URL/packager values:
- `packaging/rpm/nginx-init.spec`

## Versioning / releases

Recommended workflow:
1) Bump version in `src/nginx_init/__init__.py` and `pyproject.toml`.
2) Update `debian/changelog` and `packaging/rpm/nginx-init.spec`.
3) Tag the release: `git tag vX.Y.Z`
4) Build and publish.
