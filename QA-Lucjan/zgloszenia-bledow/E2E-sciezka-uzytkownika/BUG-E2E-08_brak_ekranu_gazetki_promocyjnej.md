---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][EPIC-03] Brak ekranu gazetki promocyjnej we frontendzie"
Tagi: bug
---

**ID:** BUG-E2E-08
**Powiązane User Story / Epic:** US-05 (#5) / EPIC-03 – Cyfrowa gazetka promocyjna
**Środowisko:** Local – Windows 11; backend FastAPI (`uvicorn`, port 8000) + PostgreSQL 16; frontend Next.js 16 (`npm run dev`, port 3000); przeglądarka Chromium
**Wersja / Gałąź / Commit:** `develop` @ `aa19759`
**Priorytet:** Major
**Przypisany do:** Jakub Góra – UX/Frontend
**Wykryty w:** [TC-US05-005](../../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us05_005_e2e_przegladanie_gazetki_w_aplikacji.md) – testy E2E ścieżki użytkownika, 13.12.2026

### Kroki do reprodukcji:
1. Zasil bazę `python seed.py` (gazetka z 5 stronami).
2. Uruchom aplikację i poszukaj gazetki w menu oraz na Pulpicie.
3. Otwórz `http://localhost:3000/gazetka`.

### Aktualny rezultat:
W aplikacji nie ma sekcji gazetki: brak pozycji w menu, brak odnośnika na Pulpicie, `/gazetka` zwraca 404 (w `aplikacja_dino/app/` nie istnieje odpowiedni katalog). Backend jest gotowy: `GET /leaflet/current` zwraca gazetkę z datami 2026-12-01 – 2026-12-31 i 5 stronami.

### Oczekiwany rezultat:
Ekran gazetki pobiera `GET {API_URL}/leaflet/current` i pokazuje kolejne strony, datę obowiązywania oraz przyciski nawigacji między stronami.

### Załączniki / Logi:
- GET http://localhost:3000/gazetka → 404 Not Found
- Brak żądań do `/leaflet/current` z przeglądarki
- GET http://localhost:8000/leaflet/current → 200, „Gazetka Promocyjna Dino — Świąteczne Oszczędzanie”
