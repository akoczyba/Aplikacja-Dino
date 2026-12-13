# Przypadek testowy: TC-US06-008

**ID:** TC-US06-008
**Tytuł:** Niepoprawna wartość parametru filtrowania
**Epik / User Story:** EPIC-04 / US-06: Siatka przecenionych artykułów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** API / Negatywny

## Warunki wstępne (Preconditions)
- Środowisko testowe: API uruchomione z czystą bazą danych (testy automatyczne: SQLite w pamięci).

## Dane testowe
- `GET /promotions?only_valid=moze`

## Kroki testowe
1. Wyślij żądanie z niepoprawną wartością logiczną parametru `only_valid`.

## Oczekiwany rezultat (Expected Result)
- Status HTTP `422`, `success = false`, `error_code = "VALIDATION_ERROR"`.
- `field_errors` zawiera klucz `only_valid`.

## Automatyzacja
- Plik: `QA-Lucjan/testy-automatyczne/test_promotions_api.py`
- Test: `test_tc_us06_008_invalid_only_valid_param_returns_validation_error`
