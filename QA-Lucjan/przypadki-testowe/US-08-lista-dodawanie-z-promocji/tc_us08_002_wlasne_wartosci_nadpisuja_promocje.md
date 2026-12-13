# Przypadek testowy: TC-US08-002

**ID:** TC-US08-002
**Tytuł:** Wartości podane przez użytkownika mają pierwszeństwo przed danymi promocji
**Epik / User Story:** EPIC-05 / US-08: Dodawanie z promocji
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- W katalogu jest promocja „Ser Gouda”, jednostka „kg”, cena 19.99 zł.

## Dane testowe
- `POST /shopping-list` z `{"promotion_id": "<id>", "name": "Ser do kanapek", "unit": "opak.", "estimated_price": "7.00"}`

## Kroki testowe
1. Wyślij żądanie `POST /shopping-list`.

## Oczekiwany rezultat (Expected Result)
- Status `201`.
- `name = "Ser do kanapek"`, `unit = "opak."`, `estimated_price = 7.00`.
- Pozycja pozostaje powiązana z promocją (`promotion_id`).

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us08_002_explicit_values_override_promotion`
