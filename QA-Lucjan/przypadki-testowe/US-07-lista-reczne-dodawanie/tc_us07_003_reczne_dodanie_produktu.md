# Przypadek testowy: TC-US07-003

**ID:** TC-US07-003
**Tytuł:** Ręczne dodanie produktu do listy zakupów
**Epik / User Story:** EPIC-05 / US-07: Ręczne dodawanie
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.

## Dane testowe
- Przypadek A: `{"name": "  Chleb tostowy  "}`
- Przypadek B: `{"name": "Jablka", "quantity": 2, "unit": "kg", "estimated_price": "3.50"}`

## Kroki testowe
1. Wyślij `POST /shopping-list` z danymi z Przypadku A.
2. Wyczyść bazę, wyślij `POST /shopping-list` z danymi z Przypadku B.
3. Wyślij `GET /shopping-list`.

## Oczekiwany rezultat (Expected Result)
- Status `201`, komunikat „Dodano produkt do listy zakupów.”.
- Przypadek A: nazwa przycięta do „Chleb tostowy”, `quantity = 1`, `unit = "szt."`, `is_purchased = false`, `promotion_id = null`, `estimated_price = null`, `id` w formacie UUID.
- Przypadek B: produkt widoczny na liście z jednostką „kg”, `total_items = 1`.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us07_003_add_manual_item_with_defaults`
- Test: `test_tc_us07_003_added_item_is_visible_on_list`
