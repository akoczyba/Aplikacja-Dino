---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][EPIC-02] DinoKarta pokazuje dane demo zamiast karty zalogowanego użytkownika"
Tagi: bug
---

**ID:** BUG-E2E-01
**Powiązane User Story / Epic:** US-03 (#3) / EPIC-02 – DinoKarta i program lojalnościowy
**Środowisko:** Local – Windows 11; backend FastAPI (`uvicorn`, port 8000) + PostgreSQL 16; frontend Next.js 16 (`npm run dev`, port 3000); przeglądarka Chromium
**Wersja / Gałąź / Commit:** `develop` @ `a500364`
**Priorytet:** Critical
**Przypisany do:** Jakub Góra – UX/Frontend
**Wykryty w:** [TC-US03-002](../../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us03_002_e2e_dinokarta_zalogowanego_uzytkownika.md) – testy E2E ścieżki użytkownika, 13.12.2026

### Kroki do reprodukcji:
1. Uruchom backend (port 8000) i frontend (port 3000).
2. Zarejestruj się lub zaloguj na dowolne konto (np. `e2e.marcin.01@dino-test.pl`).
3. Przejdź do zakładki „Karta” (`/karta`).

### Aktualny rezultat:
Ekran pokazuje posiadacza „Jan”, saldo 120 pkt i kod kreskowy `2901234567890`, czyli dane z `DEFAULT_DEMO_USER`, a nie kartę użytkownika (`2907072111102`, 0 pkt). Kasjer zeskanowałby cudzy, nieistniejący numer karty.

Przyczyna: `aplikacja_dino/app/karta/page.tsx:122` wywołuje względny adres `fetch('/users/me')`, więc żądanie trafia do serwera Next.js (`localhost:3000`) zamiast do API (`NEXT_PUBLIC_API_URL`, domyślnie `localhost:8000`). Odpowiedź 404 jest po cichu ignorowana (`catch {}` / brak obsługi `!response.ok`) i strona zostaje przy danych demo.

### Oczekiwany rezultat:
Ekran pokazuje imię, saldo i kod kreskowy EAN13 z numerem karty zalogowanego użytkownika, pobrane z `GET {API_URL}/users/me`. Błąd pobrania danych jest komunikowany użytkownikowi.

### Załączniki / Logi:
- GET http://localhost:3000/users/me → 404 Not Found
- Konsola: Failed to load resource: the server responded with a status of 404 (Not Found)
- Dla porównania pulpit (`app/page.tsx`) używa `${API_URL}/users/me` → GET http://localhost:8000/users/me → 200 OK
