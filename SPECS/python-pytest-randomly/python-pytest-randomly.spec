# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname pytest-randomly
%global pypi_name pytest_randomly

%bcond tests 0

Name:           python-%{srcname}
Version:        5.0.0
Release:        %autorelease
Summary:        Pytest plugin to randomly order tests and control random.seed
License:        MIT
URL:            https://github.com/pytest-dev/pytest-randomly
#!RemoteAsset:  sha256:e9c575a5873ef168ddbe340ed9e97ce9edb4492ccc821e4b2ac6bb1f0ed515d2
Source0:        https://files.pythonhosted.org/packages/source/p/%{pypi_name}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{pypi_name}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(wheel)
%if %{with tests}
BuildRequires:  python3dist(pytest)
BuildRequires:  python3dist(factory-boy)
BuildRequires:  python3dist(numpy)
BuildRequires:  python3dist(pytest-xdist)
%endif

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Pytest plugin to randomly order tests and control random.seed.

%prep -a
# Allow the distribution's newer uv-build during RPM builds.
sed -i 's/uv_build>=0.11,<0.13/uv_build>=0.11,<0.14/; s/uv-build>=0.12.1,<0.13/uv-build>=0.12.1,<0.14/' pyproject.toml

%generate_buildrequires
%pyproject_buildrequires

%if %{with tests}
%check -a
%pytest -p no:randomly -k 'not test_it_runs_before_stepwise and not test_model_bakery'
%endif

%files -f %{pyproject_files}
%doc README.rst
%license LICENSE

%changelog
%autochangelog
