---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][—] Pozycja menu „Kupony” prowadzi do strony 404"
Tagi: bug
---

**ID:** BUG-E2E-06
**Powiązane User Story / Epic:** — (nawigacja aplikacji)
**Środowisko:** Local – Windows 11; backend FastAPI (`uvicorn`, port 8000) + PostgreSQL 16; frontend Next.js 16 (`npm run dev`, port 3000); przeglądarka Chromium
**Wersja / Gałąź / Commit:** `develop` @ `a500364`
**Priorytet:** Minor
**Przypisany do:** Jakub Góra – UX/Frontend
**Wykryty w:** [TC-NAV-001](../../przypadki-testowe/E2E-sciezka-uzytkownika/tc_nav_001_e2e_pozycje_menu_prowadza_do_ekranow.md) – testy E2E ścieżki użytkownika, 13.12.2026

### Kroki do reprodukcji:
1. Otwórz dowolny ekran aplikacji.
2. W menu bocznym kliknij „Kupony”.

### Aktualny rezultat:
Otwiera się domyślna strona Next.js „404 – This page could not be found.” (w repozytorium brak `app/kupony/page.tsx`; link jest w `page.tsx:166`, `karta/page.tsx:249`, `lista/page.tsx:115`, `profil/page.tsx:261`).

### Oczekiwany rezultat:
Pozycja menu prowadzi do istniejącego ekranu albo jest ukryta/oznaczona jako „wkrótce”, dopóki funkcja nie powstanie (kupony nie są częścią MVP z backlogu).

### Załączniki / Logi:
- GET http://localhost:3000/kupony → 404 Not Found
