# Przypadek testowy: TC-US03-003

**ID:** TC-US03-003
**Tytuł:** Dostęp do DinoKarty bez zalogowania
**Epik / User Story:** EPIC-02 / US-03: Wyświetlenie kodu karty (GitHub #3)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E / Bezpieczeństwo

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest wylogowany (brak `access_token` w `localStorage`).

## Dane testowe
- Adres: `http://localhost:3000/karta`

## Kroki testowe
1. Otwórz `/karta` bez zalogowania.

## Oczekiwany rezultat (Expected Result)
- Przekierowanie na `/login` lub komunikat o konieczności zalogowania; żaden kod karty nie jest wyświetlany.

## Wynik wykonania (13.12.2026, `develop` @ `a500364`)
**Failed**. Wyświetla się karta „Jan” z kodem kreskowym `2901234567890` i saldem 120 pkt. Zgłoszenie: [BUG-E2E-04](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-04_dinokarta_dostepna_bez_logowania.md).
