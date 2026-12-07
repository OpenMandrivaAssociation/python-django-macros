Summary:	Template tag library for Django

Name:		python-django-macros
Version:	0.4.0
Release:	2
Source0:	https://pypi.python.org/packages/fd/be/9f6fcc55259c6b536d19d571dbec1577966c7c82f273f9dad157996f681c/django-macros-%{version}.zip
License:	BSD
Group:		Development/Python
Url:		https://pypi.python.org/pypi/django-macros
BuildArch:	noarch
BuildRequires:	python-setuptools
BuildRequires:	pkgconfig(python)
Requires:	python-django

%description
Template tag library for Django

%prep
%setup -qc
mv django-macros-%{version} python3

%build
cd python3
python setup.py build
cd ..

%install
cd python3
python setup.py install --skip-build --root=%{buildroot}
cd ..

%files
%{python_sitelib}/*
