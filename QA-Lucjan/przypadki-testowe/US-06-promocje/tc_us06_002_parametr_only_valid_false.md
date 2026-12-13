# Przypadek testowy: TC-US06-002

**ID:** TC-US06-002
**Tytuł:** Parametr only_valid=false pokazuje także promocje spoza terminu
**Epik / User Story:** EPIC-04 / US-06: Siatka przecenionych artykułów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Funkcjonalny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).
- W bazie: promocja aktualna, wygasła oraz wyłączona.

## Dane testowe
- Endpoint: `GET /promotions?only_valid=false`

## Kroki testowe
1. Wyślij żądanie `GET /promotions?only_valid=false`.

## Oczekiwany rezultat (Expected Result)
- Status HTTP `200`.
- Lista zawiera promocję aktualną i wygasłą.
- Promocja wyłączona (`is_active = false`) nie jest zwracana.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us06_002_only_valid_false_includes_expired_but_not_inactive`
