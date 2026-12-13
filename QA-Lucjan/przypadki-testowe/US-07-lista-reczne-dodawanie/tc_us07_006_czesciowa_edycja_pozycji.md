# Przypadek testowy: TC-US07-006

**ID:** TC-US07-006
**Tytuł:** Częściowa edycja pozycji na liście
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Na liście jest „Mleko”, 1 szt., cena 2.79 zł.

## Dane testowe
- `PATCH /shopping-list/{id}` z `{"name": "  Mleko bez laktozy ", "quantity": 3, "unit": "l"}`

## Kroki testowe
1. Wyślij żądanie `PATCH` z podanymi danymi.

## Oczekiwany rezultat (Expected Result)
- Status `200`, komunikat „Zaktualizowano pozycję na liście zakupów.”.
- `name = "Mleko bez laktozy"` (przycięte), `quantity = 3`, `unit = "l"`.
- Pola nieprzesłane (`estimated_price = 2.79`, `is_purchased = false`) bez zmian.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_006_partial_update_changes_only_sent_fields`
