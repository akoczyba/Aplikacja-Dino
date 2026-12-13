# Przypadek testowy: TC-US05-002

**ID:** TC-US05-002
**Tytuł:** Komunikat o braku aktualnej gazetki
**Epik / User Story:** EPIC-03 / US-05: Przeglądanie stron gazetki
**Priorytet MoSCoW:** SHOULD HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** API / Negatywny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- W bazie jest wyłącznie gazetka z `is_current = false`.

## Dane testowe
- Endpoint: `GET /leaflet/current`

## Kroki testowe
1. Wyślij żądanie `GET /leaflet/current`.

## Oczekiwany rezultat (Expected Result)
- Status HTTP `404`, `success = false`, `error_code = "HTTP_404"`.
- Komunikat po polsku: „Brak aktywnej gazetki promocyjnej.”, `data = null`.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us05_002_no_current_leaflet_returns_404`
