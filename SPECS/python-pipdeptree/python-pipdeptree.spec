# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname pipdeptree

Name:           python-%{srcname}
Version:        4.2.5
Release:        %autorelease
Summary:        Command line utility to show dependency tree of packages
License:        MIT
URL:            https://github.com/naiquevin/pipdeptree
#!RemoteAsset:  sha256:0fafc3201c046e72913abb8a7a2b75cb17c3e15ebdd3ed546adf8fe9a9d4f54e
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(hatchling)
BuildRequires:  python3dist(hatch-vcs)
BuildRequires:  python3dist(pytest)
BuildRequires:  python3dist(pytest-mock)
BuildRequires:  python3dist(virtualenv)
BuildRequires:  rust
BuildRequires:  rust-rpm-macros
# TakoPack-generated dependencies.
BuildRequires:  crate(anstyle-1/default) >= 1.0.14
BuildRequires:  crate(clap-4/default) >= 4.6.1
BuildRequires:  crate(clap-4/derive) >= 4.6.1
BuildRequires:  crate(clap-4/string) >= 4.6.1
BuildRequires:  crate(csv-1/default) >= 1.4.0
BuildRequires:  crate(glob-0.3/default) >= 0.3.3
BuildRequires:  crate(pep508-rs-0.9/default) >= 0.9.2
BuildRequires:  crate(pyo3-0.29/default) >= 0.29.0
BuildRequires:  crate(pyo3-0.29/generate-import-lib) >= 0.29.0
BuildRequires:  crate(rayon-1/default) >= 1.12.0
BuildRequires:  crate(rustc-hash-2/default) >= 2.1.3
BuildRequires:  crate(serde-1/default) >= 1.0.228
BuildRequires:  crate(serde-1/derive) >= 1.0.228
BuildRequires:  crate(serde-json-1/default) >= 1.0.150
BuildRequires:  crate(serde-json-1/preserve-order) >= 1.0.150
BuildRequires:  crate(tempfile-3/default) >= 3.27.0
BuildRequires:  crate(thiserror-2/default) >= 2.0.18
BuildRequires:  crate(toml-1/default) >= 1.1.2
BuildRequires:  crate(url-2/default) >= 2.5.8
# TakoPack-generated dependencies for features: default, extension-module.
BuildRequires:  crate(pyo3-0.29/extension-module) >= 0.29.0
BuildRequires:  crate(pyo3-0.29/generate-import-lib) >= 0.29.0

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
pipdeptree is a command line utility for displaying the installed python
packages in form of a dependency tree. It works for packages installed
globally on a machine as well as in a virtualenv.

%prep -a
%rust_setup_registry
rm -f Cargo.lock
cargo generate-lockfile --offline

%generate_buildrequires
%pyproject_buildrequires

%check -a
%pytest -vvv

%files -f %{pyproject_files}
%doc README.md
%license LICENSE
%{_bindir}/pipdeptree

%changelog
%autochangelog
