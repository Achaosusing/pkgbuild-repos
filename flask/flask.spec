Name:           flask
Version:        2.3
Release:        1%{?dist}
Summary:        Flask web framework meta package
License:        BSD
BuildArch:      noarch
Provides:       flask

%description
Flask meta package placeholder for openEuler image.

%install
mkdir -p %{buildroot}/usr/share/flask

%files
/usr/share/flask

%changelog
* Wed Nov 13 2025 AI Builder <builder@openeuler.org> - 2.3-1
- Added flask meta package.
