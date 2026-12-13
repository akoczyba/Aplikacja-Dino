# Przypadek testowy: TC-US09-007

**ID:** TC-US09-007
**Tytuł:** Dodanie produktu z kafelka promocji jednym kliknięciem
**Epik / User Story:** EPIC-05 / US-09: Dodawanie produktu do listy z promocji
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Marcin – 20 l., student szukający oszczędności
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Użytkownik jest zalogowany kontem testowym (token `access_token` w `localStorage`).
- Baza zasilona danymi `backend-Dino/seed.py` (8 promocji w 4 kategoriach, gazetka z 5 stronami).

## Dane testowe
- Konto testowe: `e2e.marcin.01@dino-test.pl` / `TestE2e-Dino2026`, imię `Marcin` (utworzone w TC-US01-003)

## Kroki testowe
1. Na Pulpicie znajdź przycisk „Dodaj do listy” na karcie wybranego produktu i kliknij go.

## Oczekiwany rezultat (Expected Result)
- Produkt zostaje dopisany do listy zakupów użytkownika, aplikacja wyświetla krótkie potwierdzenie.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Failed**. Na kafelkach promocji nie ma przycisku „Dodaj do listy” (na Pulpicie nie ma żadnego przycisku). Zgłoszenie: [BUG-E2E-11](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-11_brak_przycisku_dodaj_do_listy_na_kafelkach.md).
