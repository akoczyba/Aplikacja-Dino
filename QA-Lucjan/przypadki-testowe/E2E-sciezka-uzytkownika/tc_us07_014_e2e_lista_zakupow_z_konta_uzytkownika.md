# Przypadek testowy: TC-US07-014

**ID:** TC-US07-014
**Tytuł:** Wyświetlenie listy zakupów zapisanej na koncie (lub komunikatu o pustej liście)
**Epik / User Story:** EPIC-05 / US-07: Tworzenie i wyświetlanie listy zakupów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest zalogowany kontem testowym (token `access_token` w `localStorage`).
- Lista zakupów konta w API jest pusta (`GET /shopping-list` → `items: []`).

## Dane testowe
- Konto testowe: `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026`, imię `Marcin` (utworzone w TC-US01-003)

## Kroki testowe
1. Kliknij „Lista Zakupów” w menu bocznym.

## Oczekiwany rezultat (Expected Result)
- Widoczny czytelny komunikat zachęcający do dodania pierwszej pozycji (lista konta jest pusta).

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Failed**. Widoczne 3 pozycje z atrapy („Mleko 1l”, „Chleb tostowy”, „Jabłka”), których nie ma na koncie. Strona nie wywołuje `GET /shopping-list`. Zgłoszenie: [BUG-E2E-10](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-10_lista_zakupow_niepolaczona_z_api.md).
