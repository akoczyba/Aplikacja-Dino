# Przypadek testowy: TC-US07-009

**ID:** TC-US07-009
**Tytuł:** Próba edycji pozycji innego użytkownika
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
- `PATCH /shopping-list/{id produktu Marcina}` z `{"name": "Przejete"}` wysłany przez drugiego użytkownika

## Kroki testowe
1. Wyślij żądanie `PATCH` jako drugi użytkownik.
2. Pobierz listę pierwszego użytkownika.

## Oczekiwany rezultat (Expected Result)
- Status `404` – API nie ujawnia istnienia cudzej pozycji.
- Nazwa produktu pierwszego użytkownika nie zmienia się.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_009_cannot_update_other_users_item`
