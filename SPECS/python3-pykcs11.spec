%global pypi_name PyKCS11
%global srcname   pykcs11

Name:           python3-%{srcname}
Version:        1.5.18
Release:        1%{?dist}
Summary:        A full PKCS#11 wrapper for Python
Summary(ru):    Полная обёртка PKCS#11 для Python

License:        GPL-2.0-or-later
URL:            https://github.com/LudovicRousseau/PyKCS11
Source:         https://github.com/LudovicRousseau/PyKCS11/archive/refs/tags/%{version}.tar.gz#%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://git.niceos.ru/niceos/%{name}

BuildRequires:  gcc-c++
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-sphinx
BuildRequires:  swig

%global _description_en %{expand:
A complete PKCS#11 wrapper for Python. You can use any PKCS#11 module,
including modules supplied by hardware crypto token vendors, and almost all
PKCS#11 functions and data types. The wrapper is generated with SWIG.}

%global _description_ru %{expand:
Полная обёртка PKCS#11 для Python. Она позволяет использовать модули PKCS#11,
включая модули поставщиков аппаратных криптографических токенов, а также почти
все функции и типы данных PKCS#11. Обёртка генерируется с помощью SWIG.}

%description
%{_description_en}

%description -l ru
%{_description_ru}

%package -n python3-%{srcname}-doc
Summary:        Documentation for %{pypi_name}
Summary(ru):    Документация для %{pypi_name}
BuildArch:      noarch

%description -n python3-%{srcname}-doc
Documentation for %{pypi_name}.

%description -l ru -n python3-%{srcname}-doc
Документация для %{pypi_name}.

%prep
%autosetup -n PyKCS11-%{version}
sed -i '1i#!/usr/bin/python3' samples/{*.py,LowLevel/*.py}

# RU: Используем системный swig вместо Python-зависимости "swig" из pyproject.toml.
# EN: Use system swig instead of the Python dependency "swig" from pyproject.toml.
sed -i 's/, "swig"//' pyproject.toml

%build
%pyproject_wheel

PYTHONPATH=%{_builddir}/pykcs11-%{version} sphinx-build-3 docs html
rm -rf html/.{doctrees,buildinfo,nojekyll}

%install
%pyproject_install

%check
%pyproject_check_import

%files
%doc README.md Changes.txt
%license docs/license.rst COPYING
%{python3_sitelib}/PyKCS11/*
%{python3_sitelib}/pykcs11-*.dist-info/

%files -n python3-%{srcname}-doc
%doc html/ samples/
%license COPYING

%changelog
* Sat May 02 2026 NiceOS Team <niceos@ncsgp.ru> - 1.5.18-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)