# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname nab-project
%global pypi_name nab_project

Name:           python-%{srcname}
Version:        0.0.22
Release:        %autorelease
Summary:        Python project resolution, lockfiles and downloads for nab
License:        MIT
URL:            https://github.com/notatallshaw/nab
#!RemoteAsset:  sha256:5f7a1dee5b618149267b2b6233c3a220e45cd6f97bd5ec7f3f48fa7570e9f053
Source0:        https://files.pythonhosted.org/packages/source/n/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{pypi_name}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
The application layer that connects `nab-provider` to
networking and files. It supplies the provider's I/O through
`nab-index`, and adds the resolve orchestration, workspace
discovery, the PEP 517 build path, the lockfile emitter and the downloader.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}

%changelog
%autochangelog
