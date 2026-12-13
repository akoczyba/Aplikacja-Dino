# Przypadek testowy: TC-US06-007

**ID:** TC-US06-007
**Tytuł:** Katalog promocji dostępny bez logowania
**Epik / User Story:** EPIC-04 / US-06: Siatka przecenionych artykułów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- W bazie jest co najmniej jedna aktywna promocja.
- Użytkownik nie jest zalogowany (brak nagłówka `Authorization`).

## Dane testowe
- `GET /promotions`, `GET /promotions/categories`

## Kroki testowe
1. Wyślij `GET /promotions` bez tokena.
2. Wyślij `GET /promotions/categories` bez tokena.

## Oczekiwany rezultat (Expected Result)
- Oba żądania zwracają status `200` – katalog jest publiczny.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us06_007_promotions_are_public`
