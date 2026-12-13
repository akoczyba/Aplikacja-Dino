# Przypadek testowy: TC-US02-003

**ID:** TC-US02-003
**Tytuł:** Logowanie poprawnymi danymi przez formularz aplikacji
**Epik / User Story:** EPIC-01 / US-02: Logowanie (GitHub #22)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest wylogowany (brak `access_token` w `localStorage`).

## Dane testowe
- Konto testowe: `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026`, imię `Marcin` (utworzone w TC-US01-003)

## Kroki testowe
1. Otwórz `http://localhost:3000/login`.
2. Wpisz e-mail i hasło konta testowego, kliknij „Zaloguj się”.

## Oczekiwany rezultat (Expected Result)
- `POST /auth/login` → `200`.
- Przekierowanie na pulpit, w nagłówku „Cześć, Marcin”.
- Token zapisany w `localStorage`.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Passed**. Zgodny z oczekiwanym.
