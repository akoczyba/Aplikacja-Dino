# Przypadek testowy: TC-US07-011

**ID:** TC-US07-011
**Tytuł:** Usunięcie pojedynczego produktu z listy
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Na liście są produkty „Zostaje” i „Do usuniecia”.

## Dane testowe
- `DELETE /shopping-list/{id produktu „Do usuniecia”}`

## Kroki testowe
1. Wyślij żądanie `DELETE`.
2. Pobierz listę `GET /shopping-list`.

## Oczekiwany rezultat (Expected Result)
- Status `200`, komunikat „Usunięto produkt z listy zakupów.”, `data = {"deleted_id": "<id>"}`.
- Na liście pozostaje wyłącznie „Zostaje”.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_011_delete_single_item`
