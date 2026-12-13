# Przypadek testowy: TC-US04-001

**ID:** TC-US04-001  
**Tytuł:** Zwiększenie salda punktów w trybie demo oraz jego zachowanie po ponownym pobraniu danych  
**Epik / User Story:** EPIC-02 / US-04: Naliczanie punktów - tryb demo  
**Priorytet MoSCoW:** MUST HAVE  
**Persona:** Marcin – 20 l., student szukający oszczędności  
**Typ testu:** Funkcjonalny / Integracyjny  

## Warunki wstępne (Preconditions)
- Użytkownik jest zalogowany i ma otwarty widok DinoKarty z początkowym saldem punktów (np. `100` pkt).
- Funkcja działa w trybie demo (bez integracji z rzeczywistymi kasami POS/systemami Dino).

## Dane testowe
- **Saldo początkowe:** `100` pkt
- **Przyrost w akcji demo:** np. `+10` lub `+50` pkt (zgodnie z logiką `US-04`)

## Kroki testowe
1. Zapisz aktualną liczbę punktów widoczną na karcie.
2. Wywołaj akcję naliczenia punktów w trybie demo (np. przycisk symulacji naliczenia punktów).
3. Odśwież widok lub ponownie wejdź na ekran karty.

## Oczekiwany rezultat (Expected Result)
- Licznik punktów wzrasta zgodnie z przyjętą regułą trybu demo.
- Nowe saldo punktów jest zapisane po stronie backendu/stanu aplikacji i utrzymuje się po ponownym pobraniu danych karty.