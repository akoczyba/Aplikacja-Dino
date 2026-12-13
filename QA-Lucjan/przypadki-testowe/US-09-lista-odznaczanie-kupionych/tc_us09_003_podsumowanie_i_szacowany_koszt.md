# Przypadek testowy: TC-US09-003

**ID:** TC-US09-003
**Tytuł:** Podsumowanie listy i szacowany koszt pozostałych zakupów
**Epik / User Story:** EPIC-05 / US-09: Odznaczanie kupionych
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- Użytkownik jest zarejestrowany (`POST /auth/register`) i posiada ważny token JWT.

## Dane testowe
- Mleko 2 × 2.79 zł
- Masło 1 × 6.49 zł
- Sól – bez ceny
- Kawa 1 × 20.00 zł – oznaczona jako kupiona

## Kroki testowe
1. Dodaj produkty z danych testowych i oznacz „Kawa” jako kupioną.
2. Pobierz listę `GET /shopping-list`.

## Oczekiwany rezultat (Expected Result)
- `total_items = 4`, `purchased_items = 1`, `remaining_items = 3`.
- `estimated_total = 12.07` – liczone tylko dla niekupionych; produkt bez ceny liczony jako 0.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_shopping_list_api.py`
- Test: `test_tc_us09_003_summary_counts_and_estimated_total`
