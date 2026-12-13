# Przypadek testowy: TC-US08-005

**ID:** TC-US08-005
**Tytuł:** Odznaczenie produktu checkboxem przekreśla pozycję
**Epik / User Story:** EPIC-05 / US-08: Dodawanie, usuwanie i odznaczanie produktów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest zalogowany kontem testowym (token `access_token` w `localStorage`).
- Na liście jest produkt `Masło E2E` (TC-US08-004).

## Dane testowe
- Pozycja: `Masło E2E`

## Kroki testowe
1. Kliknij pole wyboru przy produkcie.

## Oczekiwany rezultat (Expected Result)
- Pozycja zostaje wizualnie przekreślona jako kupiona.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Passed**. Zgodny z oczekiwanym: nazwa ma `text-decoration: line-through`. Uwaga: stan nie jest zapisywany w API (BUG-E2E-10).
