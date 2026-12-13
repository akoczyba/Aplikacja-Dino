# Raport z Testów – Aplikacja mobilna Dino
**Sprint / Wydanie:** Sprint 3 / QA-4 – US-07 Ręczne dodawanie
**Data:** 13.12.2026
**Autor (QA / Tester):** Lucjan Klarecki

## 1. Podsumowanie wykonawcze
- **Rekomendacja QA:** WARUNKOWE GO
- **Zakres weryfikacji:** EPIC-05 (Mobilna lista zakupów) / US-07: Ręczne dodawanie – testy API. Wersja kodu: `develop` @ 57a32a9 + poprawka BUG-QA4-01 (gałąź `SPRINT2-QA-4-testy-promocje-lista`).
- **Krótka ocena jakości:** Dodawanie, podgląd, edycja i usuwanie pozycji działają poprawnie. Walidacja danych i izolacja list między użytkownikami (brak dostępu do cudzych pozycji) zostały potwierdzone. Warunek: merge poprawki [BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) do `develop`.

## 2. Metryki wykonania testów i jakości
| Metryka | Wynik | Wartość docelowa / Próg | Status |
| :--- | :---: | :---: | :---: |
| Wykonane przypadki testowe | 13 / 13 (100%) | 100% dla MUST HAVE | OK |
| Zdawalność testów (Pass Rate) | 100% (13 / 13 TC; 25 / 25 testów automatycznych) | >= 95% | OK |
| Pokrycie kodu testami (backend `app`) | 88% | >= 70% | OK |
| Otwarte defekty Blocker / Critical | 1 ([BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) – poprawka czeka na merge do `develop`) | 0 | NOK |
| Otwarte defekty Major / Minor | 0 | wg akceptacji PO | INFO |

## 3. Wyniki wg funkcjonalności / User Stories
| ID | Nazwa / Zakres | Priorytet | Liczba TC | Wynik | Powiązane błędy |
| :--- | :--- | :---: | :---: | :---: | :--- |
| [TC-US07-001](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_001_lista_zakupow_wymaga_logowania.md) | Lista zakupów wymaga zalogowania | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-002](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_002_pusta_lista_nowego_uzytkownika.md) | Pusta lista zakupów nowego użytkownika | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-003](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_003_reczne_dodanie_produktu.md) | Ręczne dodanie produktu do listy zakupów | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-004](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_004_walidacja_danych_produktu.md) | Walidacja danych przy dodawaniu produktu | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-005](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_005_izolacja_list_uzytkownikow.md) | Użytkownik widzi wyłącznie własną listę zakupów | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-006](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_006_czesciowa_edycja_pozycji.md) | Częściowa edycja pozycji na liście | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-007](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_007_edycja_z_niepoprawna_iloscia.md) | Edycja pozycji z niepoprawną ilością | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-008](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_008_edycja_nieistniejacej_pozycji.md) | Edycja nieistniejącej pozycji | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-009](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_009_edycja_pozycji_innego_uzytkownika.md) | Próba edycji pozycji innego użytkownika | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-010](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_010_niepoprawny_identyfikator_pozycji.md) | Niepoprawny format identyfikatora pozycji | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-011](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_011_usuniecie_pojedynczego_produktu.md) | Usunięcie pojedynczego produktu z listy | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-012](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_012_ponowne_usuniecie_produktu.md) | Ponowne usunięcie tego samego produktu | MUST HAVE | 1 | Passed | Brak |
| [TC-US07-013](../przypadki-testowe/US-07-lista-reczne-dodawanie/tc_us07_013_usuniecie_pozycji_innego_uzytkownika.md) | Próba usunięcia pozycji innego użytkownika | MUST HAVE | 1 | Passed | Brak |

## 4. Ryzyka, blokery i rekomendacje
- **[BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) (Critical):** na `develop` backend nie uruchamia się (`NameError` w `schemas.py`). Testy wykonano na gałęzi z poprawką. Rekomendacja GO obowiązuje dopiero po merge'u poprawki i potwierdzeniu kontraktu walidacji przez Backend (Samuel Noszczyk).
- Testy automatyczne działają na SQLite w pamięci. Zachowanie specyficzne dla PostgreSQL (np. `ILIKE` z polskimi znakami, typ `JSONB`) należy potwierdzić testem na środowisku Docker/CI.
- Testy obejmują warstwę API. Testy E2E interfejsu aplikacji pozostają do wykonania po integracji frontendu z API.
