---
Nazwa: Zgłoszenie błędu (Bug Report)
Opis: Szablon do zgłaszania defektów znalezionych podczas testów lub developmentu
Tytuł: "[BUG][EPIC-05] Backend nie uruchamia się – brak schematów listy zakupów w schemas.py"
Tagi: bug
---

**ID:** BUG-QA4-01
**Powiązane User Story / Epic:** US-07, US-08, US-09 / EPIC-05 – Mobilna lista zakupów (skutek dotyczy całego API, także US-05 i US-06)
**Środowisko:** Local (Python 3.12, `uvicorn` / `pytest`)
**Wersja / Gałąź / Commit:** `develop` / `57a32a9`
**Priorytet:** Critical
**Przypisany do:** Samuel Noszczyk – Backend/Architektura

### Kroki do reprodukcji:
1. Pobierz gałąź `develop` (commit `57a32a9`).
2. Przejdź do katalogu `backend-Dino` i zainstaluj zależności: `pip install -r requirements.txt`.
3. Uruchom API: `uvicorn app.main:app` albo zaimportuj moduł: `python -c "import app.main"`.

### Aktualny rezultat:
Aplikacja nie uruchamia się. Import modułu kończy się wyjątkiem:
```
File "backend-Dino/app/schemas.py", line 174, in <module>
    class ShoppingListItem(Base):
NameError: name 'Base' is not defined
```
Na końcu `schemas.py` wklejono klasę ORM `ShoppingListItem(Base)` (kopia z `models.py`) zamiast schematów Pydantic. W pliku brakuje schematów `ShoppingListItemCreate`, `ShoppingListItemUpdate`, `ShoppingListItemOut` i `ShoppingListSummaryOut`, których używa `main.py`. Po usunięciu samej klasy import i tak kończy się błędem `AttributeError`.

### Oczekiwany rezultat:
API uruchamia się, a endpointy `/shopping-list` przyjmują i zwracają dane zgodnie z kontraktem listy zakupów.

### Załączniki / Logi:
- Proponowana poprawka: gałąź `SPRINT2-QA-4-testy-promocje-lista`, plik `backend-Dino/app/schemas.py`. Błędną klasę ORM usunięto, a brakujące schematy dodano.
- Do potwierdzenia przez Backend są przyjęte reguły walidacji:
  - `quantity` od 1 do 999,
  - `estimated_price` ≥ 0,
  - wymagana nazwa produktu albo `promotion_id`,
  - `name` maks. 200 znaków, `unit` maks. 30 znaków.
- Po poprawce przechodzi 51 testów automatycznych w `QA-Lucjan/testy-automatyczne`, a pokrycie kodu wynosi 88%.
