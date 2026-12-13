# Przypadek testowy: TC-US01-005

**ID:** TC-US01-005
**Tytuł:** Rejestracja bez wymaganych zgód (regulamin / RODO) jest blokowana
**Epik / User Story:** EPIC-01 / US-01: Rejestracja (GitHub #21)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E / Negatywny

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest wylogowany (brak `access_token` w `localStorage`).
- Adres `e2e.andrzej.02@dino-test.pl` nie jest zarejestrowany.

## Dane testowe
- E-mail `e2e.andrzej.02@dino-test.pl`, imię `Andrzej`, hasło i powtórzenie `TestE2e-Dino2026`
- Przypadek A: zaznaczona tylko polityka prywatności (RODO), brak regulaminu
- Przypadek B: zaznaczony tylko regulamin, brak zgody RODO

## Kroki testowe
1. Wypełnij formularz rejestracji danymi z Przypadku A i kliknij „Zarejestruj się”.
2. Zmień zgody na Przypadek B i ponownie kliknij „Zarejestruj się”.
3. Sprawdź, czy w bazie powstało konto `e2e.andrzej.02@dino-test.pl`.

## Oczekiwany rezultat (Expected Result)
- W obu przypadkach rejestracja jest zablokowana i widoczny jest czytelny komunikat błędu.
- Konto nie zostaje utworzone, token nie jest zapisywany.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Passed**. Zgodny z oczekiwanym. W obu przypadkach komunikat „Zaakceptuj regulamin oraz politykę prywatności.”, brak żądania do API, brak konta w bazie. Dodatkowo API odrzuca brak zgody (`POST /auth/register` → `400`, „Akceptacja regulaminu i polityki prywatności jest wymagana.”).
