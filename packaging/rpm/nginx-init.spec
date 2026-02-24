Name:           nginx-init
Version:        0.2.0
Release:        1%{?dist}
Summary:        Interactive CLI to generate Nginx server blocks
License:        MIT
URL:            https://example.invalid/nginx-init
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-build
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel

%description
A tiny interactive wizard that generates clean, production-ready Nginx server blocks
for static sites and reverse-proxy setups.

%prep
%autosetup -n %{name}-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m pip install --root %{buildroot} --prefix %{_prefix} --no-deps --no-index dist/*.whl

%files
%license LICENSE
%doc README.md
%{_bindir}/nginx-init
%{python3_sitelib}/nginx_init
%{python3_sitelib}/nginx_init-*.dist-info

%changelog
* Tue Feb 24 2026 Jason <jason@example.com> - 0.2.0-1
- Initial release.
