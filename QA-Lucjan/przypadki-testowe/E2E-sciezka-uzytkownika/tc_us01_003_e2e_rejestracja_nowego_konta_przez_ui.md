# Przypadek testowy: TC-US01-003

**ID:** TC-US01-003
**Tytuł:** Rejestracja nowego konta przez formularz aplikacji (FE + BE + baza)
**Epik / User Story:** EPIC-01 / US-01: Rejestracja (GitHub #21)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Adres e-mail nie jest zarejestrowany w bazie.

## Dane testowe
- E-mail: `e2e.marcin.01@dino-test.pl`, imię: `Marcin`, hasło i powtórzenie: `TestE2e-Dino2026`
- Zgody: regulamin ✔, polityka prywatności ✔, powiadomienia push ✘

## Kroki testowe
1. Otwórz `http://localhost:3000/register`.
2. Wypełnij formularz danymi testowymi i kliknij „Zarejestruj się”.
3. Sprawdź przekierowanie, nagłówek pulpitu i `localStorage`.
4. Sprawdź rekord w bazie (`users`, `loyalty_cards`, `user_consents`).

## Oczekiwany rezultat (Expected Result)
- `POST /auth/register` → `201 Created`.
- Przekierowanie na pulpit `/`, w nagłówku „Cześć, Marcin”.
- Token zapisany w `localStorage` pod kluczem `access_token`.
- W bazie: użytkownik, karta o numerze `290…` (13 cyfr) z saldem 0 pkt, zgody zgodne z formularzem.

## Wynik wykonania (13.12.2026, `develop` @ `a500364`)
**Passed**. Zgodny z oczekiwanym. Karta `2907072111102`, saldo 0 pkt, `marketing_push = false`.
