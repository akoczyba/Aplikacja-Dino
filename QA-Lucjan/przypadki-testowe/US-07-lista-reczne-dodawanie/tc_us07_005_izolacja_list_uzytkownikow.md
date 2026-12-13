# Przypadek testowy: TC-US07-005

**ID:** TC-US07-005
**Tytuł:** Użytkownik widzi wyłącznie własną listę zakupów
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Bezpieczeństwo

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Istnieje drugi, niezależny użytkownik z własnym tokenem JWT.
- Pierwszy użytkownik ma na liście produkt „Produkt Marcina”.

## Dane testowe
- Endpoint: `GET /shopping-list` z tokenem drugiego użytkownika

## Kroki testowe
1. Wyślij `GET /shopping-list` jako drugi użytkownik.

## Oczekiwany rezultat (Expected Result)
- Status `200`, `items = []`, `total_items = 0` – produkty pierwszego użytkownika nie są widoczne.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_005_users_see_only_their_own_list`
