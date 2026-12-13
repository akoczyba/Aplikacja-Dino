# Przypadek testowy: TC-US08-006

**ID:** TC-US08-006
**Tytuł:** Usunięcie produktu z listy i z bazy danych
**Epik / User Story:** EPIC-05 / US-08: Dodawanie, usuwanie i odznaczanie produktów
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest zalogowany kontem testowym (token `access_token` w `localStorage`).

## Dane testowe
- Pozycja: `Mleko 1l`

## Kroki testowe
1. Kliknij „Usuń” przy produkcie.
2. Odśwież stronę.

## Oczekiwany rezultat (Expected Result)
- Produkt znika z listy.
- Produkt zostaje usunięty z bazy danych i nie wraca po odświeżeniu.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Failed**. Produkt znika z ekranu, ale po odświeżeniu wraca; strona nie wysyła `DELETE /shopping-list/{id}`. Zgłoszenie: [BUG-E2E-10](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-10_lista_zakupow_niepolaczona_z_api.md).
