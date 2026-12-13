---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][EPIC-02] DinoKarta z kodem kreskowym dostępna bez zalogowania"
Tagi: bug
---

**ID:** BUG-E2E-04
**Powiązane User Story / Epic:** US-03 (#3) / EPIC-02 – DinoKarta i program lojalnościowy
**Środowisko:** Local – Windows 11; backend FastAPI (`uvicorn`, port 8000) + PostgreSQL 16; frontend Next.js 16 (`npm run dev`, port 3000); przeglądarka Chromium
**Wersja / Gałąź / Commit:** `develop` @ `aa19759`
**Priorytet:** Major
**Przypisany do:** Jakub Góra – UX/Frontend
**Wykryty w:** [TC-US03-003](../../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us03_003_e2e_dinokarta_bez_logowania.md) – testy E2E ścieżki użytkownika, 13.12.2026

### Kroki do reprodukcji:
1. Wyloguj się (lub wyczyść `localStorage`).
2. Otwórz bezpośrednio `http://localhost:3000/karta`.

### Aktualny rezultat:
Wyświetla się pełna karta lojalnościowa „Jan” z kodem kreskowym `2901234567890`, saldem 120 pkt i działającym przyciskiem „Demo: +50 pkt”. Profil (`/profil`) również pokazuje dane konta demo. Niezalogowany użytkownik może pokazać przy kasie kod, który nie należy do niego.

### Oczekiwany rezultat:
Ekrany wymagające konta (Karta, Profil) przekierowują niezalogowanego użytkownika na `/login` albo pokazują komunikat z zachętą do zalogowania, bez kodu karty.

### Załączniki / Logi:
- `localStorage.getItem('access_token')` → `null`
- `/karta` → HTTP 200, treść: „POSIADACZ KARTY Jan … AKTUALNE SALDO 120 pkt”
- Źródło danych: stała `DEFAULT_DEMO_USER` w `app/karta/page.tsx` i `app/profil/page.tsx`
