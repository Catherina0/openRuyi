# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: panglars <panghao.riscv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname vcs-versioning
%global pypi_name vcs_versioning

Name:           python-vcs-versioning
Version:        2.4.1
Release:        %autorelease
Summary:        Manage Python package versions from VCS metadata
License:        MIT
URL:            https://github.com/pypa/setuptools-scm
#!RemoteAsset:  sha256:d4575de3115ec9434393c87c80ffb0eb98a16056bfe2b11ce0f3a97aff67fe0a
Source0:        https://files.pythonhosted.org/packages/source/v/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{pypi_name}
# Need pytest
BuildOption(check):  -e vcs_versioning.test_api

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(packaging) >= 26.2
BuildRequires:  python3dist(setuptools) >= 77.0.3

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
vcs-versioning manages Python package versions based on version control system
metadata.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md CHANGELOG.md
%license LICENSE.txt
%{_bindir}/vcs-versioning

%changelog
%autochangelog
