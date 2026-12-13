# Przypadek testowy: TC-US07-002

**ID:** TC-US07-002
**Tytuł:** Pusta lista zakupów nowego użytkownika
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Użytkownik nie dodał jeszcze żadnych produktów.

## Dane testowe
- Endpoint: `GET /shopping-list`

## Kroki testowe
1. Wyślij `GET /shopping-list` z tokenem użytkownika.

## Oczekiwany rezultat (Expected Result)
- Status `200`, `items = []`.
- `total_items`, `purchased_items`, `remaining_items` oraz `estimated_total` równe 0.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_002_new_user_has_empty_list`
