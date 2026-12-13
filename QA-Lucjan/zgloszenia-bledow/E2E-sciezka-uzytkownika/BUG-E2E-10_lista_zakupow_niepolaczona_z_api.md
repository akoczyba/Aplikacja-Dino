---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][EPIC-05] Lista zakupów nie jest połączona z API – dane atrapy, zmiany nie są zapisywane"
Tagi: bug
---

**ID:** BUG-E2E-10
**Powiązane User Story / Epic:** US-07 / US-08 / EPIC-05 – Mobilna lista zakupów
**Środowisko:** Local – Windows 11; backend FastAPI (`uvicorn`, port 8000) + PostgreSQL 16; frontend Next.js 16 (`npm run dev`, port 3000); przeglądarka Chromium
**Wersja / Gałąź / Commit:** `develop` @ `aa19759`
**Priorytet:** Critical
**Przypisany do:** Jakub Góra – UX/Frontend
**Wykryty w:** [TC-US07-014](../../przypadki-testowe/E2E-sciezka-uzytkownika/tc_us07_014_e2e_lista_zakupow_z_konta_uzytkownika.md) – testy E2E ścieżki użytkownika, 13.12.2026

### Kroki do reprodukcji:
1. Zaloguj się na konto z pustą listą zakupów (`GET /shopping-list` → `items: []`).
2. Otwórz „Lista Zakupów”.
3. Dodaj produkt `Masło E2E` (2 szt.), usuń pozycję `Mleko 1l`.
4. Odśwież stronę.

### Aktualny rezultat:
Na starcie widać 3 pozycje z atrapy (`INITIAL_ITEMS` w `aplikacja_dino/app/lista/page.tsx`) zamiast komunikatu o pustej liście. Dodawanie, odznaczanie i usuwanie działają tylko na stanie Reacta: po odświeżeniu dodany produkt znika, a usunięty wraca. Strona nie wysyła żadnego żądania do `/shopping-list`, choć backend udostępnia `GET/POST /shopping-list`, `PATCH/DELETE /shopping-list/{id}` (przetestowane w QA-4).

Numeracja wg treści zadań sprintu: US-08 = dodawanie, odznaczanie i usuwanie, US-09 = dodawanie z promocji (w GitHub Issues #8/#9 i backlogu odwrotnie).

### Oczekiwany rezultat:
Lista wczytuje pozycje konta z `GET {API_URL}/shopping-list`; dodanie, odznaczenie i usunięcie wywołują odpowiednio `POST`, `PATCH` i `DELETE` i są widoczne po odświeżeniu.

### Załączniki / Logi:
- Brak żądań do `/shopping-list` w zakładce sieci przeglądarki
- Po dodaniu `Masło E2E`: GET http://localhost:8000/shopping-list → `"items": []`
- Po odświeżeniu `/lista`: pozycje `Mleko 1l`, `Chleb tostowy`, `Jabłka` (stan początkowy atrapy)
