# Testy E2E – Playwright (US-01 – US-09)

Automatyczne testy kryteriów akceptacji sprintu 3. Każdy test odpowiada przypadkowi testowemu z
`../przypadki-testowe/E2E-sciezka-uzytkownika/` (ID w nazwie testu), a testy powiązane ze znanym błędem
mają adnotację `bug` (np. `BUG-E2E-10`) widoczną w raporcie HTML.

Testy sprawdzają ekran (to, co widzi użytkownik) **i** stan w bazie przez API (`/users/me`, `/shopping-list`).

## Wymagania
- Node.js 20+
- Backend na `http://localhost:8000` z danymi testowymi: `cd backend-Dino; python seed.py`
- Frontend na `http://localhost:3000`: `cd aplikacja_dino; npm run dev`
- Konto testowe `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026` (TC-US01-003)

Adresy można zmienić zmiennymi `FRONTEND_URL` i `API_URL`.

## Uruchomienie
```powershell
cd QA-Lucjan\testy-e2e-playwright
npm install
npx playwright install chromium
npx playwright test
npx playwright show-report
```

Pojedyncza historia: `npx playwright test us07` · tryb podglądu: `npx playwright test --ui`.

## Pliki
| Plik | Zakres |
| :--- | :--- |
| `e2e/us01-rejestracja.spec.ts` | US-01 – rejestracja, zajęty e-mail, różne hasła, brak zgód |
| `e2e/us02-logowanie.spec.ts` | US-02 – logowanie, błędne dane, wylogowanie, profil, nagłówek |
| `e2e/us03-us04-karta.spec.ts` | US-03 – DinoKarta EAN13, US-04 – punkty demo (+50) |
| `e2e/us05-us06-promocje.spec.ts` | US-05 – gazetka, US-06 – filtr kategorii na Pulpicie |
| `e2e/us07-us09-lista.spec.ts` | US-07 – lista konta, US-08 – dodawanie/odznaczanie/usuwanie, US-09 – dodanie z promocji |
| `e2e/helpers.ts` | logowanie, konto testowe, zapytania do API |

Uwagi:
- Testy listy zakupów czyszczą listę konta testowego przez API przed i po każdym teście.
- Test rejestracji tworzy przy każdym uruchomieniu nowe konto `e2e.pw.<znacznik czasu>@dino-test.pl`.
- `test-results/` i `playwright-report/` są ignorowane przez git (zrzuty ekranu i nagrania *trace* ~10 MB).
