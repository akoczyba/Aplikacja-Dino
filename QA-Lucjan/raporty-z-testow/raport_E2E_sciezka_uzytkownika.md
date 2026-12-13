# Raport z Testów – Aplikacja mobilna Dino
**Sprint / Wydanie:** Sprint 3 / Testy E2E wg kryteriów akceptacji US-01 – US-09 (Frontend ↔ Backend)
**Data:** 13.12.2026
**Autor (QA / Tester):** Lucjan Klarecki

## 1. Podsumowanie wykonawcze
- **Rekomendacja QA:** NO-GO
- **Zakres weryfikacji:** kryteria akceptacji US-01 – US-09 sprawdzone w przeglądarce na pełnej ścieżce frontend Next.js ↔ API FastAPI ↔ PostgreSQL, z danymi z `seed.py`. Wersja kodu: `develop` @ `aa19759`.
- **Krótka ocena jakości:** Rejestracja (US-01) spełnia wszystkie kryteria. Logowanie działa, ale wylogowanie nie wraca do ekranu logowania (US-02). Pozostałe historie nie spełniają kryteriów po stronie frontendu: Karta i Profil pokazują dane demo, punkty demo nie są zapisywane, gazetki nie ma w aplikacji, Pulpit i Lista Zakupów działają na danych wpisanych na stałe i nie korzystają z API. Backend dla US-03 – US-09 jest gotowy i działa poprawnie (testy API QA-4 i wywołania bezpośrednie).

## 2. Metryki wykonania testów i jakości
| Metryka | Wynik | Wartość docelowa / Próg | Status |
| :--- | :---: | :---: | :---: |
| Wykonane przypadki testowe | 20 / 20 (100%) | 100% dla MUST HAVE | OK |
| Zdawalność testów (Pass Rate) | 35% (7 / 20) | >= 95% | NOK |
| Zdawalność MUST HAVE | 39% (7 / 18) | 100% | NOK |
| User Stories spełniające wszystkie kryteria akceptacji | 1 / 9 (US-01) | 9 / 9 | NOK |
| Pokrycie kodu testami jednostkowymi | nie dotyczy (testy E2E, manualne) | >= 70% | INFO |
| Otwarte defekty Blocker / Critical | 2 | 0 | NOK |
| Otwarte defekty Major / Minor | 9 | wg akceptacji PO | INFO |

