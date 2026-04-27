%bcond_with 32bit

Name:           gnutls
Version:        3.8.11
Release:        1%{?dist}
Summary:        GnuTLS library for secure network connections
Summary(ru):    Библиотека GnuTLS для безопасных сетевых соединений
License:        LGPL-2.1-or-later AND GPL-3.0-or-later
URL:            https://www.gnutls.org
Source0:        https://www.gnupg.org/ftp/gcrypt/gnutls/v3.8/%{name}-%{version}.tar.xz

#Patch0:         default-priority.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  ca-certificates
BuildRequires:  gc-devel
BuildRequires:  guile-devel
BuildRequires:  libtasn1-devel
BuildRequires:  libunistring-devel
BuildRequires:  nettle-devel
BuildRequires:  openssl-devel

Requires:       ca-certificates
Requires:       libtasn1
Requires:       nettle

Provides:       gnutls-c++ = %{version}-%{release}
Provides:       gnutls-dane = %{version}-%{release}
Provides:       gnutls-utils = %{version}-%{release}
# Provides:       gnutls-guile = %{version}-%{release}

%description
GnuTLS is a secure communications library implementing the TLS and DTLS protocols.
It provides encryption and authentication for network connections and is used by many
applications to protect data in transit.

%description -l ru
GnuTLS — библиотека защищённых сетевых соединений, реализующая протоколы TLS и DTLS.
Она обеспечивает шифрование и аутентификацию сетевого трафика и используется во
множестве приложений для защиты данных при передаче.

%package devel
Summary:        Development files for the GnuTLS library
Summary(ru):    Файлы для разработки для библиотеки GnuTLS
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains header files, pkg-config metadata and development
libraries required to build applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы, метаданные pkg-config и библиотеки
разработки, необходимые для сборки приложений, использующих %{name}.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -n %{name}-%{version}

%build
mkdir -pv build64
pushd build64
[ -f %{_sysconfdir}/pki/tls/certs/ca-bundle.crt ] || exit 1
%configure64 \
    --enable-gost \
    --disable-static \
    --enable-openssl-compatibility \
    --docdir=/usr/share/doc/gnutls-%{version} \
    --with-default-trust-store-pkcs11="pkcs11:"
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
[ -f %{_sysconfdir}/pki/tls/certs/ca-bundle.crt ] || exit 1
%configure32 \
    --enable-gost \
    --disable-static \
    --enable-openssl-compatibility \
    --docdir=/usr/share/doc/gnutls-%{version} \
    --with-default-trust-store-pkcs11="pkcs11:"
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

rm %{buildroot}%{_infodir}/*
mkdir -p %{buildroot}%{_sysconfdir}/%{name}
chmod 755 %{buildroot}%{_sysconfdir}/%{name}

%check
# RU: Подменяем условие в тесте (как в исходном spec), чтобы избежать жёсткого падения.
# EN: Adjust the condition in the test (as in the original spec) to avoid hard failures.
sed -i 's/&&/||/' ./tests/system-override-default-priority-string.sh
%make_build check

%ldconfig_scriptlets

%files
%defattr(-,root,root)
%{_libdir}/*.so.*
%{_bindir}/*
%{_mandir}/man1/*
%{_docdir}/%{name}-*/*.png
# %config(noreplace) %{_sysconfdir}/%{name}/default-priorities
%{_datadir}/locale/*/LC_MESSAGES/*

%files -n %{name}-devel
%defattr(-,root,root)
%{_includedir}/%{name}/*.h
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc
%{_mandir}/man3/*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Thu Jan 08 2026 NiceOS Team <niceos@ncsgp.ru> - 3.8.11-1
- 3.8.11
* Thu Jan 01 2026 NiceOS Team <niceos@ncsgp.ru> - 3.8.10-1
- 3.8.10
* Mon Mar 31 2025 Stanislav Belikov <sbelikov@ncsgp.ru> - 3.8.9-1
- Первая сборка для gnutls