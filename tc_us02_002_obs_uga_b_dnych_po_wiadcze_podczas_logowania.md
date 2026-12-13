# Przypadek testowy: TC-US02-002

**ID:** TC-US02-002  
**Tytuł:** Odmowa dostępu przy błędnym haśle lub nieistniejącym użytkowniku  
**Epik / User Story:** EPIC-01 / US-02: Logowanie  
**Priorytet MoSCoW:** MUST HAVE  
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii  
**Typ testu:** Funkcjonalny / Bezpieczeństwa  

## Warunki wstępne (Preconditions)
- Użytkownik znajduje się na ekranie logowania.

## Dane testowe
- **E-mail:** `marcin.test+01@dino-demo.pl`
- **Błędne hasło:** `ZleHaslo999`

## Kroki testowe
1. Wpisz adres e-mail oraz błędne hasło.
2. Kliknij przycisk zalogowania.

## Oczekiwany rezultat (Expected Result)
- Logowanie zostaje odrzucone (`401 Unauthorized` w odpowiedzi API).
- Użytkownik pozostaje na ekranie logowania i widzi czytelny komunikat o nieprawidłowym loginie lub haśle.