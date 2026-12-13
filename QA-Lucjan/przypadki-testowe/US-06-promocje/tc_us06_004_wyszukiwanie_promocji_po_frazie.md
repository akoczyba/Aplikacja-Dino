# Przypadek testowy: TC-US06-004

**ID:** TC-US06-004
**Tytuł:** Wyszukiwanie promocji po frazie w tytule i opisie
**Epik / User Story:** EPIC-04 / US-06: Siatka przecenionych artykułów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- W bazie: „Kawa mielona” (opis „Arabica 500 g”), „Herbata czarna” (opis „Ekspresowa, 100 torebek”), „Maslo extra”, „Sok jablkowy” (Napoje), „Jablka Ligol” (Owoce).

## Dane testowe
- `search=KAWA`
- `search=torebek`
- `search=jablk&category=Owoce`

## Kroki testowe
1. Wyślij `GET /promotions?search=KAWA`.
2. Wyślij `GET /promotions?search=torebek`.
3. Wyślij `GET /promotions?search=jablk&category=Owoce`.

## Oczekiwany rezultat (Expected Result)
- Krok 1: zwrócona tylko „Kawa mielona” (wielkość liter bez znaczenia).
- Krok 2: zwrócona tylko „Herbata czarna” (dopasowanie w opisie).
- Krok 3: zwrócone tylko „Jablka Ligol” – fraza i kategoria łączone warunkiem AND.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us06_004_search_and_category_are_combined`
- Test: `test_tc_us06_004_search_matches_title_and_description`
