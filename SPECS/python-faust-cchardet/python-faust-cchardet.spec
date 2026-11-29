# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname faust-cchardet
%global pypi_name faust_cchardet

Name:           python-%{srcname}
Version:        3.2.0
Release:        %autorelease
Summary:        High speed universal character encoding detector
License:        MPL-1.1 OR GPL-2.0-or-later OR LGPL-2.1-or-later
URL:            https://github.com/faust-streaming/cchardet
#!RemoteAsset:  sha256:ffae2d6fccd414adf542931602b7b28239d6d85a22f493e54df02d6bbc7d3dcd
Source0:        https://files.pythonhosted.org/packages/source/f/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l cchardet -L

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(pytest)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(cython) >= 3.1
BuildRequires:  python3dist(meson-python) >= 0.15
BuildRequires:  python3dist(wheel)
BuildRequires:  python3dist(pkgconfig)

Provides:       bundled(uchardet) = 0.0.8+git20250808
Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
cChardet is high speed universal character encoding detector.

%generate_buildrequires
%pyproject_buildrequires -p

%check -a
%pytest -q src/tests/cchardet_test.py
PYTHONPATH="%{buildroot}%{python3_sitearch}:%{buildroot}%{python3_sitelib}" %{python3} -c 'from pathlib import Path; import cchardet; b = Path("src/ext/uchardet/test/zh/gb18030.txt").read_bytes(); enc = cchardet.detect(b)["encoding"]; assert enc and b.decode(enc) == b.decode("gb18030"), (enc, cchardet.detect(b))'

%files -f %{pyproject_files}
%doc README.md
%license COPYING
%{_bindir}/cchardetect

%changelog
%autochangelog
