---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][EPIC-01] Profil pokazuje konto demo – adres API w pojedynczych cudzysłowach"
Tagi: bug
---

**ID:** BUG-E2E-03
**Powiązane User Story / Epic:** US-02 (#22) / EPIC-01 – Moduł autentykacji i konta użytkownika
**Środowisko:** Local – Windows 11; backend FastAPI (`uvicorn`, port 8000) + PostgreSQL 16; frontend Next.js 16 (`npm run dev`, port 3000); przeglądarka Chromium
**Wersja / Gałąź / Commit:** `develop` @ `a500364`
**Priorytet:** Major
**Przypisany do:** Jakub Góra – UX/Frontend
**Wykryty w:** [TC-US02-006](../../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us02_006_e2e_profil_danych_zalogowanego_uzytkownika.md) – testy E2E ścieżki użytkownika, 13.12.2026

### Kroki do reprodukcji:
1. Zaloguj się na konto testowe.
2. Przejdź do zakładki „Profil” (`/profil`).

### Aktualny rezultat:
Profil pokazuje „Jan”, `test@email.pl`, `+48500600700`, kartę `2901234567890`, 120 pkt i „Konto (podgląd demo)”. Przełączniki zgód pokazują dane demo (push „Włączone”, choć konto ma `marketing_push = false`).

Przyczyna: `aplikacja_dino/app/profil/page.tsx:73` – `fetch('${API_URL}/users/me', …)` używa pojedynczych cudzysłowów zamiast backticków, więc `${API_URL}` nie jest podstawiane i żądanie idzie pod dosłowny adres `/${API_URL}/users/me`. Dodatkowo `profil/page.tsx:113` (`/users/me/loyalty/demo-points`) i `:165` (`/users/me/consents`) używają adresów względnych – zmiana zgód zapisuje się tylko lokalnie.

### Oczekiwany rezultat:
Profil pokazuje dane zalogowanego użytkownika z `GET {API_URL}/users/me`, a zmiana zgód wywołuje `PATCH {API_URL}/users/me/consents` i jest zapisywana.

### Załączniki / Logi:
- GET http://localhost:3000/$%7BAPI_URL%7D/users/me → 404 Not Found
- Konsola: Failed to load resource: the server responded with a status of 404 (Not Found)
