# Przypadek testowy: TC-US02-007

**ID:** TC-US02-007
**Tytuł:** Nagłówek aplikacji odzwierciedla stan zalogowania na każdym ekranie
**Epik / User Story:** EPIC-01 / US-02: Logowanie (GitHub #22)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E / UX

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest zalogowany kontem testowym (token `access_token` w `localStorage`).

## Dane testowe
- Konto testowe: `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026`, imię `Marcin` (utworzone w TC-US01-003)

## Kroki testowe
1. Otwórz kolejno `/`, `/karta`, `/profil` i sprawdź prawą część nagłówka.

## Oczekiwany rezultat (Expected Result)
- Na każdym ekranie nagłówek pokazuje zalogowanego użytkownika; przycisk „Logowanie” nie jest widoczny.

## Wynik wykonania (13.12.2026, `develop` @ `a500364`)
**Failed**. Na `/` widoczne „Cześć, Marcin”; na `/karta` i `/profil` zawsze widoczny przycisk „Logowanie”. Zgłoszenie: [BUG-E2E-05](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-05_naglowek_pokazuje_logowanie_mimo_zalogowania.md).
