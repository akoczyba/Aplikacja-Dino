# Raport z Testów – Aplikacja mobilna Dino
**Sprint / Wydanie:** Sprint 3 / QA-4 – US-09 Odznaczanie kupionych
**Data:** 13.12.2026
**Autor (QA / Tester):** Lucjan Klarecki

## 1. Podsumowanie wykonawcze
- **Rekomendacja QA:** WARUNKOWE GO
- **Zakres weryfikacji:** EPIC-05 (Mobilna lista zakupów) / US-09: Odznaczanie kupionych – testy API. Wersja kodu: `develop` @ 57a32a9 + poprawka BUG-QA4-01 (gałąź `SPRINT2-QA-4-testy-promocje-lista`).
- **Krótka ocena jakości:** Oznaczanie kupionych, kolejność listy, podsumowanie kosztów oraz czyszczenie kupionych działają poprawnie i nie wpływają na listy innych użytkowników. Warunek: merge poprawki [BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) do `develop`.

## 2. Metryki wykonania testów i jakości
| Metryka | Wynik | Wartość docelowa / Próg | Status |
| :--- | :---: | :---: | :---: |
| Wykonane przypadki testowe | 6 / 6 (100%) | 100% dla MUST HAVE | OK |
| Zdawalność testów (Pass Rate) | 100% (6 / 6 TC; 6 / 6 testów automatycznych) | >= 95% | OK |
| Pokrycie kodu testami (backend `app`) | 88% | >= 70% | OK |
| Otwarte defekty Blocker / Critical | 1 ([BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) – poprawka czeka na merge do `develop`) | 0 | NOK |
| Otwarte defekty Major / Minor | 0 | wg akceptacji PO | INFO |

## 3. Wyniki wg funkcjonalności / User Stories
| ID | Nazwa / Zakres | Priorytet | Liczba TC | Wynik | Powiązane błędy |
| :--- | :--- | :---: | :---: | :---: | :--- |
| [TC-US09-001](../przypadki-testowe/US-09-lista-odznaczanie-kupionych/tc_us09_001_oznaczenie_produktu_jako_kupiony.md) | Oznaczenie produktu jako kupiony i cofnięcie oznaczenia | MUST HAVE | 1 | Passed | Brak |
| [TC-US09-002](../przypadki-testowe/US-09-lista-odznaczanie-kupionych/tc_us09_002_kupione_produkty_na_koncu_listy.md) | Kupione produkty wyświetlane na końcu listy | MUST HAVE | 1 | Passed | Brak |
| [TC-US09-003](../przypadki-testowe/US-09-lista-odznaczanie-kupionych/tc_us09_003_podsumowanie_i_szacowany_koszt.md) | Podsumowanie listy i szacowany koszt pozostałych zakupów | MUST HAVE | 1 | Passed | Brak |
| [TC-US09-004](../przypadki-testowe/US-09-lista-odznaczanie-kupionych/tc_us09_004_wyczyszczenie_kupionych_produktow.md) | Wyczyszczenie kupionych produktów z listy | MUST HAVE | 1 | Passed | Brak |
| [TC-US09-005](../przypadki-testowe/US-09-lista-odznaczanie-kupionych/tc_us09_005_czyszczenie_gdy_nic_nie_kupiono.md) | Czyszczenie kupionych, gdy żaden produkt nie jest kupiony | MUST HAVE | 1 | Passed | Brak |
| [TC-US09-006](../przypadki-testowe/US-09-lista-odznaczanie-kupionych/tc_us09_006_czyszczenie_nie_dotyka_innych_uzytkownikow.md) | Czyszczenie kupionych nie usuwa produktów innego użytkownika | MUST HAVE | 1 | Passed | Brak |

## 4. Ryzyka, blokery i rekomendacje
- **[BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) (Critical):** na `develop` backend nie uruchamia się (`NameError` w `schemas.py`). Testy wykonano na gałęzi z poprawką. Rekomendacja GO obowiązuje dopiero po merge'u poprawki i potwierdzeniu kontraktu walidacji przez Backend (Samuel Noszczyk).
- Testy automatyczne działają na SQLite w pamięci. Zachowanie specyficzne dla PostgreSQL (np. `ILIKE` z polskimi znakami, typ `JSONB`) należy potwierdzić testem na środowisku Docker/CI.
- Testy obejmują warstwę API. Testy E2E interfejsu aplikacji pozostają do wykonania po integracji frontendu z API.
