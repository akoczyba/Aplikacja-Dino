# Przypadek testowy: TC-US06-003

**ID:** TC-US06-003
**Tytuł:** Filtrowanie promocji po kategorii
**Epik / User Story:** EPIC-04 / US-06: Siatka przecenionych artykułów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- W bazie są promocje w kategoriach „Nabial” i „Pieczywo”.

## Dane testowe
- Przypadek A: `category="  nabial "` (inna wielkość liter i spacje)
- Przypadek B: `category="Elektronika"` (kategoria nieistniejąca)

## Kroki testowe
1. Wyślij `GET /promotions` z danymi z Przypadku A.
2. Wyślij `GET /promotions` z danymi z Przypadku B.

## Oczekiwany rezultat (Expected Result)
- Przypadek A: status `200`, zwrócone wyłącznie promocje z kategorii „Nabial”.
- Przypadek B: status `200` i pusta lista (brak błędu).

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us06_003_filter_by_category_is_case_insensitive`
- Test: `test_tc_us06_003_unknown_category_returns_empty_list`
