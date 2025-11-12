Name:           python3
Version:        3.9
Release:        1%{?dist}
Summary:        Meta package for Python3 environment
License:        MIT
BuildArch:      noarch
Provides:       python3

%description
Meta package for Python3 runtime environment placeholder.

%install
mkdir -p %{buildroot}/usr/share/python3

%files
/usr/share/python3

%changelog
* Wed Nov 13 2025 AI Builder <builder@openeuler.org> - 3.9-1
- Initial dummy package for dependency resolution.
