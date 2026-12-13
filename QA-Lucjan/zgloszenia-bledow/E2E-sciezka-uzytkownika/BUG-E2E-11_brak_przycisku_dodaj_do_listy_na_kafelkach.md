---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][EPIC-05] Brak przycisku „Dodaj do listy” na kafelkach promocji"
Tagi: bug
---

**ID:** BUG-E2E-11
**Powiązane User Story / Epic:** US-09 / EPIC-05 – Mobilna lista zakupów
**Środowisko:** Local – Windows 11; backend FastAPI (`uvicorn`, port 8000) + PostgreSQL 16; frontend Next.js 16 (`npm run dev`, port 3000); przeglądarka Chromium
**Wersja / Gałąź / Commit:** `develop` @ `aa19759`
**Priorytet:** Major
**Przypisany do:** Jakub Góra – UX/Frontend
**Wykryty w:** [TC-US09-007](../../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us09_007_e2e_dodaj_do_listy_z_kafelka_promocji.md) – testy E2E ścieżki użytkownika, 13.12.2026

### Kroki do reprodukcji:
1. Zaloguj się na konto testowe.
2. Otwórz Pulpit i obejrzyj kafelki promocji.

### Aktualny rezultat:
Kafelki promocji nie mają przycisku „Dodaj do listy” – na Pulpicie nie ma żadnego przycisku. Backend obsługuje dodanie z promocji (`POST /shopping-list` z `promotion_id`).

Numeracja wg treści zadań sprintu: US-08 = dodawanie, odznaczanie i usuwanie, US-09 = dodawanie z promocji (w GitHub Issues #8/#9 i backlogu odwrotnie).

### Oczekiwany rezultat:
Każdy kafelek ma przycisk „Dodaj do listy”, który wywołuje `POST {API_URL}/shopping-list` z `promotion_id` i pokazuje krótkie potwierdzenie.

### Załączniki / Logi:
- `document.querySelectorAll('main button')` na Pulpicie → 0 elementów
