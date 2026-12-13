# Przypadek testowy: TC-US02-004

**ID:** TC-US02-004
**Tytuł:** Logowanie z błędnym hasłem
**Epik / User Story:** EPIC-01 / US-02: Logowanie (GitHub #22)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E / Negatywny

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest wylogowany (brak `access_token` w `localStorage`).

## Dane testowe
- E-mail: `e2e.marcin.01@dino-test.pl`, hasło: `ZleHaslo-123`

## Kroki testowe
1. Otwórz `/login`, wpisz dane testowe i kliknij „Zaloguj się”.

## Oczekiwany rezultat (Expected Result)
- `POST /auth/login` → `401`.
- Komunikat „Nieprawidłowy adres e-mail lub hasło.”.
- Brak przekierowania i brak tokena.

## Wynik wykonania (13.12.2026, `develop` @ `a500364`)
**Passed**. Zgodny z oczekiwanym.
