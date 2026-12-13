# Raport z Testów – Aplikacja mobilna Dino
**Sprint / Wydanie:** Sprint 2 / QA-4 – US-06 Siatka przecenionych artykułów
**Data:** 13.12.2026
**Autor (QA / Tester):** Lucjan Klarecki

## 1. Podsumowanie wykonawcze
- **Rekomendacja QA:** WARUNKOWE GO
- **Zakres weryfikacji:** EPIC-04 (Katalog produktów i promocji) / US-06: Siatka przecenionych artykułów – testy API. Wersja kodu: `develop` @ 57a32a9 + poprawka BUG-QA4-01 (gałąź `SPRINT2-QA-4-testy-promocje-lista`).
- **Krótka ocena jakości:** Katalog promocji poprawnie filtruje po dacie ważności, kategorii i frazie oraz jest dostępny bez logowania. Uwaga do PO: `/promotions/categories` nie filtruje po datach ważności. Warunek: merge poprawki [BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) do `develop`.

## 2. Metryki wykonania testów i jakości
| Metryka | Wynik | Wartość docelowa / Próg | Status |
| :--- | :---: | :---: | :---: |
| Wykonane przypadki testowe | 8 / 8 (100%) | 100% dla MUST HAVE | OK |
| Zdawalność testów (Pass Rate) | 100% (8 / 8 TC; 13 / 13 testów automatycznych) | >= 95% | OK |
| Pokrycie kodu testami (backend `app`) | 88% | >= 70% | OK |
| Otwarte defekty Blocker / Critical | 1 ([BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) – poprawka czeka na merge do `develop`) | 0 | NOK |
| Otwarte defekty Major / Minor | 0 | wg akceptacji PO | INFO |

## 3. Wyniki wg funkcjonalności / User Stories
| ID | Nazwa / Zakres | Priorytet | Liczba TC | Wynik | Powiązane błędy |
| :--- | :--- | :---: | :---: | :---: | :--- |
| [TC-US06-001](../przypadki-testowe/US-06-promocje/tc_us06_001_lista_aktywnych_i_waznych_promocji.md) | Wyświetlenie wyłącznie aktywnych promocji ważnych dzisiaj | MUST HAVE | 1 | Passed | Brak |
| [TC-US06-002](../przypadki-testowe/US-06-promocje/tc_us06_002_parametr_only_valid_false.md) | Parametr only_valid=false pokazuje także promocje spoza terminu | MUST HAVE | 1 | Passed | Brak |
| [TC-US06-003](../przypadki-testowe/US-06-promocje/tc_us06_003_filtrowanie_promocji_po_kategorii.md) | Filtrowanie promocji po kategorii | MUST HAVE | 1 | Passed | Brak |
| [TC-US06-004](../przypadki-testowe/US-06-promocje/tc_us06_004_wyszukiwanie_promocji_po_frazie.md) | Wyszukiwanie promocji po frazie w tytule i opisie | MUST HAVE | 1 | Passed | Brak |
| [TC-US06-005](../przypadki-testowe/US-06-promocje/tc_us06_005_sortowanie_katalogu_promocji.md) | Sortowanie katalogu promocji | MUST HAVE | 1 | Passed | Brak |
| [TC-US06-006](../przypadki-testowe/US-06-promocje/tc_us06_006_lista_kategorii_promocji.md) | Pobranie listy kategorii promocji | MUST HAVE | 1 | Passed | Brak |
| [TC-US06-007](../przypadki-testowe/US-06-promocje/tc_us06_007_katalog_dostepny_bez_logowania.md) | Katalog promocji dostępny bez logowania | MUST HAVE | 1 | Passed | Brak |
| [TC-US06-008](../przypadki-testowe/US-06-promocje/tc_us06_008_niepoprawny_parametr_filtrowania.md) | Niepoprawna wartość parametru filtrowania | MUST HAVE | 1 | Passed | Brak |

## 4. Ryzyka, blokery i rekomendacje
- **[BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) (Critical):** na `develop` backend nie uruchamia się (`NameError` w `schemas.py`). Testy wykonano na gałęzi z poprawką. Rekomendacja GO obowiązuje dopiero po merge'u poprawki i potwierdzeniu kontraktu walidacji przez Backend (Samuel Noszczyk).
- Do decyzji PO: czy `GET /promotions/categories` ma zwracać tylko kategorie z aktualnie ważnymi promocjami.
- Testy automatyczne działają na SQLite w pamięci. Zachowanie specyficzne dla PostgreSQL (np. `ILIKE` z polskimi znakami, typ `JSONB`) należy potwierdzić testem na środowisku Docker/CI.
- Testy obejmują warstwę API. Testy E2E interfejsu aplikacji pozostają do wykonania po integracji frontendu z API.
