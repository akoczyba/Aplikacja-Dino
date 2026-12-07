# Przypadek testowy: TC-US01-002

**ID:** TC-US01-002  
**Tytuł:** Walidacja formularza rejestracji dla zajętego adresu e-mail i niepoprawnego hasła  
**Epik / User Story:** EPIC-01 / US-01: Rejestracja  
**Priorytet MoSCoW:** MUST HAVE  
**Persona:** Andrzej – 47 l., ordynator niechętny współczesnej technologii  
**Typ testu:** Funkcjonalny / Użyteczności  

## Warunki wstępne (Preconditions)
- Użytkownik znajduje się na ekranie rejestracji.
- W bazie testowej istnieje już konto o adresie `istniejacy@dino-demo.pl`.

## Dane testowe
- **Przypadek A:** E-mail `istniejacy@dino-demo.pl`, poprawne hasło (`ZakupyDino2026!`).
- **Przypadek B:** E-mail `andrzej.test@dino-demo.pl`, zbyt krótkie/niepoprawne hasło (`123`).

## Kroki testowe
1. Wpisz dane z Przypadku A i spróbuj zarejestrować konto.
2. Zmień e-mail na nowy, wpisz niepoprawne hasło (Przypadek B) i spróbuj wysłać formularz.

## Oczekiwany rezultat (Expected Result)
- Konto nie zostaje utworzone w żadnym z przypadków.
- Interfejs wyświetla jasny, zrozumiały komunikat błędu w języku polskim (bez surowych kodów systemowych czy żargonu technicznego).