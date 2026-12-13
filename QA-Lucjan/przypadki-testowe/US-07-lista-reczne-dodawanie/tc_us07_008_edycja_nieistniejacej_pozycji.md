# Przypadek testowy: TC-US07-008

**ID:** TC-US07-008
**Tytuł:** Edycja nieistniejącej pozycji
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Negatywny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.

## Dane testowe
- `PATCH /shopping-list/{losowy UUID}` z `{"quantity": 2}`

## Kroki testowe
1. Wyślij żądanie `PATCH` dla identyfikatora, który nie istnieje.

## Oczekiwany rezultat (Expected Result)
- Status `404`, komunikat „Pozycja na liście zakupów nie została znaleziona.”.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_008_update_unknown_item_returns_404`
