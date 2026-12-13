# Przypadek testowy: TC-US01-004

**ID:** TC-US01-004
**Tytuł:** Walidacja formularza rejestracji: niezgodne hasła i zajęty e-mail
**Epik / User Story:** EPIC-01 / US-01: Rejestracja (GitHub #21)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E / Negatywny

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Konto `e2e.marcin.01@dino-test.pl` już istnieje (TC-US01-003).

## Dane testowe
- Przypadek A: hasło `TestE2e-Dino2026`, powtórzenie `Inne-Haslo-2026`
- Przypadek B: e-mail `e2e.marcin.01@dino-test.pl`, poprawne i zgodne hasła

## Kroki testowe
1. Wypełnij formularz danymi z Przypadku A, zaznacz wymagane zgody i wyślij.
2. Popraw powtórzenie hasła (Przypadek B) i wyślij ponownie.

## Oczekiwany rezultat (Expected Result)
- A: komunikat „Hasła nie są identyczne.”, brak żądania do API.
- B: `POST /auth/register` → `409`, komunikat „Konto z tym adresem e-mail już istnieje.”, brak przekierowania i tokena.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Passed**. Zgodny z oczekiwanym.
