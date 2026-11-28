# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname nab-markersets
%global pypi_name nab_markersets

Name:           python-%{srcname}
Version:        0.0.22
Release:        %autorelease
Summary:        PEP 508 marker algebra: markers as sets of environments
License:        MIT
URL:            https://github.com/notatallshaw/nab
#!RemoteAsset:  sha256:38212664f517f75d798808ecfe902bfd11fef340042ab0203100c7e06e78eea5
Source0:        https://files.pythonhosted.org/packages/source/n/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{pypi_name}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
A dependency marker is a condition such as `python_version < "3.11"` that controls when a
requirement applies. This package compares PEP 508 markers as sets of environments.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}

%changelog
%autochangelog
