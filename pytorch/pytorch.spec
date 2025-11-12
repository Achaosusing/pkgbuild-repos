Name:           pytorch
Version:        2.1
Release:        1%{?dist}
Summary:        PyTorch AI framework meta package
License:        MIT
BuildArch:      noarch
Provides:       pytorch

%description
Placeholder package for PyTorch runtime. The actual binary is installed from pip in post-install script.

%install
mkdir -p %{buildroot}/usr/share/pytorch

%files
/usr/share/pytorch

%changelog
* Wed Nov 13 2025 AI Builder <builder@openeuler.org> - 2.1-1
- Added pytorch meta package.
