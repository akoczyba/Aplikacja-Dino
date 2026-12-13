# Przypadek testowy: TC-US09-005

**ID:** TC-US09-005
**Tytuł:** Czyszczenie kupionych, gdy żaden produkt nie jest kupiony
**Epik / User Story:** EPIC-05 / US-09: Odznaczanie kupionych
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Brzegowy

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Na liście jest 1 produkt niekupiony.

## Dane testowe
- `DELETE /shopping-list/purchased`

## Kroki testowe
1. Wyślij żądanie `DELETE /shopping-list/purchased`.
2. Pobierz listę zakupów.

## Oczekiwany rezultat (Expected Result)
- Status `200`, `deleted_count = 0`.
- Lista bez zmian (`total_items = 1`).

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us09_005_clear_purchased_with_nothing_purchased`
