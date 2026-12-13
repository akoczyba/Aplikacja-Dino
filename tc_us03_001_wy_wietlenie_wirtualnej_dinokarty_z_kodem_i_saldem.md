# Przypadek testowy: TC-US03-001

**ID:** TC-US03-001  
**Tytuł:** Poprawne wyświetlenie kodu kreskowego/QR karty lojalnościowej oraz liczby punktów  
**Epik / User Story:** EPIC-02 / US-03: Wyświetlenie kodu karty  
**Priorytet MoSCoW:** MUST HAVE  
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii  
**Typ testu:** Funkcjonalny / UI / Użyteczności  

## Warunki wstępne (Preconditions)
- Użytkownik jest zalogowany w aplikacji i ma przypisaną wirtualną DinoKartę w danych testowych.

## Dane testowe
- Karta przypisana do konta testowego (np. numer karty oraz aktualne saldo punktów `100`).

## Kroki testowe
1. Przejdź z ekranu głównego do sekcji wirtualnej DinoKarty.
2. Zweryfikuj widoczność kodu kreskowego/QR, identyfikatora/numeru karty oraz salda punktów.

## Oczekiwany rezultat (Expected Result)
- Kod kreskowy/QR renderuje się wyraźnie, bez ucięcia i z wysokim kontrastem.
- Aktualne saldo punktów odpowiada wartości zwróconej przez backend.
- Nawigacja do karty jest intuicyjna i wymaga minimalnej liczby kliknięć.