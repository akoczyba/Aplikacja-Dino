# Przypadek testowy: TC-US03-002

**ID:** TC-US03-002
**Tytuł:** DinoKarta pokazuje kartę zalogowanego użytkownika
**Epik / User Story:** EPIC-02 / US-03: Wyświetlenie kodu karty (GitHub #3)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest zalogowany kontem testowym (token `access_token` w `localStorage`).
- W bazie karta użytkownika: `2907072111102`, saldo 0 pkt.

## Dane testowe
- Konto testowe: `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026`, imię `Marcin` (utworzone w TC-US01-003)

## Kroki testowe
1. Otwórz `/karta`.
2. Porównaj posiadacza, saldo i numer pod kodem kreskowym z danymi w bazie.

## Oczekiwany rezultat (Expected Result)
- Posiadacz „Marcin”, saldo 0 pkt, kod kreskowy EAN13 z numerem `2907072111102`.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Failed**. Posiadacz „Jan”, saldo 120 pkt, numer `2901234567890` (dane demo). Zgłoszenie: [BUG-E2E-01](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-01_dinokarta_pokazuje_dane_demo_zamiast_karty_uzytkownika.md).
