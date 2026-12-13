# Przypadek testowy: TC-US06-006

**ID:** TC-US06-006
**Tytuł:** Pobranie listy kategorii promocji
**Epik / User Story:** EPIC-04 / US-06: Siatka przecenionych artykułów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- W bazie: promocje w kategoriach „Pieczywo”, 2 × „Nabial” oraz wyłączona promocja w kategorii „Chemia”.

## Dane testowe
- Endpoint: `GET /promotions/categories`

## Kroki testowe
1. Wyślij `GET /promotions/categories`.
2. Usuń wszystkie promocje (czysta baza) i ponów żądanie.

## Oczekiwany rezultat (Expected Result)
- Krok 1: status `200`, komunikat „Pobrano kategorie promocji.”, `data = ["Nabial", "Pieczywo"]` – unikalne, posortowane, bez kategorii z wyłączonych promocji.
- Krok 2: status `200`, pusta lista.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us06_006_categories_are_distinct_sorted_and_skip_inactive`
- Test: `test_tc_us06_006_categories_empty_when_no_promotions`
