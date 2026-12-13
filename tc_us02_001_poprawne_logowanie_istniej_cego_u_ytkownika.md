# Przypadek testowy: TC-US02-001

**ID:** TC-US02-001  
**Tytuł:** Logowanie użytkownika poprawnymi danymi i utrzymanie sesji  
**Epik / User Story:** EPIC-01 / US-02: Logowanie  
**Priorytet MoSCoW:** MUST HAVE  
**Persona:** Marcin – 20 l., student szukający oszczędności  
**Typ testu:** Funkcjonalny / E2E  

## Warunki wstępne (Preconditions)
- W systemie istnieje aktywne konto użytkownika testowego.
- Użytkownik znajduje się na ekranie logowania.

## Dane testowe
- **E-mail:** `marcin.test+01@dino-demo.pl`
- **Hasło:** `ZakupyDino2026!`

## Kroki testowe
1. Wprowadź poprawny adres e-mail i hasło.
2. Kliknij przycisk zalogowania.
3. Sprawdź przejście do głównego ekranu aplikacji.

## Oczekiwany rezultat (Expected Result)
- Uwierzytelnienie kończy się sukcesem (`200 OK` i pobranie tokenu sesji/dostępu z API).
- Użytkownik widzi ekran główny aplikacji z dostępem do funkcji programu lojalnościowego.