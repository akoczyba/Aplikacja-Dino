# Przypadek testowy: TC-NAV-001

**ID:** TC-NAV-001
**Tytuł:** Każda pozycja menu bocznego prowadzi do istniejącego ekranu
**Epik / User Story:** Nawigacja aplikacji
**Priorytet MoSCoW:** SHOULD HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E / UX

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.

## Dane testowe
- Pozycje menu: Pulpit, Lista Zakupów, Karta, Kupony, Profil

## Kroki testowe
1. Kliknij kolejno każdą pozycję menu bocznego.

## Oczekiwany rezultat (Expected Result)
- Każda pozycja otwiera ekran aplikacji (status 200).

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Failed**. „Kupony” (`/kupony`) zwraca stronę 404 „This page could not be found.”. Zgłoszenie: [BUG-E2E-06](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-06_pozycja_menu_kupony_prowadzi_do_404.md).
