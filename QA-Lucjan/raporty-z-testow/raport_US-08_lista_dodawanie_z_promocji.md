# Raport z Testów – Aplikacja mobilna Dino
**Sprint / Wydanie:** Sprint 3 / QA-4 – US-08 Dodawanie z promocji
**Data:** 13.12.2026
**Autor (QA / Tester):** Lucjan Klarecki

## 1. Podsumowanie wykonawcze
- **Rekomendacja QA:** WARUNKOWE GO
- **Zakres weryfikacji:** EPIC-05 (Mobilna lista zakupów) / US-08: Dodawanie z promocji – testy API. Wersja kodu: `develop` @ 57a32a9 + poprawka BUG-QA4-01 (gałąź `SPRINT2-QA-4-testy-promocje-lista`).
- **Krótka ocena jakości:** Dodawanie produktu z promocji poprawnie przenosi nazwę, jednostkę i cenę promocyjną; wartości użytkownika mają pierwszeństwo, a nieistniejąca promocja zwraca 404. Warunek: merge poprawki [BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) do `develop`.

## 2. Metryki wykonania testów i jakości
| Metryka | Wynik | Wartość docelowa / Próg | Status |
| :--- | :---: | :---: | :---: |
| Wykonane przypadki testowe | 3 / 3 (100%) | 100% dla MUST HAVE | OK |
| Zdawalność testów (Pass Rate) | 100% (3 / 3 TC; 3 / 3 testów automatycznych) | >= 95% | OK |
| Pokrycie kodu testami (backend `app`) | 88% | >= 70% | OK |
| Otwarte defekty Blocker / Critical | 1 ([BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) – poprawka czeka na merge do `develop`) | 0 | NOK |
| Otwarte defekty Major / Minor | 0 | wg akceptacji PO | INFO |

## 3. Wyniki wg funkcjonalności / User Stories
| ID | Nazwa / Zakres | Priorytet | Liczba TC | Wynik | Powiązane błędy |
| :--- | :--- | :---: | :---: | :---: | :--- |
| [TC-US08-001](../przypadki-testowe/US-08-lista-dodawanie-z-promocji/tc_us08_001_dodanie_produktu_z_promocji.md) | Dodanie produktu z katalogu promocji | MUST HAVE | 1 | Passed | Brak |
| [TC-US08-002](../przypadki-testowe/US-08-lista-dodawanie-z-promocji/tc_us08_002_wlasne_wartosci_nadpisuja_promocje.md) | Wartości podane przez użytkownika mają pierwszeństwo przed danymi promocji | MUST HAVE | 1 | Passed | Brak |
| [TC-US08-003](../przypadki-testowe/US-08-lista-dodawanie-z-promocji/tc_us08_003_dodanie_z_nieistniejacej_promocji.md) | Dodanie produktu z nieistniejącej promocji | MUST HAVE | 1 | Passed | Brak |

## 4. Ryzyka, blokery i rekomendacje
- **[BUG-QA4-01](../zgloszenia-bledow/BUG-QA4-01_backend_nie_startuje_brak_schematow_listy_zakupow.md) (Critical):** na `develop` backend nie uruchamia się (`NameError` w `schemas.py`). Testy wykonano na gałęzi z poprawką. Rekomendacja GO obowiązuje dopiero po merge'u poprawki i potwierdzeniu kontraktu walidacji przez Backend (Samuel Noszczyk).
- Testy automatyczne działają na SQLite w pamięci. Zachowanie specyficzne dla PostgreSQL (np. `ILIKE` z polskimi znakami, typ `JSONB`) należy potwierdzić testem na środowisku Docker/CI.
- Testy obejmują warstwę API. Testy E2E interfejsu aplikacji pozostają do wykonania po integracji frontendu z API.
