# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname uuid-utils
%global pypi_name uuid_utils

Name:           python-%{srcname}
Version:        1.0.0
Release:        %autorelease
Summary:        Fast UUID utilities powered by Rust
License:        BSD-3-Clause
URL:            https://github.com/aminalaee/uuid-utils
VCS:            git:https://github.com/aminalaee/uuid-utils.git
#!RemoteAsset:  sha256:8ed2e0156d29c4cfa0f931b4b71b35d2705d84054f63ba07a78f7acc2eb09a5c
Source0:        https://files.pythonhosted.org/packages/source/u/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l %{pypi_name}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  rust
BuildRequires:  rust-rpm-macros
BuildRequires:  python3dist(maturin)
BuildRequires:  python3dist(pip)
# TakoPack-generated dependencies.
BuildRequires:  crate(mac-address-1/default) >= 1.1.8
BuildRequires:  crate(pyo3-0.29/default) >= 0.29.2
BuildRequires:  crate(pyo3-0.29/extension-module) >= 0.29.2
BuildRequires:  crate(pyo3-0.29/generate-import-lib) >= 0.29.2
BuildRequires:  crate(rand-0.10/default) >= 0.10.2
BuildRequires:  crate(uuid-1/default) >= 1.26.0
BuildRequires:  crate(uuid-1/fast-rng) >= 1.26.0
BuildRequires:  crate(uuid-1/v1) >= 1.26.0
BuildRequires:  crate(uuid-1/v3) >= 1.26.0
BuildRequires:  crate(uuid-1/v4) >= 1.26.0
BuildRequires:  crate(uuid-1/v5) >= 1.26.0
BuildRequires:  crate(uuid-1/v6) >= 1.26.0
BuildRequires:  crate(uuid-1/v7) >= 1.26.0
BuildRequires:  crate(uuid-1/v8) >= 1.26.0

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
uuid-utils is a fast replacement for Python's uuid module, implemented with
Rust and exposed as a Python extension module.

%prep -a
%rust_setup_registry
rm -rf Cargo.lock

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
