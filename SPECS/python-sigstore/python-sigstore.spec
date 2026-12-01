# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname sigstore

Name:           python-%{srcname}
Version:        4.6.0
Release:        %autorelease
Summary:        Python tool for signing and verifying artifacts with Sigstore
License:        Apache-2.0
URL:            https://github.com/sigstore/sigstore-python
VCS:            git:https://github.com/sigstore/sigstore-python.git
#!RemoteAsset:  sha256:dc9a7bd0e35ee381a6f70281f520f858d12b34a997c023f7dec835c0095a5067
Source0:        https://files.pythonhosted.org/packages/source/s/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}
BuildOption(check):  %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(cryptography) >= 47
BuildRequires:  python3dist(uv-build) >= 0.12.0
BuildRequires:  python3dist(id) >= 1.1
BuildRequires:  python3dist(platformdirs) >= 4.2
BuildRequires:  python3dist(platformdirs) < 5
BuildRequires:  python3dist(pyasn1) >= 0.6
BuildRequires:  python3dist(pyasn1) < 0.7
BuildRequires:  python3dist(pydantic) >= 2
BuildRequires:  python3dist(pydantic) < 3
BuildRequires:  python3dist(pyjwt) >= 2.1
BuildRequires:  python3dist(pyopenssl) >= 23
BuildRequires:  python3dist(requests)
BuildRequires:  python3dist(rfc3161-client) >= 1.0.3
BuildRequires:  python3dist(rfc3161-client) < 1.1
BuildRequires:  python3dist(rfc8785) >= 0.1.2
BuildRequires:  python3dist(rfc8785) < 0.2
BuildRequires:  python3dist(rich) >= 13
BuildRequires:  python3dist(rich) < 16
BuildRequires:  python3dist(sigstore-models) = 0.0.6
BuildRequires:  python3dist(sigstore-rekor-types) = 0.0.18
BuildRequires:  python3dist(tuf) >= 6
BuildRequires:  python3dist(tuf) < 8

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Sigstore provides keyless signing and verification of software artifacts with
identity-based certificates and transparency logs.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE
%{_bindir}/sigstore

%changelog
%autochangelog
