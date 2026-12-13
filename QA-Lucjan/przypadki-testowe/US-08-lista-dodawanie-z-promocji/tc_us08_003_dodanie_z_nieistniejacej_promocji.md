# Przypadek testowy: TC-US08-003

**ID:** TC-US08-003
**Tytuł:** Dodanie produktu z nieistniejącej promocji
**Epik / User Story:** EPIC-05 / US-08: Dodawanie z promocji
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Negatywny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.

## Dane testowe
- `POST /shopping-list` z `{"promotion_id": "<losowy UUID>"}`

## Kroki testowe
1. Wyślij żądanie `POST /shopping-list`.
2. Pobierz listę `GET /shopping-list`.

## Oczekiwany rezultat (Expected Result)
- Status `404`, komunikat „Wybrana promocja nie istnieje.”.
- Lista zakupów pozostaje pusta.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us08_003_add_item_with_unknown_promotion_returns_404`
