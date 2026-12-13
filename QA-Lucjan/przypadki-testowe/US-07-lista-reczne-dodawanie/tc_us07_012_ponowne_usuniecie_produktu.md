# Przypadek testowy: TC-US07-012

**ID:** TC-US07-012
**Tytuł:** Ponowne usunięcie tego samego produktu
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Negatywny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Produkt „Mleko” został już usunięty z listy.

## Dane testowe
- `DELETE /shopping-list/{id usuniętego produktu}`

## Kroki testowe
1. Wyślij żądanie `DELETE` po raz drugi.

## Oczekiwany rezultat (Expected Result)
- Status `404`.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_012_delete_twice_returns_404`
