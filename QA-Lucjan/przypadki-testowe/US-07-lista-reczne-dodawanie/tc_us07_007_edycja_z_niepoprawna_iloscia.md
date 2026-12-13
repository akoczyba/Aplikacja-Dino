# Przypadek testowy: TC-US07-007

**ID:** TC-US07-007
**Tytuł:** Edycja pozycji z niepoprawną ilością
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** API / Negatywny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Na liście jest „Mleko”, ilość 2.

## Dane testowe
- `PATCH /shopping-list/{id}` z `{"quantity": 0}`

## Kroki testowe
1. Wyślij żądanie `PATCH`.
2. Pobierz listę `GET /shopping-list`.

## Oczekiwany rezultat (Expected Result)
- Status `422`, `field_errors` zawiera `quantity`.
- Ilość pozycji w bazie pozostaje równa 2.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_007_update_with_invalid_quantity_returns_422`
