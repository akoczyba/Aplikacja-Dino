# Raport z Testów – Aplikacja mobilna Dino
**Sprint / Wydanie:** Sprint 2 / QA-4 – US-05 Przeglądanie stron gazetki
**Data:** 13.12.2026
**Autor (QA / Tester):** Lucjan Klarecki

## 1. Podsumowanie wykonawcze
- **Rekomendacja QA:** WARUNKOWE GO
- **Zakres weryfikacji:** EPIC-03 (Cyfrowa gazetka promocyjna) / US-05: Przeglądanie stron gazetki – testy API. Wersja kodu: `develop` @ 57a32a9 + poprawka BUG-QA4-01 (gałąź `SPRINT2-QA-4-testy-promocje-lista`).
- **Krótka ocena jakości:** Endpoint gazetki działa zgodnie z oczekiwaniami: zwraca strony w poprawnej kolejności, wybiera najnowszą aktualną gazetkę i obsługuje brak gazetki komunikatem po polsku. Warunek: merge poprawki [BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) do `develop`.

## 2. Metryki wykonania testów i jakości
| Metryka | Wynik | Wartość docelowa / Próg | Status |
| :--- | :---: | :---: | :---: |
| Wykonane przypadki testowe | 4 / 4 (100%) | 100% dla MUST HAVE | OK |
| Zdawalność testów (Pass Rate) | 100% (4 / 4 TC; 4 / 4 testów automatycznych) | >= 95% | OK |
| Pokrycie kodu testami (backend `app`) | 88% | >= 70% | OK |
| Otwarte defekty Blocker / Critical | 1 ([BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) – poprawka czeka na merge do `develop`) | 0 | NOK |
| Otwarte defekty Major / Minor | 0 | wg akceptacji PO | INFO |

## 3. Wyniki wg funkcjonalności / User Stories
| ID | Nazwa / Zakres | Priorytet | Liczba TC | Wynik | Powiązane błędy |
| :--- | :--- | :---: | :---: | :---: | :--- |
| [TC-US05-001](../przypadki-testowe/US-05-gazetka/tc_us05_001_wyswietlenie_aktualnej_gazetki_ze_stronami.md) | Wyświetlenie aktualnej gazetki ze stronami w poprawnej kolejności | SHOULD HAVE | 1 | Passed | Brak |
| [TC-US05-002](../przypadki-testowe/US-05-gazetka/tc_us05_002_brak_aktualnej_gazetki.md) | Komunikat o braku aktualnej gazetki | SHOULD HAVE | 1 | Passed | Brak |
| [TC-US05-003](../przypadki-testowe/US-05-gazetka/tc_us05_003_wybor_najnowszej_aktualnej_gazetki.md) | Wybór najnowszej z kilku aktualnych gazetek | SHOULD HAVE | 1 | Passed | Brak |
| [TC-US05-004](../przypadki-testowe/US-05-gazetka/tc_us05_004_gazetka_bez_stron.md) | Gazetka bez żadnych stron | SHOULD HAVE | 1 | Passed | Brak |

## 4. Ryzyka, blokery i rekomendacje
- **[BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) (Critical):** na `develop` backend nie uruchamia się (`NameError` w `schemas.py`). Testy wykonano na gałęzi z poprawką. Rekomendacja GO obowiązuje dopiero po merge'u poprawki i potwierdzeniu kontraktu walidacji przez Backend (Samuel Noszczyk).
- Testy automatyczne działają na SQLite w pamięci. Zachowanie specyficzne dla PostgreSQL (np. `ILIKE` z polskimi znakami, typ `JSONB`) należy potwierdzić testem na środowisku Docker/CI.
- Testy obejmują warstwę API. Testy E2E interfejsu aplikacji pozostają do wykonania po integracji frontendu z API.
