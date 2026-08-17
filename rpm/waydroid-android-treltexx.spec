Name:           waydroid-android-treltexx
Version:        0.1.0
Release:        1
Summary:        Android 11 Waydroid bootstrap for Samsung Galaxy Note 4 treltexx
License:        MIT
URL:            https://github.com/edp17/waydroid-android-treltexx
ExclusiveArch:  armv7hl

Source0:        %{name}-%{version}.tar.gz

Requires:       waydroid >= 1.4.3
Requires:       waydroid-config-treltexx >= 0.1.1
Requires:       droid-hal-treltexx
Requires:       lxc >= 5.0.3
Requires:       python3-base
Requires:       e2fsprogs

%description
Verified Android 11 Waydroid bootstrap and image preparation for the
Samsung Galaxy Note 4 treltexx Sailfish OS adaptation.

The package downloads checksum-pinned official Waydroid LineageOS 18.1
VANILLA and HALIUM_11 images, initializes Waydroid using the preinstalled
image path, applies the treltexx host configuration and prepares the vendor
image while Waydroid is stopped.

Proprietary Samsung/Mali graphics binaries are not shipped in this RPM.
They are supplied separately by the device owner through a checksum-pinned
treltexx graphics archive.

%prep
%setup -q

%build
# Script/configuration-only package.

%install
install -D -m 0755 scripts/prepare \
    %{buildroot}%{_libexecdir}/%{name}/prepare

install -D -m 0755 scripts/setup \
    %{buildroot}%{_sbindir}/waydroid-treltexx-setup

install -d -m 0755 \
    %{buildroot}%{_sysconfdir}/waydroid-extra/treltexx/proprietary

install -D -m 0644 sources/pinned-images.txt \
    %{buildroot}%{_docdir}/%{name}/pinned-images.txt

%files
%license LICENSE
%{_libexecdir}/%{name}/prepare
%{_sbindir}/waydroid-treltexx-setup
%dir %{_sysconfdir}/waydroid-extra/treltexx
%dir %{_sysconfdir}/waydroid-extra/treltexx/proprietary
%doc %{_docdir}/%{name}/pinned-images.txt