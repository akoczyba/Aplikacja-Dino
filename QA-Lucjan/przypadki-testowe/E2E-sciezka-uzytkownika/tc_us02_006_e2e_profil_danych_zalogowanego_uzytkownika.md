# Przypadek testowy: TC-US02-006

**ID:** TC-US02-006
**Tytuł:** Profil pokazuje dane zalogowanego użytkownika
**Epik / User Story:** EPIC-01 / US-02: Logowanie (GitHub #22)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest zalogowany kontem testowym (token `access_token` w `localStorage`).

## Dane testowe
- Konto testowe: `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026`, imię `Marcin` (utworzone w TC-US01-003)

## Kroki testowe
1. Otwórz `/profil`.

## Oczekiwany rezultat (Expected Result)
- Widoczne dane konta testowego: imię „Marcin”, e-mail `e2e.marcin.01@dino-test.pl`, karta `2907072111102`, saldo 0 pkt, push wyłączone.

## Wynik wykonania (13.12.2026, `develop` @ `a500364`)
**Failed**. Widoczne dane demo: „Jan”, `test@email.pl`, karta `2901234567890`, 120 pkt, push „Włączone”. Zgłoszenie: [BUG-E2E-03](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-03_profil_pokazuje_dane_demo_bledny_url_api.md).
