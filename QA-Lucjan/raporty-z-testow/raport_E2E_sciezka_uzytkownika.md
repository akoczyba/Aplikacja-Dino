# Raport z Testów – Aplikacja mobilna Dino
**Sprint / Wydanie:** Sprint 3 / Testy E2E ścieżki użytkownika po integracji Frontendu z Backendem
**Data:** 13.12.2026
**Autor (QA / Tester):** Lucjan Klarecki

## 1. Podsumowanie wykonawcze
- **Rekomendacja QA:** NO-GO
- **Zakres weryfikacji:** EPIC-01 (US-01 Rejestracja, US-02 Logowanie) oraz EPIC-02 (US-03 DinoKarta, US-04 Naliczanie punktów – tryb demo) – pełna ścieżka w przeglądarce: frontend Next.js ↔ API FastAPI ↔ PostgreSQL. Wersja kodu: `develop` @ `a500364`.
- **Krótka ocena jakości:** Rejestracja, logowanie i wylogowanie działają end-to-end, łącznie z walidacją i komunikatami błędów. Integracja DinoKarty nie działa: ekrany Karta i Profil wywołują API pod błędnymi adresami i po cichu pokazują dane demo, a punkty demo nie zapisują się na koncie. Funkcja MUST HAVE (US-03) pokazuje użytkownikowi cudzy numer karty, co blokuje demo.

## 2. Metryki wykonania testów i jakości
| Metryka | Wynik | Wartość docelowa / Próg | Status |
| :--- | :---: | :---: | :---: |
| Wykonane przypadki testowe | 11 / 11 (100%) | 100% dla MUST HAVE | OK |
| Zdawalność testów (Pass Rate) | 45% (5 / 11) | >= 95% | NOK |
| Zdawalność MUST HAVE | 50% (5 / 10) | 100% | NOK |
| Pokrycie kodu testami jednostkowymi | nie dotyczy (testy E2E, manualne) | >= 70% | INFO |
| Otwarte defekty Blocker / Critical | 1 | 0 | NOK |
| Otwarte defekty Major / Minor | 5 | wg akceptacji PO | INFO |

