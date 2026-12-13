# Przypadek testowy: TC-US05-003

**ID:** TC-US05-003
**Tytuł:** Wybór najnowszej z kilku aktualnych gazetek
**Epik / User Story:** EPIC-03 / US-05: Przeglądanie stron gazetki
**Priorytet MoSCoW:** SHOULD HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- W bazie są dwie gazetki z `is_current = true`: „Starsza” (`valid_from` = dziś − 7 dni) i „Nowsza” (`valid_from` = dziś).

## Dane testowe
- Endpoint: `GET /leaflet/current`

## Kroki testowe
1. Wyślij żądanie `GET /leaflet/current`.

## Oczekiwany rezultat (Expected Result)
- Status HTTP `200`.
- Zwrócona zostaje gazetka „Nowsza” (najpóźniejsze `valid_from`).

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us05_003_newest_current_leaflet_wins`
