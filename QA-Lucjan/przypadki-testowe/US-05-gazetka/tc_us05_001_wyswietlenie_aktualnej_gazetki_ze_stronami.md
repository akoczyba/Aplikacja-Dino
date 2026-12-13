# Przypadek testowy: TC-US05-001

**ID:** TC-US05-001
**Tytuł:** Wyświetlenie aktualnej gazetki ze stronami w poprawnej kolejności
**Epik / User Story:** EPIC-03 / US-05: Przeglądanie stron gazetki
**Priorytet MoSCoW:** SHOULD HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- W bazie istnieje gazetka „Gazetka 14-20 grudnia” z `is_current = true` i 4 stronami zapisanymi w odwrotnej kolejności (4, 3, 2, 1).

## Dane testowe
- Endpoint: `GET /leaflet/current`
- Liczba stron gazetki: `4`

## Kroki testowe
1. Wyślij żądanie `GET /leaflet/current` (bez logowania).
2. Sprawdź pola `title`, `total_pages` oraz kolejność listy `pages`.

## Oczekiwany rezultat (Expected Result)
- Status HTTP `200`, `success = true`, komunikat „Pobrano aktualną gazetkę promocyjną.”.
- `title` = „Gazetka 14-20 grudnia”, `total_pages = 4`.
- Strony posortowane rosnąco po `page_number`: 1, 2, 3, 4; każda strona ma `image_url`.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us05_001_current_leaflet_with_pages_in_order`
