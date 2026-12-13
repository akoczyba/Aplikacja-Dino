# Przypadek testowy: TC-US09-002

**ID:** TC-US09-002
**Tytuł:** Kupione produkty wyświetlane na końcu listy
**Epik / User Story:** EPIC-05 / US-09: Odznaczanie kupionych
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Na liście są produkty „Pierwszy”, „Drugi”, „Trzeci”; „Pierwszy” oznaczono jako kupiony.

## Dane testowe
- Endpoint: `GET /shopping-list`

## Kroki testowe
1. Pobierz listę zakupów.

## Oczekiwany rezultat (Expected Result)
- Kolejność statusów: niekupiony, niekupiony, kupiony.
- Ostatnią pozycją jest „Pierwszy”.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us09_002_purchased_items_listed_last`
