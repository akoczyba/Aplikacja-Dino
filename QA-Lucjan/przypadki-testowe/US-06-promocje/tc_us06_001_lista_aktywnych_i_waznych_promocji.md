# Przypadek testowy: TC-US06-001

**ID:** TC-US06-001
**Tytuł:** Wyświetlenie wyłącznie aktywnych promocji ważnych dzisiaj
**Epik / User Story:** EPIC-04 / US-06: Siatka przecenionych artykułów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- W bazie są 4 promocje: aktualna, wygasła wczoraj, startująca jutro i wyłączona (`is_active = false`).
- Dodatkowo: promocje ważne od dziś oraz kończące się dziś (dni graniczne).

## Dane testowe
- Endpoint: `GET /promotions` (bez parametrów)
- Promocja aktualna: „Ser zolty Gouda”, cena regularna 3.99 zł, promocyjna 2.79 zł

## Kroki testowe
1. Wyślij żądanie `GET /promotions`.
2. Sprawdź listę tytułów oraz komplet pól pojedynczej promocji.
3. Powtórz dla promocji w dniach granicznych ważności.

## Oczekiwany rezultat (Expected Result)
- Status HTTP `200`, `success = true`, komunikat „Pobrano listę promocji.”.
- Lista zawiera tylko promocję aktualną; wygasła, przyszła i wyłączona nie są zwracane.
- Każda promocja ma pola: `id, title, description, category, regular_price, promo_price, discount_label, unit, image_url, requires_app_card, valid_from, valid_to`.
- `promo_price` < `regular_price`.
- Promocje z `valid_from = dziś` oraz `valid_to = dziś` są widoczne.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us06_001_lists_only_active_and_currently_valid_promotions`
- Test: `test_tc_us06_001_promotion_contract_fields`
- Test: `test_tc_us06_001_promotion_valid_on_boundary_days`
