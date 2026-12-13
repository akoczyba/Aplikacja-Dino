# Przypadek testowy: TC-US08-001

**ID:** TC-US08-001
**Tytuł:** Dodanie produktu z katalogu promocji
**Epik / User Story:** EPIC-05 / US-08: Dodawanie z promocji
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.
- W katalogu jest promocja „Ziemniaki 2,5 kg”, jednostka „op.”, cena promocyjna 5.99 zł.

## Dane testowe
- `POST /shopping-list` z `{"promotion_id": "<id promocji>", "quantity": 2}`

## Kroki testowe
1. Wyślij żądanie `POST /shopping-list` z samym identyfikatorem promocji i ilością.

## Oczekiwany rezultat (Expected Result)
- Status `201`.
- Pozycja przejmuje z promocji: `name = "Ziemniaki 2,5 kg"`, `unit = "op."`, `estimated_price = 5.99`.
- `promotion_id` wskazuje promocję, `quantity = 2`.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us08_001_add_item_from_promotion_copies_promo_data`
