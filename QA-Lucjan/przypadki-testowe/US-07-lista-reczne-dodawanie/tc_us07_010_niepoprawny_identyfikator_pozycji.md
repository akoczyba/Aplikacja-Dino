# Przypadek testowy: TC-US07-010

**ID:** TC-US07-010
**Tytuł:** Niepoprawny format identyfikatora pozycji
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Negatywny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.

## Dane testowe
- `PATCH /shopping-list/123`

## Kroki testowe
1. Wyślij żądanie `PATCH` z identyfikatorem, który nie jest UUID.

## Oczekiwany rezultat (Expected Result)
- Status `422`, `error_code = "VALIDATION_ERROR"`.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_010_malformed_item_id_returns_422`
