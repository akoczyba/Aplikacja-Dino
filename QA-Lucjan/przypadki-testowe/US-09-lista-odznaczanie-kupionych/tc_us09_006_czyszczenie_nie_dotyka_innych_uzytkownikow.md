# Przypadek testowy: TC-US09-006

**ID:** TC-US09-006
**Tytuł:** Czyszczenie kupionych nie usuwa produktów innego użytkownika
**Epik / User Story:** EPIC-05 / US-09: Odznaczanie kupionych
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Bezpieczeństwo

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- Istnieje drugi, niezależny użytkownik z własnym tokenem JWT.
- Pierwszy użytkownik ma kupiony produkt „Kupione Marcina”.

## Dane testowe
- `DELETE /shopping-list/purchased` wysłany przez drugiego użytkownika

## Kroki testowe
1. Wyślij żądanie jako drugi użytkownik.
2. Pobierz listę pierwszego użytkownika.

## Oczekiwany rezultat (Expected Result)
- Odpowiedź drugiego użytkownika: `deleted_count = 0`.
- Pierwszy użytkownik nadal ma `purchased_items = 1`.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us09_006_clear_purchased_does_not_touch_other_users`
