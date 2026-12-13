# Raport z Testów – Aplikacja mobilna Dino
**Sprint / Wydanie:** Sprint 3 / Automatyczne testy E2E (Playwright) kryteriów akceptacji US-01 – US-09
**Data:** 13.12.2026
**Autor (QA / Tester):** Lucjan Klarecki

## 1. Podsumowanie wykonawcze
- **Rekomendacja QA:** NO-GO
- **Zakres weryfikacji:** 21 automatycznych testów E2E (Playwright 1.66, Chromium) dla kryteriów akceptacji US-01 – US-09. Środowisko lokalne: frontend Next.js (`npm run dev`, port 3000), backend FastAPI (port 8000), PostgreSQL 16 z danymi `seed.py`. Wersja kodu aplikacji: `develop` @ `aa19759`.
- **Krótka ocena jakości:** Wyniki automatyczne potwierdzają wyniki testów manualnych ([raport_E2E_sciezka_uzytkownika.md](raport_E2E_sciezka_uzytkownika.md)): wszystkie 12 niezaliczonych testów odpowiada zgłoszonym błędom BUG-E2E-02 … BUG-E2E-11. Rejestracja (US-01) i logowanie (US-02, bez wylogowania) działają poprawnie.

## 2. Metryki wykonania testów i jakości
| Metryka | Wynik | Wartość docelowa / Próg | Status |
| :--- | :---: | :---: | :---: |
| Wykonane testy automatyczne | 21 / 21 (100%) | 100% | OK |
| Zdawalność testów (Pass Rate) | 43% (9 / 21) | >= 95% | NOK |
| User Stories spełniające wszystkie kryteria | 1 / 9 (US-01) | 9 / 9 | NOK |
| Niezaliczone testy bez zgłoszonego błędu | 0 | 0 | OK |
| Czas wykonania | ~1,5 min | — | INFO |

## 3. Wyniki wg User Stories
| US | Testy | Wynik | Niezaliczone (błąd) |
| :--- | :---: | :---: | :--- |
| US-01 Rejestracja ze zgodami RODO | 5 | 5 / 5 | — |
| US-02 Logowanie i wylogowanie (JWT) | 6 | 3 / 6 | TC-US02-005 (BUG-E2E-07), TC-US02-006 (BUG-E2E-03), TC-US02-007 (BUG-E2E-05) |
| US-03 DinoKarta EAN13 | 2 | 0 / 2 | TC-US03-002 (BUG-E2E-01), TC-US03-003 (BUG-E2E-04) |
| US-04 Punkty demo +50 | 1 | 0 / 1 | TC-US04-002 (BUG-E2E-02, BUG-E2E-03) – saldo w bazie 0 zamiast 50 |
| US-05 Gazetka | 1 | 0 / 1 | TC-US05-005 (BUG-E2E-08) – brak sekcji gazetki |
| US-06 Filtr kategorii | 1 | 0 / 1 | TC-US06-009 (BUG-E2E-09) – brak wyboru kategorii |
| US-07 Lista zakupów konta | 1 | 0 / 1 | TC-US07-014 (BUG-E2E-10) – dane atrapy zamiast pustej listy |
| US-08 Dodawanie, odznaczanie, usuwanie | 3 | 1 / 3 | TC-US08-004, TC-US08-006 (BUG-E2E-10) – brak zapisu w bazie |
| US-09 Dodawanie z promocji | 1 | 0 / 1 | TC-US09-007 (BUG-E2E-11) – brak przycisku „Dodaj do listy” |

Testy zaliczone: TC-US01-003, TC-US01-004 (zajęty e-mail, różne hasła), TC-US01-005 (wariant A i B), TC-US02-003, TC-US02-004, TC-US02-008, TC-US08-005.

## 4. Ryzyka, blokery i rekomendacje
- Testy są gotowe do retestu: po poprawkach frontendu wystarczy `npx playwright test` – niezaliczone testy powinny przejść bez zmian w skryptach.
- Selektory opierają się na tekstach i placeholderach UI; zmiana napisów wymaga aktualizacji testów. Rekomendacja dla frontendu: atrybuty `data-testid`.
- Testy US-05, US-06 i US-09 zakładają nazwy elementów, których jeszcze nie ma (link „Gazetka”, przycisk kategorii, „Dodaj do listy”) – po implementacji mogą wymagać dopasowania selektorów.
- Rekomendacja: dodać uruchamianie testów do CI (GitHub Actions) obok testów Pytest.
- Szczegóły (zrzuty ekranu, nagrania *trace*): raport HTML generowany lokalnie w `testy-e2e-playwright/playwright-report/` (`npx playwright show-report`).
