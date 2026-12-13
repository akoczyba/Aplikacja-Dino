# Przypadek testowy: TC-US09-001

**ID:** TC-US09-001
**Tytuł:** Oznaczenie produktu jako kupiony i cofnięcie oznaczenia
**Epik / User Story:** EPIC-05 / US-09: Odznaczanie kupionych
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Na liście jest „Jajka”, 10 szt.

## Dane testowe
- `PATCH /shopping-list/{id}` z `{"is_purchased": true}`, następnie z `{"is_purchased": false}`

## Kroki testowe
1. Oznacz produkt jako kupiony.
2. Cofnij oznaczenie.

## Oczekiwany rezultat (Expected Result)
- Krok 1: status `200`, `is_purchased = true`.
- Krok 2: status `200`, `is_purchased = false`.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us09_001_mark_item_as_purchased_and_back`
