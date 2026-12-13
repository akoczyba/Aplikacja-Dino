# Przypadek testowy: TC-US02-008

**ID:** TC-US02-008
**Tytuł:** Logowanie na nieistniejący adres e-mail
**Epik / User Story:** EPIC-01 / US-02: Logowanie (GitHub #22)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E / Negatywny

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest wylogowany (brak `access_token` w `localStorage`).

## Dane testowe
- E-mail: `nie.istnieje@dino-test.pl` (brak konta), hasło: `TestE2e-Dino2026`

## Kroki testowe
1. Otwórz `/login`, wpisz dane testowe i kliknij „Zaloguj się”.

## Oczekiwany rezultat (Expected Result)
- Komunikat „Nieprawidłowy adres e-mail lub hasło.” – taki sam jak przy błędnym haśle.
- Brak przekierowania i brak tokena.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Passed**. Zgodny z oczekiwanym. `POST /auth/login` → `401`, komunikat „Nieprawidłowy adres e-mail lub hasło.”.
