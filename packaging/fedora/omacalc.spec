Name:           omacalc
Version:        0.4.2
Release:        1%{?dist}
Summary:        Qt Quick desktop calculator

# The executable embeds the iA Writer Mono fonts.
License:        MIT AND OFL-1.1-RFN
URL:            https://github.com/omacom/omacalc
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  cmake >= 3.21
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel

Requires:       hicolor-icon-theme
# QML imports are loaded at runtime.
Requires:       qt6-qtdeclarative%{?_isa}
Requires:       xdg-desktop-portal

%description
Omacalc is a desktop calculator written in Qt Quick and C++. It follows
the Omarchy theme when available and supports system dark and light modes.

%prep
%autosetup

%build
%cmake -G "Unix Makefiles"
%cmake_build

%install
# Upstream CMake builds the executable without defining install targets.
install -Dpm 0755 %{_vpath_builddir}/omacalc %{buildroot}%{_bindir}/omacalc
desktop-file-install --dir=%{buildroot}%{_datadir}/applications pkgbuild/omacalc.desktop
install -Dpm 0644 pkgbuild/omacalc.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/omacalc.svg

%check
%ctest --output-on-failure

%files
%license LICENSE fonts/OFL.txt
%doc README.md
%{_bindir}/omacalc
%{_datadir}/applications/omacalc.desktop
%{_datadir}/icons/hicolor/scalable/apps/omacalc.svg
