# Przypadek testowy: TC-US01-001

**ID:** TC-US01-001  
**Tytuł:** Rejestracja nowego konta użytkownika za pomocą poprawnego adresu e-mail i hasła  
**Epik / User Story:** EPIC-01 / US-01: Rejestracja  
**Priorytet MoSCoW:** MUST HAVE  
**Persona:** Marcin – 20 l., student szukający oszczędności  
**Typ testu:** Funkcjonalny / E2E  

## Warunki wstępne (Preconditions)
- Aplikacja mobilna Dino (lub podgląd webowy/emulator) jest uruchomiona i połączona ze środowiskiem testowym.
- Podany adres e-mail nie istnieje jeszcze w bazie danych środowiska testowego.
- Rejestracja nie wymaga kodu SMS (zgodnie z wyłączeniem weryfikacji SMS z zakresu projektu).

## Dane testowe
- **E-mail:** `marcin.test+01@dino-demo.pl`
- **Hasło:** `ZakupyDino2026!`

## Kroki testowe
1. Przejdź do ekranu rejestracji w aplikacji.
2. Wpisz poprawny adres e-mail oraz hasło spełniające wymagania formularza.
3. Potwierdź formularz rejestracji.

## Oczekiwany rezultat (Expected Result)
- System tworzy nowe konto użytkownika i zwraca sukces (`201 Created` lub `200 OK` z API).
- Użytkownik zostaje przekierowany do widoku zalogowanego / głównego ekranu aplikacji (lub komunikatu o pomyślnej rejestracji zgodnie z ustalonym przepływem).
- Dla nowego konta dostępny jest profil / wirtualna DinoKarta bez błędów krytycznych.