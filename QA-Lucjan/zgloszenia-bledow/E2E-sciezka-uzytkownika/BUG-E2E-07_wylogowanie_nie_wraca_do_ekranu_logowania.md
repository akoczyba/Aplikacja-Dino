---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][EPIC-01] Po wylogowaniu aplikacja nie wraca do ekranu logowania"
Tagi: bug
---

**ID:** BUG-E2E-07
**Powiązane User Story / Epic:** US-02 (#22) / EPIC-01 – Moduł autentykacji i konta użytkownika
**Środowisko:** Local – Windows 11; backend FastAPI (`uvicorn`, port 8000) + PostgreSQL 16; frontend Next.js 16 (`npm run dev`, port 3000); przeglądarka Chromium
**Wersja / Gałąź / Commit:** `develop` @ `aa19759`
**Priorytet:** Major
**Przypisany do:** Jakub Góra – UX/Frontend
**Wykryty w:** [TC-US02-005](../../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_005_e2e_wylogowanie.md) – testy E2E ścieżki użytkownika, 13.12.2026

### Kroki do reprodukcji:
1. Zaloguj się na konto testowe.
2. Przejdź do „Profil” i kliknij „Wyloguj”.

### Aktualny rezultat:
Token zostaje usunięty, ale aplikacja zostaje na `/profil` i pokazuje dane konta demo („Jan”, `test@email.pl`, 120 pkt). Kryterium akceptacji US-02 wymaga powrotu do ekranu logowania.

Przyczyna: `handleLogout` w `aplikacja_dino/app/profil/page.tsx` (ok. linii 203) usuwa token i ustawia `DEFAULT_DEMO_USER`, ale nie wywołuje `router.push('/login')`.

### Oczekiwany rezultat:
Po kliknięciu „Wyloguj” token jest usuwany, a aplikacja przechodzi na ekran logowania `/login`.

### Załączniki / Logi:
- Po kliknięciu „Wyloguj” (3 s): `location.pathname` → `/profil`, `localStorage.getItem('access_token')` → `null`
