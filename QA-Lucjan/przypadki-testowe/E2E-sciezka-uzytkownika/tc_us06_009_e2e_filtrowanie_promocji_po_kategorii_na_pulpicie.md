# Przypadek testowy: TC-US06-009

**ID:** TC-US06-009
**Tytuł:** Filtrowanie kafelków promocji po kategorii na Pulpicie
**Epik / User Story:** EPIC-04 / US-06: Katalog promocji z filtrowaniem kategorii (GitHub #6)
**Priorytet MoSCoW:** MUST HAVE
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii
**Typ testu:** E2E

## Warunki wstępne (Preconditions)
- Backend i frontend uruchomione lokalnie, `GET http://localhost:8000/health` zwraca `status: ok`.
- Baza zasilona danymi `backend-Dino/seed.py` (8 promocji w 4 kategoriach, gazetka z 5 stronami).
- `GET /promotions/categories` zwraca: Mięso i wędliny, Nabiał, Napoje i kawa, Owoce i warzywa.

## Dane testowe
- Kategoria do wyboru: „Nabiał”

## Kroki testowe
1. Otwórz Pulpit (`/`).
2. Wybierz kategorię „Nabiał”.

## Oczekiwany rezultat (Expected Result)
- Lista kafelków pokazuje wyłącznie promocje z kategorii „Nabiał”, każdy z ceną promocyjną i wysokością rabatu.

## Wynik wykonania (13.12.2026, `develop` @ `aa19759`)
**Failed**. Na Pulpicie brak wyboru kategorii. Widocznych jest 6 kafelków wpisanych na stałe w `app/page.tsx` (np. „Kawa ziarnista Arabica 1kg”), innych niż 8 promocji w bazie; brak ceny promocyjnej i rabatu na większości kafelków. Frontend nie wywołuje `GET /promotions`. Zgłoszenie: [BUG-E2E-09](../../zgloszenia-bledow/E2E-sciezka-uzytkownika/BUG-E2E-09_pulpit_promocje_na_stale_brak_filtra_kategorii.md).