## 3. Wyniki wg funkcjonalności / User Stories
| ID | Nazwa / Zakres | Priorytet | Liczba TC | Wynik | Powiązane błędy |
| :--- | :--- | :---: | :---: | :---: | :--- |
| US-01 (#21) | Rejestracja | MUST HAVE | 2 | Passed (2/2) | Brak |
| US-02 (#22) | Logowanie | MUST HAVE | 5 | Failed (3/5) | [BUG-E2E-03](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-03_profil_pokazuje_dane_demo_bledny_url_api.md) (Major), [BUG-E2E-05](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-05_naglowek_pokazuje_logowanie_mimo_zalogowania.md) (Minor) |
| US-03 (#3) | Wyświetlenie kodu karty | MUST HAVE | 2 | Failed (0/2) | [BUG-E2E-01](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-01_dinokarta_pokazuje_dane_demo_zamiast_karty_uzytkownika.md) (Critical), [BUG-E2E-04](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-04_dinokarta_dostepna_bez_logowania.md) (Major) |
| US-04 (#4) | Naliczanie punktów - tryb demo | MUST HAVE | 1 | Failed (0/1) | [BUG-E2E-02](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-02_punkty_demo_naliczane_tylko_lokalnie.md) (Major) |
| Nawigacja | Nawigacja aplikacji | SHOULD HAVE | 1 | Failed (0/1) | [BUG-E2E-06](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-06_pozycja_menu_kupony_prowadzi_do_404.md) (Minor) |

### Szczegółowe wyniki przypadków testowych
| ID | Tytuł | Wynik | Zgłoszenie |
| :--- | :--- | :---: | :--- |
| [TC-US01-003](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us01_003_e2e_rejestracja_nowego_konta_przez_ui.md) | Rejestracja nowego konta przez formularz aplikacji (FE + BE + baza) | Passed | — |
| [TC-US01-004](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us01_004_e2e_walidacja_rejestracji.md) | Walidacja formularza rejestracji: niezgodne hasła i zajęty e-mail | Passed | — |
| [TC-US02-003](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_003_e2e_logowanie_poprawnymi_danymi.md) | Logowanie poprawnymi danymi przez formularz aplikacji | Passed | — |
| [TC-US02-004](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_004_e2e_logowanie_blednym_haslem.md) | Logowanie z błędnym hasłem | Passed | — |
| [TC-US02-005](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_005_e2e_wylogowanie.md) | Wylogowanie z aplikacji | Passed | — |
| [TC-US02-006](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_006_e2e_profil_danych_zalogowanego_uzytkownika.md) | Profil pokazuje dane zalogowanego użytkownika | Failed | [BUG-E2E-03](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-03_profil_pokazuje_dane_demo_bledny_url_api.md) |
| [TC-US02-007](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_007_e2e_naglowek_odzwierciedla_stan_logowania.md) | Nagłówek aplikacji odzwierciedla stan zalogowania na każdym ekranie | Failed | [BUG-E2E-05](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-05_naglowek_pokazuje_logowanie_mimo_zalogowania.md) |
| [TC-US03-002](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us03_002_e2e_dinokarta_zalogowanego_uzytkownika.md) | DinoKarta pokazuje kartę zalogowanego użytkownika | Failed | [BUG-E2E-01](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-01_dinokarta_pokazuje_dane_demo_zamiast_karty_uzytkownika.md) |
| [TC-US03-003](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us03_003_e2e_dinokarta_bez_logowania.md) | Dostęp do DinoKarty bez zalogowania | Failed | [BUG-E2E-04](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-04_dinokarta_dostepna_bez_logowania.md) |
| [TC-US04-002](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us04_002_e2e_naliczenie_punktow_demo_zapis_w_bazie.md) | Naliczenie punktów w trybie demo zapisuje saldo na koncie | Failed | [BUG-E2E-02](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-02_punkty_demo_naliczane_tylko_lokalnie.md) |
| [TC-NAV-001](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_nav_001_e2e_pozycje_menu_prowadza_do_ekranow.md) | Każda pozycja menu bocznego prowadzi do istniejącego ekranu | Failed | [BUG-E2E-06](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-06_pozycja_menu_kupony_prowadzi_do_404.md) |

### Rejestr wykrytych defektów
| ID | Tytuł defektu | Priorytet | Przypisany do | Status |
| :--- | :--- | :---: | :--- | :---: |
| [BUG-E2E-01](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-01_dinokarta_pokazuje_dane_demo_zamiast_karty_uzytkownika.md) | DinoKarta pokazuje dane demo zamiast karty zalogowanego użytkownika | Critical | Jakub Góra – UX/Frontend | Nowy |
| [BUG-E2E-02](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-02_punkty_demo_naliczane_tylko_lokalnie.md) | Naliczanie punktów demo nie zapisuje salda – punkty dodawane tylko lokalnie | Major | Jakub Góra – UX/Frontend | Nowy |
| [BUG-E2E-03](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-03_profil_pokazuje_dane_demo_bledny_url_api.md) | Profil pokazuje konto demo – adres API w pojedynczych cudzysłowach | Major | Jakub Góra – UX/Frontend | Nowy |
| [BUG-E2E-04](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-04_dinokarta_dostepna_bez_logowania.md) | DinoKarta z kodem kreskowym dostępna bez zalogowania | Major | Jakub Góra – UX/Frontend | Nowy |
| [BUG-E2E-05](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-05_naglowek_pokazuje_logowanie_mimo_zalogowania.md) | Nagłówek na ekranach Karta i Profil zawsze pokazuje przycisk „Logowanie” | Minor | Jakub Góra – UX/Frontend | Nowy |
| [BUG-E2E-06](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-06_pozycja_menu_kupony_prowadzi_do_404.md) | Pozycja menu „Kupony” prowadzi do strony 404 | Minor | Jakub Góra – UX/Frontend | Nowy |

## 4. Ryzyka, blokery i rekomendacje
- **Bloker demo:** BUG-E2E-01 – DinoKarta pokazuje numer karty z danych demo. Do czasu poprawki nie należy prezentować US-03/US-04 na żywym backendzie.
- **Wspólna przyczyna BUG-E2E-01/02/03:** wywołania `fetch` z adresem względnym (`/users/me…`) lub z `'${API_URL}'` w pojedynczych cudzysłowach. Rekomendacja: jeden moduł klienta API (np. `lib/api.ts`) używany przez wszystkie ekrany, zamiast lokalnych `fetch` na każdej stronie.
- **Ciche fallbacki do danych demo** (`DEFAULT_DEMO_USER`, naliczanie „lokalnie”) maskują błędy integracji i utrudniają testy. Rekomendacja: usunąć je albo włączać tylko jawnie w trybie demo i zawsze pokazywać błąd połączenia.
- **Brak ochrony ekranów wymagających logowania** (BUG-E2E-04) – potrzebne wspólne sprawdzenie tokena i przekierowanie na `/login`.
- Testy wykonano lokalnie (Windows, PostgreSQL 16, Next.js w trybie `dev`). Po poprawkach zalecany retest wszystkich TC z tego raportu oraz uruchomienie ścieżki na środowisku Docker/CI.
- Dane testowe: Konto testowe: `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026`, imię `Marcin` (utworzone w TC-US01-003).