## 3. Wyniki wg funkcjonalności / User Stories
| ID | Nazwa / Zakres | Priorytet | Liczba TC | Wynik | Powiązane błędy |
| :--- | :--- | :---: | :---: | :---: | :--- |
| US-01 (#21) | Rejestracja | MUST HAVE | 3 | Passed (3/3) | Brak |
| US-02 (#22) | Logowanie | MUST HAVE | 6 | Failed (3/6) | [BUG-E2E-03](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-03_profil_pokazuje_dane_demo_bledny_url_api.md) (Major), [BUG-E2E-05](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-05_naglowek_pokazuje_logowanie_mimo_zalogowania.md) (Minor), [BUG-E2E-07](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-07_wylogowanie_nie_wraca_do_ekranu_logowania.md) (Major) |
| US-03 (#3) | Wyświetlenie kodu karty | MUST HAVE | 2 | Failed (0/2) | [BUG-E2E-01](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-01_dinokarta_pokazuje_dane_demo_zamiast_karty_uzytkownika.md) (Critical), [BUG-E2E-04](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-04_dinokarta_dostepna_bez_logowania.md) (Major) |
| US-04 (#4) | Naliczanie punktów - tryb demo | MUST HAVE | 1 | Failed (0/1) | [BUG-E2E-02](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-02_punkty_demo_naliczane_tylko_lokalnie.md) (Major) |
| US-05 (#5) | Przeglądanie aktualnej gazetki promocyjnej | SHOULD HAVE | 1 | Failed (0/1) | [BUG-E2E-08](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-08_brak_ekranu_gazetki_promocyjnej.md) (Major) |
| US-06 (#6) | Katalog promocji z filtrowaniem kategorii | MUST HAVE | 1 | Failed (0/1) | [BUG-E2E-09](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-09_pulpit_promocje_na_stale_brak_filtra_kategorii.md) (Major) |
| US-07 | Tworzenie i wyświetlanie listy zakupów | MUST HAVE | 1 | Failed (0/1) | [BUG-E2E-10](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-10_lista_zakupow_niepolaczona_z_api.md) (Critical) |
| US-08 | Dodawanie, usuwanie i odznaczanie produktów | MUST HAVE | 3 | Failed (1/3) | [BUG-E2E-10](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-10_lista_zakupow_niepolaczona_z_api.md) (Critical) |
| US-09 | Dodawanie produktu do listy z promocji | MUST HAVE | 1 | Failed (0/1) | [BUG-E2E-11](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-11_brak_przycisku_dodaj_do_listy_na_kafelkach.md) (Major) |
| Nawigacja | Nawigacja aplikacji | SHOULD HAVE | 1 | Failed (0/1) | [BUG-E2E-06](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-06_pozycja_menu_kupony_prowadzi_do_404.md) (Minor) |

### Szczegółowe wyniki przypadków testowych
| ID | Tytuł | Wynik | Zgłoszenie |
| :--- | :--- | :---: | :--- |
| [TC-US01-003](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us01_003_e2e_rejestracja_nowego_konta_przez_ui.md) | Rejestracja nowego konta przez formularz aplikacji (FE + BE + baza) | Passed | — |
| [TC-US01-004](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us01_004_e2e_walidacja_rejestracji.md) | Walidacja formularza rejestracji: niezgodne hasła i zajęty e-mail | Passed | — |
| [TC-US01-005](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us01_005_e2e_rejestracja_bez_zgody_rodo.md) | Rejestracja bez wymaganych zgód (regulamin / RODO) jest blokowana | Passed | — |
| [TC-US02-003](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_003_e2e_logowanie_poprawnymi_danymi.md) | Logowanie poprawnymi danymi przez formularz aplikacji | Passed | — |
| [TC-US02-004](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_004_e2e_logowanie_blednym_haslem.md) | Logowanie z błędnym hasłem | Passed | — |
| [TC-US02-005](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_005_e2e_wylogowanie.md) | Wylogowanie z aplikacji i powrót do ekranu logowania | Failed | [BUG-E2E-07](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-07_wylogowanie_nie_wraca_do_ekranu_logowania.md) |
| [TC-US02-006](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_006_e2e_profil_danych_zalogowanego_uzytkownika.md) | Profil pokazuje dane zalogowanego użytkownika | Failed | [BUG-E2E-03](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-03_profil_pokazuje_dane_demo_bledny_url_api.md) |
| [TC-US02-007](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_007_e2e_naglowek_odzwierciedla_stan_logowania.md) | Nagłówek aplikacji odzwierciedla stan zalogowania na każdym ekranie | Failed | [BUG-E2E-05](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-05_naglowek_pokazuje_logowanie_mimo_zalogowania.md) |
| [TC-US02-008](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_008_e2e_logowanie_nieistniejacym_emailem.md) | Logowanie na nieistniejący adres e-mail | Passed | — |
| [TC-US03-002](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us03_002_e2e_dinokarta_zalogowanego_uzytkownika.md) | DinoKarta pokazuje kartę zalogowanego użytkownika | Failed | [BUG-E2E-01](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-01_dinokarta_pokazuje_dane_demo_zamiast_karty_uzytkownika.md) |
| [TC-US03-003](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us03_003_e2e_dinokarta_bez_logowania.md) | Dostęp do DinoKarty bez zalogowania | Failed | [BUG-E2E-04](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-04_dinokarta_dostepna_bez_logowania.md) |
| [TC-US04-002](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us04_002_e2e_naliczenie_punktow_demo_zapis_w_bazie.md) | Naliczenie punktów w trybie demo: zapis w bazie, widoczność na Karcie i w Profilu | Failed | [BUG-E2E-02](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-02_punkty_demo_naliczane_tylko_lokalnie.md) |
| [TC-US05-005](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us05_005_e2e_przegladanie_gazetki_w_aplikacji.md) | Przeglądanie stron aktualnej gazetki w aplikacji | Failed | [BUG-E2E-08](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-08_brak_ekranu_gazetki_promocyjnej.md) |
| [TC-US06-009](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us06_009_e2e_filtrowanie_promocji_po_kategorii_na_pulpicie.md) | Filtrowanie kafelków promocji po kategorii na Pulpicie | Failed | [BUG-E2E-09](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-09_pulpit_promocje_na_stale_brak_filtra_kategorii.md) |
| [TC-US07-014](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us07_014_e2e_lista_zakupow_z_konta_uzytkownika.md) | Wyświetlenie listy zakupów zapisanej na koncie (lub komunikatu o pustej liście) | Failed | [BUG-E2E-10](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-10_lista_zakupow_niepolaczona_z_api.md) |
| [TC-US08-004](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us08_004_e2e_dodanie_produktu_zapis_w_bazie.md) | Ręczne dodanie produktu pojawia się na liście i zapisuje w bazie | Failed | [BUG-E2E-10](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-10_lista_zakupow_niepolaczona_z_api.md) |
| [TC-US08-005](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us08_005_e2e_odznaczenie_produktu_przekreslenie.md) | Odznaczenie produktu checkboxem przekreśla pozycję | Passed | — |
| [TC-US08-006](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us08_006_e2e_usuniecie_produktu_z_listy_i_bazy.md) | Usunięcie produktu z listy i z bazy danych | Failed | [BUG-E2E-10](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-10_lista_zakupow_niepolaczona_z_api.md) |
| [TC-US09-007](../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us09_007_e2e_dodaj_do_listy_z_kafelka_promocji.md) | Dodanie produktu z kafelka promocji jednym kliknięciem | Failed | [BUG-E2E-11](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-11_brak_przycisku_dodaj_do_listy_na_kafelkach.md) |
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
| [BUG-E2E-07](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-07_wylogowanie_nie_wraca_do_ekranu_logowania.md) | Po wylogowaniu aplikacja nie wraca do ekranu logowania | Major | Jakub Góra – UX/Frontend | Nowy |
| [BUG-E2E-08](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-08_brak_ekranu_gazetki_promocyjnej.md) | Brak ekranu gazetki promocyjnej we frontendzie | Major | Jakub Góra – UX/Frontend | Nowy |
| [BUG-E2E-09](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-09_pulpit_promocje_na_stale_brak_filtra_kategorii.md) | Pulpit pokazuje promocje wpisane na stałe – brak danych z API i filtra kategorii | Major | Jakub Góra – UX/Frontend | Nowy |
| [BUG-E2E-10](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-10_lista_zakupow_niepolaczona_z_api.md) | Lista zakupów nie jest połączona z API – dane atrapy, zmiany nie są zapisywane | Critical | Jakub Góra – UX/Frontend | Nowy |
| [BUG-E2E-11](../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-11_brak_przycisku_dodaj_do_listy_na_kafelkach.md) | Brak przycisku „Dodaj do listy” na kafelkach promocji | Major | Jakub Góra – UX/Frontend | Nowy |

## 4. Ryzyka, blokery i rekomendacje
- **Blokery demo:** BUG-E2E-01 (DinoKarta pokazuje cudzy numer karty) i BUG-E2E-10 (lista zakupów nie zapisuje danych). Bez nich nie da się zaprezentować US-03, US-07 i US-08 na żywym backendzie.
- **Frontend nie jest zintegrowany z API poza logowaniem i rejestracją.** Wspólna przyczyna BUG-E2E-01/02/03: `fetch` z adresem względnym lub `'${API_URL}'` w pojedynczych cudzysłowach. BUG-E2E-08/09/10/11: brak wywołań `/leaflet/current`, `/promotions`, `/shopping-list` – ekrany działają na danych wpisanych na stałe. Rekomendacja: wspólny moduł klienta API (np. `lib/api.ts`) dla wszystkich ekranów.
- **Ciche fallbacki do danych demo** (`DEFAULT_DEMO_USER`, `INITIAL_ITEMS`, naliczanie „lokalnie”) maskują błędy integracji. Rekomendacja: usunąć je lub włączać jawnie i zawsze pokazywać błąd połączenia.
- **Rozbieżność w definicji US-08 i US-09:** Numeracja wg treści zadań sprintu: US-08 = dodawanie, odznaczanie i usuwanie, US-09 = dodawanie z promocji (w GitHub Issues #8/#9 i backlogu odwrotnie). Do ujednolicenia przez PO (treść Issues na GitHubie i backlog).
- **Korekta względem poprzedniej wersji raportu:** TC-US02-005 (wylogowanie) był oznaczony jako Passed, choć nie sprawdzał powrotu do ekranu logowania z kryteriów US-02. Po uzupełnieniu kryterium wynik to Failed (BUG-E2E-07).
- Testy wykonano lokalnie (Windows, PostgreSQL 16, Next.js w trybie `dev`). Po poprawkach zalecany retest wszystkich TC z tego raportu.
- Dane testowe: Konto testowe: `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026`, imię `Marcin` (utworzone w TC-US01-003); dodatkowo `e2e.andrzej.02@dino-test.pl` (konto nie zostało utworzone – TC-US01-005).
