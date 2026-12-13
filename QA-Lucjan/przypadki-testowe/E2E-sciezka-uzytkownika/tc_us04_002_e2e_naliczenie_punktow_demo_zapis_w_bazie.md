# Przypadek testowy: TC-US04-002

**ID:** TC-US04-002
**Tytuł:** Naliczenie punktów w trybie demo zapisuje saldo na koncie
**Epik / User Story:** EPIC-02 / US-04: Naliczanie punktów - tryb demo (GitHub #4)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest zalogowany kontem testowym (token `access_token` w `localStorage`).
- Saldo karty w bazie: 0 pkt.

## Dane testowe
- Konto testowe: `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026`, imię `Marcin` (utworzone w TC-US01-003)
- Kwota naliczenia: +50 pkt (przycisk „Demo: +50 pkt”)

## Kroki testowe
1. Otwórz `/karta` i kliknij „Demo: +50 pkt”.
2. Sprawdź saldo w bazie / w `GET /users/me`.
3. Odśwież stronę.

## Oczekiwany rezultat (Expected Result)
- `POST /users/me/loyalty/demo-points` do API → `200`.
- Saldo w bazie i na ekranie: 50 pkt; po odświeżeniu nadal 50 pkt.

## Wynik wykonania (13.12.2026, `develop` @ `a500364`)
**Failed**. Żądanie trafia do `localhost:3000` → `404`; ekran pokazuje 170 pkt z dopiskiem „(lokalnie)”, w bazie saldo 0 pkt. Zgłoszenie: [BUG-E2E-02](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-02_punkty_demo_naliczane_tylko_lokalnie.md).
