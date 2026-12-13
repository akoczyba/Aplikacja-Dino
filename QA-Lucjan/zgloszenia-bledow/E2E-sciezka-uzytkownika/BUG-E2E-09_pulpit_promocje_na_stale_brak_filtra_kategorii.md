---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][EPIC-04] Pulpit pokazuje promocje wpisane na stałe – brak danych z API i filtra kategorii"
Tagi: bug
---

**ID:** BUG-E2E-09
**Powiązane User Story / Epic:** US-06 (#6) / EPIC-04 – Katalog produktów i promocji
**Środowisko:** Local – Windows 11; backend FastAPI (`uvicorn`, port 8000) + PostgreSQL 16; frontend Next.js 16 (`npm run dev`, port 3000); przeglądarka Chromium
**Wersja / Gałąź / Commit:** `develop` @ `aa19759`
**Priorytet:** Major
**Przypisany do:** Jakub Góra – UX/Frontend
**Wykryty w:** [TC-US06-009](../../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us06_009_e2e_filtrowanie_promocji_po_kategorii_na_pulpicie.md) – testy E2E ścieżki użytkownika, 13.12.2026

### Kroki do reprodukcji:
1. Zasil bazę `python seed.py` (8 promocji w 4 kategoriach).
2. Otwórz Pulpit (`/`).

### Aktualny rezultat:
Pulpit pokazuje 6 kafelków zdefiniowanych w `aplikacja_dino/app/page.tsx` (np. „Kawa ziarnista Arabica 1kg”), których nie ma w bazie. Brak wyboru kategorii, a większość kafelków nie ma ceny promocyjnej ani rabatu. Frontend nie wywołuje `GET /promotions` ani `GET /promotions/categories`.

### Oczekiwany rezultat:
Pulpit pobiera promocje i kategorie z API, pozwala wybrać kategorię i pokazuje tylko jej produkty wraz z ceną promocyjną i rabatem (`promo_price`, `discount_label`).

### Załączniki / Logi:
- Brak żądań do `/promotions` z przeglądarki
- GET http://localhost:8000/promotions/categories → `["Mięso i wędliny", "Nabiał", "Napoje i kawa", "Owoce i warzywa"]`
