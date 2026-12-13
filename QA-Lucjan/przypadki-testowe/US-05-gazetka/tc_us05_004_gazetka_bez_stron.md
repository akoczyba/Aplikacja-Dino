# Przypadek testowy: TC-US05-004

**ID:** TC-US05-004
**Tytuł:** Gazetka bez żadnych stron
**Epik / User Story:** EPIC-03 / US-05: Przeglądanie stron gazetki
**Priorytet MoSCoW:** SHOULD HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Brzegowy

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- W bazie jest aktualna gazetka bez stron.

## Dane testowe
- Endpoint: `GET /leaflet/current`

## Kroki testowe
1. Wyślij żądanie `GET /leaflet/current`.

## Oczekiwany rezultat (Expected Result)
- Status HTTP `200`.
- `total_pages = 0`, `pages = []` – brak błędu serwera.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us05_004_leaflet_without_pages`
