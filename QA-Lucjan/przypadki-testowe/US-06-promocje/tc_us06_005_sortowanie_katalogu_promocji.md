# Przypadek testowy: TC-US06-005

**ID:** TC-US06-005
**Tytuł:** Sortowanie katalogu promocji
**Epik / User Story:** EPIC-04 / US-06: Siatka przecenionych artykułów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- W bazie: „Ser” (Nabial), „Bulki” (Pieczywo), „Jogurt” (Nabial).

## Dane testowe
- Endpoint: `GET /promotions`

## Kroki testowe
1. Wyślij `GET /promotions` i odczytaj kolejność tytułów.

## Oczekiwany rezultat (Expected Result)
- Kolejność: „Jogurt”, „Ser”, „Bulki” – sortowanie po kategorii, następnie po tytule.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us06_005_promotions_sorted_by_category_then_title`
