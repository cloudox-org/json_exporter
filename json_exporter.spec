%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: json_exporter
Version: 0.8.0
Release: 3%{?dist}
Summary: Prometheus exporter for remote JSON data scraped by JSONPath
License: ASL 2.0
URL:     https://github.com/prometheus-community/json_exporter

Source0: https://github.com/prometheus-community/json_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default
Source3: https://raw.githubusercontent.com/prometheus-community/%{name}/v%{version}/examples/config.yml

%{?systemd_requires}
Requires(pre): shadow-utils

%description
A Prometheus exporter which scrapes remote JSON by JSONPath.

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 644 %{SOURCE3} %{buildroot}%{_sysconfdir}/prometheus/%{name}.yaml

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service
%config(noreplace) %{_sysconfdir}/prometheus/%{name}.yaml

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.8.0-3
- Sign RPMs with the packages@cloudox.org GPG key (CADB06584F4D48AB)
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.8.0-2
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Fix spec summary and normalize changelog headers
* Tue Sep 22 2026 Ivan Garcia <igarcia@cloudox.org> - 0.8.0-1
- Bump version to 0.8.0
* Fri Apr 10 2026 Ivan Garcia <igarcia@cloudox.org> - 0.7.0-1
- Initial packaging for the 0.7.0 branch
