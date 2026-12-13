---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][EPIC-01] Nagłówek na ekranach Karta i Profil zawsze pokazuje przycisk „Logowanie”"
Tagi: bug
---

**ID:** BUG-E2E-05
**Powiązane User Story / Epic:** US-02 (#22) / EPIC-01 – Moduł autentykacji i konta użytkownika
**Środowisko:** Local – Windows 11; backend FastAPI (`uvicorn`, port 8000) + PostgreSQL 16; frontend Next.js 16 (`npm run dev`, port 3000); przeglądarka Chromium
**Wersja / Gałąź / Commit:** `develop` @ `a500364`
**Priorytet:** Minor
**Przypisany do:** Jakub Góra – UX/Frontend
**Wykryty w:** [TC-US02-007](../../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_007_e2e_naglowek_odzwierciedla_stan_logowania.md) – testy E2E ścieżki użytkownika, 13.12.2026

### Kroki do reprodukcji:
1. Zaloguj się na konto testowe.
2. Na pulpicie sprawdź nagłówek („Cześć, Marcin”).
3. Przejdź do `/karta`, a następnie `/profil`.

### Aktualny rezultat:
Na `/karta` i `/profil` w nagłówku jest czerwony przycisk „Logowanie”, a powitanie znika. Przycisk jest wpisany na stałe (`karta/page.tsx:216–221`, `profil/page.tsx:228–233`), bez sprawdzania stanu logowania.

### Oczekiwany rezultat:
Nagłówek wygląda tak samo na wszystkich ekranach: dla zalogowanego użytkownika „Cześć, {imię}”, przycisk „Logowanie” tylko po wylogowaniu (najlepiej wspólny komponent nagłówka).

### Załączniki / Logi:
- `/` → nagłówek: „Cześć, Marcin”
- `/karta` → nagłówek: link „Logowanie” (href=/login)
- `/profil` → nagłówek: link „Logowanie” (href=/login)
