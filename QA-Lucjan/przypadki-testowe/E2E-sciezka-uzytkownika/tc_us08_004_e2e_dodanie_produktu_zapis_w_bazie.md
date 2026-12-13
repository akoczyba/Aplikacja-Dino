# Przypadek testowy: TC-US08-004

**ID:** TC-US08-004
**Tytuł:** Ręczne dodanie produktu pojawia się na liście i zapisuje w bazie
**Epik / User Story:** EPIC-05 / US-08: Dodawanie, usuwanie i odznaczanie produktów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest zalogowany kontem testowym (token `access_token` w `localStorage`).

## Dane testowe
- Konto testowe: `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026`, imię `Marcin` (utworzone w TC-US01-003)
- Produkt: `Masło E2E`, ilość: `2 szt.`

## Kroki testowe
1. Na ekranie „Lista Zakupów” wpisz nazwę i ilość, kliknij „Dodaj”.
2. Sprawdź `GET /shopping-list` konta.
3. Odśwież stronę.

## Oczekiwany rezultat (Expected Result)
- Produkt pojawia się na liście.
- Produkt jest zapisany w bazie i widoczny po odświeżeniu.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Failed**. Produkt pojawia się na ekranie, ale nie ma go w bazie (`items: []`), a po odświeżeniu znika. Zgłoszenie: [BUG-E2E-10](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-10_lista_zakupow_niepolaczona_z_api.md).
