# Raport z Testów – Aplikacja mobilna Dino
**Sprint / Wydanie:** Sprint 2–3 / QA-4 – Promocje, Gazetka, Lista Zakupów (raport zbiorczy)
**Data:** 13.12.2026
**Autor (QA / Tester):** Lucjan Klarecki

## 1. Podsumowanie wykonawcze
- **Rekomendacja QA:** WARUNKOWE GO
- **Zakres weryfikacji:** EPIC-03 / US-05, EPIC-04 / US-06, EPIC-05 / US-07, US-08, US-09 – testy API (Pytest, 51 testów automatycznych, 34 przypadki testowe). Wersja kodu: `develop` @ 57a32a9 + poprawka BUG-QA4-01 (gałąź `SPRINT2-QA-4-testy-promocje-lista`).
- **Krótka ocena jakości:** Wszystkie przypadki testowe zakończyły się wynikiem pozytywnym, a pokrycie kodu backendu (88%) przekracza próg DoD. Na `develop` wykryto jednak defekt krytyczny [BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md): backend nie uruchamia się. Poprawka jest gotowa i czeka na merge.

## 2. Metryki wykonania testów i jakości
| Metryka | Wynik | Wartość docelowa / Próg | Status |
| :--- | :---: | :---: | :---: |
| Wykonane przypadki testowe | 34 / 34 (100%) | 100% dla MUST HAVE | OK |
| Zdawalność testów (Pass Rate) | 100% (34 / 34 TC; 51 / 51 testów automatycznych) | >= 95% | OK |
| Pokrycie kodu testami (backend `app`) | 88% | >= 70% | OK |
| Otwarte defekty Blocker / Critical | 1 ([BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) – poprawka czeka na merge do `develop`) | 0 | NOK |
| Otwarte defekty Major / Minor | 0 | wg akceptacji PO | INFO |

## 3. Wyniki wg funkcjonalności / User Stories
| ID | Nazwa / Zakres | Priorytet | Liczba TC | Wynik | Powiązane błędy |
| :--- | :--- | :---: | :---: | :---: | :--- |
| US-05 | EPIC-03 – Przeglądanie stron gazetki | SHOULD HAVE | 4 | Passed (4/4) | [BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) (blokuje uruchomienie API) |
| US-06 | EPIC-04 – Siatka przecenionych artykułów | MUST HAVE | 8 | Passed (8/8) | [BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) (blokuje uruchomienie API) |
| US-07 | EPIC-05 – Ręczne dodawanie | MUST HAVE | 13 | Passed (13/13) | [BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) (blokuje uruchomienie API) |
| US-08 | EPIC-05 – Dodawanie z promocji | MUST HAVE | 3 | Passed (3/3) | [BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) (blokuje uruchomienie API) |
| US-09 | EPIC-05 – Odznaczanie kupionych | MUST HAVE | 6 | Passed (6/6) | [BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) (blokuje uruchomienie API) |

Szczegóły: raporty cząstkowe w folderze `QA-Lucjan/raporty-z-testow/`.

## 4. Ryzyka, blokery i rekomendacje
- **[BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) (Critical):** na `develop` backend nie uruchamia się (`NameError` w `schemas.py`). Testy wykonano na gałęzi z poprawką. Rekomendacja GO obowiązuje dopiero po merge'u poprawki i potwierdzeniu kontraktu walidacji przez Backend (Samuel Noszczyk).
- Do decyzji PO: czy `GET /promotions/categories` ma zwracać tylko kategorie z aktualnie ważnymi promocjami.
- Testy automatyczne działają na SQLite w pamięci. Zachowanie specyficzne dla PostgreSQL (np. `ILIKE` z polskimi znakami, typ `JSONB`) należy potwierdzić testem na środowisku Docker/CI.
- Testy obejmują warstwę API. Testy E2E interfejsu aplikacji pozostają do wykonania po integracji frontendu z API.
- Rekomendacja: dodać uruchamianie `QA-Lucjan/testy-automatyczne` do pipeline CI, aby regresja była wykrywana przy każdym PR.
