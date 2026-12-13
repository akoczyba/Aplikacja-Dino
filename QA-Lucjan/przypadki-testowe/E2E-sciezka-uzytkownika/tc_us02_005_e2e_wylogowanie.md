# Przypadek testowy: TC-US02-005

**ID:** TC-US02-005
**Tytuł:** Wylogowanie z aplikacji
**Epik / User Story:** EPIC-01 / US-02: Logowanie (GitHub #22)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest zalogowany kontem testowym (token `access_token` w `localStorage`).

## Dane testowe
- Konto testowe: `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026`, imię `Marcin` (utworzone w TC-US01-003)

## Kroki testowe
1. Otwórz `/profil` i kliknij „Wyloguj”.
2. Sprawdź `localStorage`.

## Oczekiwany rezultat (Expected Result)
- Token `access_token` zostaje usunięty.
- Aplikacja informuje o wylogowaniu.

## Wynik wykonania (13.12.2026, `develop` @ `a500364`)
**Passed**. Zgodny z oczekiwanym. Komunikat: „Wylogowano. Wyświetlane są dane podglądowe trybu demo.”.
