Name:           perl-Convert-Bencode
Version:        1.03
Release:        1%{?dist}
Summary:        Encode and decode bencoded strings in Perl
Summary(ru):    Кодирование и декодирование bencode в Perl
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Convert-Bencode
Source0:        https://cpan.metacpan.org/modules/by-module/Convert/Convert-Bencode-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Инструменты Perl для сборки.
# EN: Perl build toolchain.
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

# RU: Зависимости модуля (используются при сборке и выполнении).
# EN: Module dependencies (used for both build and runtime).
BuildRequires:  perl(bytes)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(locale)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

# RU: Тестовый набор.
# EN: Test suite.
BuildRequires:  perl(Test::Harness)
BuildRequires:  perl(Test::More) >= 0.45

%description
Convert::Bencode provides two functions, bencode and bdecode, which encode and
decode bencoded strings respectively. The bencode format is best known from the
BitTorrent ecosystem, but it can also be used as a simple serializer.

%description -l ru
Convert::Bencode предоставляет две функции: bencode и bdecode, которые,
соответственно, кодируют структуры/значения в строку в формате bencode и
декодируют bencode-строки обратно. Формат bencode известен прежде всего по
BitTorrent-экосистеме, но может использоваться и как простой сериализатор.

%prep
%autosetup -n Convert-Bencode-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes README Todo


%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.03-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
