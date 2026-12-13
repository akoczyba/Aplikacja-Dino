# Przypadek testowy: TC-US09-004

**ID:** TC-US09-004
**Tytuł:** Wyczyszczenie kupionych produktów z listy
**Epik / User Story:** EPIC-05 / US-09: Odznaczanie kupionych
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Na liście: 1 produkt niekupiony („Niekupione”) i 2 kupione.

## Dane testowe
- `DELETE /shopping-list/purchased`

## Kroki testowe
1. Wyślij żądanie `DELETE /shopping-list/purchased`.
2. Pobierz listę zakupów.

## Oczekiwany rezultat (Expected Result)
- Status `200`, `data = {"deleted_count": 2}`, komunikat „Usunięto kupione produkty (2).”.
- Na liście pozostaje tylko „Niekupione”.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us09_004_clear_purchased_removes_only_purchased`
