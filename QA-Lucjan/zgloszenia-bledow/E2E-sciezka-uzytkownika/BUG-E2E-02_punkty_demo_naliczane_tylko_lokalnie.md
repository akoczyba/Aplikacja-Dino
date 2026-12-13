---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][EPIC-02] Naliczanie punktów demo nie zapisuje salda – punkty dodawane tylko lokalnie"
Tagi: bug
---

**ID:** BUG-E2E-02
**Powiązane User Story / Epic:** US-04 (#4) / EPIC-02 – DinoKarta i program lojalnościowy
**Środowisko:** Local – Windows 11; backend FastAPI (`uvicorn`, port 8000) + PostgreSQL 16; frontend Next.js 16 (`npm run dev`, port 3000); przeglądarka Chromium
**Wersja / Gałąź / Commit:** `develop` @ `aa19759`
**Priorytet:** Major
**Przypisany do:** Jakub Góra – UX/Frontend
**Wykryty w:** [TC-US04-002](../../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us04_002_e2e_naliczenie_punktow_demo_zapis_w_bazie.md) – testy E2E ścieżki użytkownika, 13.12.2026

### Kroki do reprodukcji:
1. Zaloguj się na konto z saldem 0 pkt.
2. Przejdź do `/karta` i kliknij „Demo: +50 pkt”.
3. Odśwież stronę lub sprawdź `GET /users/me` / bazę danych.

### Aktualny rezultat:
Komunikat „Naliczono +50 pkt w trybie demo (lokalnie).”, saldo na ekranie rośnie (z wartości demo 120 do 170 pkt), ale w bazie saldo pozostaje 0 pkt i znika po odświeżeniu.

Przyczyna: `aplikacja_dino/app/karta/page.tsx:150` wywołuje względny adres `fetch('/users/me/loyalty/demo-points')` → 404 z Next.js; kod przechodzi do lokalnego fallbacku (linie 186–197). Ten sam problem jest w `app/profil/page.tsx:113`.

Backend działa poprawnie: bezpośrednie `POST http://localhost:8000/users/me/loyalty/demo-points` z `{"points": 50}` zwraca 200 i zapisuje saldo 50.

### Oczekiwany rezultat:
Kliknięcie wywołuje `POST {API_URL}/users/me/loyalty/demo-points`, saldo jest zapisane na koncie i widoczne po odświeżeniu. Fallback „lokalnie” nie powinien udawać sukcesu, gdy API zwraca błąd.

### Załączniki / Logi:
- POST http://localhost:3000/users/me/loyalty/demo-points → 404 Not Found
- Bezpośrednio do API: POST http://localhost:8000/users/me/loyalty/demo-points → 200, `"points_balance": 50`
- Baza po kliknięciu w UI: `select points_balance from loyalty_cards …` → `0`
