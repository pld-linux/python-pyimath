Summary:	Python 2 bindings for the Imath library
Summary(pl.UTF-8):	Wiązania Pythona 2 do biblioteki Imath
Name:		python-pyimath
Version:	3.1.12
Release:	1
License:	BSD
Group:		Libraries/Python
#Source0Download: https://github.com/AcademySoftwareFoundation/Imath/releases
Source0:	https://github.com/AcademySoftwareFoundation/Imath/archive/v%{version}/Imath-%{version}.tar.gz
# Source0-md5:	2262c2f1f2915695eb38523e632c31ea
Patch0:		Imath-no-library.patch
URL:		https://openexr.com/
BuildRequires:	Imath-devel >= %{version}
BuildRequires:	boost-python-devel
BuildRequires:	cmake >= 3.12
BuildRequires:	libstdc++-devel >= 6:5
BuildRequires:	pkgconfig
BuildRequires:	python-devel >= 1:2.5
BuildRequires:	python-numpy-devel
BuildRequires:	rpmbuild(macros) >= 1.736
Requires:	Imath >= %{version}
Obsoletes:	python-pyilmbase < 3
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The PyImath package provides Python bindings for the Imath library.

%description -l pl.UTF-8
Pakiet PyImath dostarcza wiązania Pythona do bibliotek Imath.

%package devel
Summary:	Header files for Python 2 bindings for the Imath library
Summary(pl.UTF-8):	Pliki nagłówkowe wiązań Pythona 2 do biblioteki Imath
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}
Requires:	Imath-devel >= %{version}
Requires:	python-devel >= 1:2.5
Obsoletes:	pyilmbase-devel < 3
Obsoletes:	python-pyilmbase-devel < 3

%description devel
Header files for Python bindings for the Imath library.

%description devel -l pl.UTF-8
Pliki nagłówkowe wiązań Pythona do biblioteki Imath.

%prep
%setup -q -n Imath-%{version}
%patch -P0 -p1

%build
install -d build-py2
cd build-py2
%cmake .. \
	-DBUILD_TESTING=OFF \
	-DCMAKE_INSTALL_INSTALLDIR=include \
	-DCMAKE_INSTALL_LIBDIR=%{_lib} \
	-DPYIMATH_OVERRIDE_PYTHON_INSTALL_DIR=%{py_sitedir} \
	-DPYTHON=ON \
	-DUSE_PYTHON2=ON

%{__make} -C src/python

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build-py2/src/python install \
	DESTDIR=$RPM_BUILD_ROOT

%{__mv} $RPM_BUILD_ROOT%{_pkgconfigdir}/Py{,2}Imath.pc

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%attr(755,root,root) %{_libdir}/libPyImath_Python2_*-3_1.so.*.*.*
%ghost %{_libdir}/libPyImath_Python2_*-3_1.so.29
%attr(755,root,root) %{py_sitedir}/imath.so
%attr(755,root,root) %{py_sitedir}/imathnumpy.so

%files devel
%defattr(644,root,root,755)
%{_libdir}/libPyImath_Python2_*-3_1.so
%{_includedir}/Imath/PyImath*.h
%{_pkgconfigdir}/Py2Imath.pc
