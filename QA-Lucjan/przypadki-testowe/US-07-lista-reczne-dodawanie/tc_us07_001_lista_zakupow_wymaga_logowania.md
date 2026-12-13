# Przypadek testowy: TC-US07-001

**ID:** TC-US07-001
**Tytuł:** Lista zakupów wymaga zalogowania
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Bezpieczeństwo

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik nie jest zalogowany.

## Dane testowe
- Endpointy: `GET/POST /shopping-list`, `PATCH/DELETE /shopping-list/{id}`, `DELETE /shopping-list/purchased`
- Niepoprawny token: `Bearer to-nie-jest-jwt`

## Kroki testowe
1. Wywołaj każdy z endpointów listy zakupów bez nagłówka `Authorization`.
2. Wywołaj `GET /shopping-list` z niepoprawnym tokenem.

## Oczekiwany rezultat (Expected Result)
- Każde żądanie zwraca status `401` i `success = false`.
- Dla niepoprawnego tokena komunikat: „Sesja wygasła lub token jest nieprawidłowy.”.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_001_invalid_token_returns_401`
- Test: `test_tc_us07_001_shopping_list_requires_authentication`
