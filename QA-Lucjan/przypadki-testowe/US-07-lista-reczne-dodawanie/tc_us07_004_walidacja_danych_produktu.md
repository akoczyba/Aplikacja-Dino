# Przypadek testowy: TC-US07-004

**ID:** TC-US07-004
**Tytuł:** Walidacja danych przy dodawaniu produktu
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** API / Negatywny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.

## Dane testowe
- Brak nazwy i promocji: `{}`
- Nazwa z samych spacji: `{"name": "   "}`
- `quantity = 0` oraz `quantity = -3`
- `estimated_price = "-1.00"`
- Nazwa dłuższa niż 200 znaków
- `promotion_id = "nie-uuid"`

## Kroki testowe
1. Dla każdego zestawu danych wyślij `POST /shopping-list`.

## Oczekiwany rezultat (Expected Result)
- Każde żądanie zwraca status `422`, `error_code = "VALIDATION_ERROR"`.
- `field_errors` wskazuje błędne pole (`body` dla braku nazwy/promocji, `quantity`, `estimated_price`, `name`, `promotion_id`).
- Żaden produkt nie zostaje dodany.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_004_invalid_item_payload_returns_422`
