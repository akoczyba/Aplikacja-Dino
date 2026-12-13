# Przypadek testowy: TC-US05-005

**ID:** TC-US05-005
**Tytuł:** Przeglądanie stron aktualnej gazetki w aplikacji
**Epik / User Story:** EPIC-03 / US-05: Przeglądanie aktualnej gazetki promocyjnej (GitHub #5)
**Priorytet MoSCoW:** SHOULD HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Baza zasilona danymi `backend-Dino/seed.py` (8 promocji w 4 kategoriach, gazetka z 5 stronami).
- `GET /leaflet/current` zwraca gazetkę „Gazetka Promocyjna Dino — Świąteczne Oszczędzanie” (01–31.12.2026, 5 stron).

## Dane testowe
- Menu boczne aplikacji, adres `/gazetka`

## Kroki testowe
1. Poszukaj sekcji gazetki w menu bocznym i na Pulpicie.
2. Otwórz bezpośrednio `http://localhost:3000/gazetka`.

## Oczekiwany rezultat (Expected Result)
- Widoczne kolejne strony aktualnej gazetki, data obowiązywania (01.12–31.12.2026) i przyciski nawigacji między stronami.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Failed**. Brak sekcji gazetki w menu i na Pulpicie; `/gazetka` zwraca 404. Frontend nie wywołuje `GET /leaflet/current`. Zgłoszenie: [BUG-E2E-08](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-08_brak_ekranu_gazetki_promocyjnej.md).
