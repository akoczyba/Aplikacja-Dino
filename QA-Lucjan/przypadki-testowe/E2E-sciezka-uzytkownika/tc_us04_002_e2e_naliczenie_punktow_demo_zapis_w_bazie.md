# Przypadek testowy: TC-US04-002

**ID:** TC-US04-002
**Tytuł:** Naliczenie punktów w trybie demo: zapis w bazie, widoczność na Karcie i w Profilu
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
2. Sprawdź saldo w bazie danych.
3. Przejdź do zakładki „Profil”.

## Oczekiwany rezultat (Expected Result)
- `POST /users/me/loyalty/demo-points` do API → `200`, saldo w bazie: 50 pkt.
- Nowe saldo (50 pkt) natychmiast widoczne na ekranie Karty.
- To samo saldo widoczne w zakładce „Profil”.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Failed**. Żądanie trafia do `localhost:3000` → `404`. Karta pokazuje 170 pkt z dopiskiem „(lokalnie)”, w bazie saldo 0 pkt, Profil pokazuje 120 pkt (dane demo, BUG-E2E-03). Zgłoszenie: [BUG-E2E-02](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-02_punkty_demo_naliczane_tylko_lokalnie.md).
