# Przypadek testowy: TC-US07-013

**ID:** TC-US07-013
**Tytuł:** Próba usunięcia pozycji innego użytkownika
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Bezpieczeństwo

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Istnieje drugi, niezależny użytkownik z własnym tokenem JWT.
- Pierwszy użytkownik ma na liście „Produkt Marcina”.

## Dane testowe
- `DELETE /shopping-list/{id produktu Marcina}` wysłany przez drugiego użytkownika

## Kroki testowe
1. Wyślij żądanie `DELETE` jako drugi użytkownik.
2. Pobierz listę pierwszego użytkownika.

## Oczekiwany rezultat (Expected Result)
- Status `404`.
- Produkt pierwszego użytkownika pozostaje na liście (`total_items = 1`).

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_013_cannot_delete_other_users_item`
