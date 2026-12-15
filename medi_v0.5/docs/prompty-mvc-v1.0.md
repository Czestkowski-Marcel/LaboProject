\# Prompty MVC, poprawki i wyniki — MediSlot MVP 1.0



\## Porównanie promptu ogólnego i precyzyjnego

\* \*\*Prompt ogólny (niezalecany):\*\* „Zrób aplikację do rezerwacji wizyt u lekarza w MVC.” — nie określa zakresu MVP, struktury bazy, reguł rezerwacji ani sposobu weryfikacji.

\* \*\*Prompt precyzyjny (stosowany w pracy):\*\* Wskazuje konkretny projekt (`MediSlot`), aktualny stan plików, podział na `models/`, `controllers/` i `templates/`, reguły walidacji (np. blokada zajęcia terminu, hashowanie hasła, zapis kwoty w `Wizyta`) oraz kryteria sprawdzenia (przypadek poprawny, błędny i trwałość po restarcie).



\---



\## Uzupełnione szablony promptów (P1–P4)



\### P1 — Plan MVP i mapa MVC

Pomóż nam zaplanować MVP 1.0 projektu \*\*MediSlot – system rezerwacji wizyt lekarskich\*\*. Cel użytkownika: zalogowany pacjent może przeglądać lekarzy i kwoty wizyt, wybierać wolne terminy, rezerwować wizyty oraz przeglądać i anulować własne rezerwacje. Stos: Python 3, Flask, SQLite (`sqlite3`), HTML/CSS. Zakres: funkcje MVP F01–F05. Widoki i dane: W00 (logowanie/rejestracja), W01 (lekarze i wolne terminy), W02 (moje wizyty); tabele `Uzytkownik`, `Lekarz`, `TerminWizyty`, `Wizyta`. Aktualny stan i pliki: działający prototyp z Lab 03 (`app.py`, `init\_db.py`, `templates/\*.html`). Przygotuj plan wykorzystania istniejącego kodu z podziałem na model, widok i prosty kontroler. Dla każdej funkcji wskaż pliki MVC oraz warunek poprawności. Wypisz braki i założenia. Zachowaj uzgodniony zakres MVP. Wynik: mapa plików i kolejność małych zmian.



\### P2 — Uporządkowanie kodu do szkieletu MVC

Wykonaj pierwszy etap zaakceptowanego planu (wyodrębnienie `db.py`, `schema.sql`, `models/`, `controllers/auth\_controller.py`, `controllers/wizyty\_controller.py` oraz `templates/`) dla projektu \*\*MediSlot\*\*. Technologie: Python 3, Flask, SQLite, HTML/CSS. Aktualne pliki: kod z Lab 03. Dostosuj istniejące połączenia między plikami i zachowaj działające funkcje oraz dane. Kontroler ma odbierać żądanie, wywoływać model i wybierać widok lub przekierowanie. Przygotuj jedną działającą ścieżkę od adresu strony do danych i widoku (`/` -> `/lekarze`). Zwróć drzewo katalogów, pełny kod zmienionych plików, zależności i polecenia uruchomienia dla Windows PowerShell. Kryterium: aplikacja startuje i pokazuje dane z modelu.



\### P3 — Funkcje MVP (przykład dla F04 Rezerwacja i F05 Anulowanie)

W aktualnym kodzie (`models/wizyta.py`, `controllers/wizyty\_controller.py`, `templates/wizyty/lekarze.html`, `templates/wizyty/moje\_wizyty.html`) wykonaj wyłącznie \*\*F04 (rezerwacja wolnego terminu)\*\* oraz \*\*F05 (anulowanie własnej wizyty)\*\*. Użytkownik: zalogowany pacjent. Dane wejściowe: `termin\_id` (POST `/rezerwuj`) oraz `wizyta\_id` (POST `/anuluj/<int:wizyta\_id>`). Reguły modelu: rezerwacja tylko gdy `czy\_wolny = 1`, zapis `kwota\_zapisana` z `Lekarz.kwota\_wizyty`, status `Zarezerwowana` i ustawienie `czy\_wolny = 0`; anulowanie tylko dla wizyty zalogowanego użytkownika o statusie `Zarezerwowana`, zmiana statusu na `Anulowana` i przywrócenie `czy\_wolny = 1`. Kontroler ma wywołać model i przekazać komunikat do widoku. Przykład poprawny: kliknięcie \*Zarezerwuj\* przy wolnym terminie -> rekord w `Wizyta` i widoczność w W02. Przykład błędny: próba rezerwacji zajętego terminu -> brak duplikatu i komunikat o zajętym terminie. Zapisuj dane w obecnej bazie; używaj zapytań parametryzowanych. Zachowaj wcześniejsze funkcje. Zwróć zmienione pliki i kroki sprawdzenia przypadku poprawnego, błędnego oraz zapisu po restarcie.



\### P4 — Diagnoza i poprawka przed odbiorem

Sprawdź zgłoszoną niezgodność z MVP 1.0. Aktualne pliki: `app.py`, `db.py`, `models/wizyta.py`, `controllers/wizyty\_controller.py`. Sposób uruchomienia i wersje narzędzi: PowerShell, Python 3, Flask, SQLite (`.\\.venv\\Scripts\\python.exe -m flask --app app run`). Kroki odtworzenia: 1. Zaloguj się jako `jan@medislot.pl`. 2. Zarezerwuj termin wizyty. 3. Zatrzymaj serwer (`Ctrl+C`) i uruchom go ponownie. Oczekiwane działanie: zarezerwowana wizyta pozostaje widoczna w W02 po restarcie serwera. Faktyczny wynik i komunikat: w pierwotnym szkicu po ponownym uruchomieniu skryptu inicjalizującego mogły zostać nadpisane dane lub brakowało jawnego zapisu `kwota\_zapisana` w tabeli `Wizyta`. Ustal przyczynę i zaproponuj najmniejszą poprawkę zachowującą podział MVC. Zwróć zmienione pliki, krótkie wyjaśnienie i scenariusze ponownego sprawdzenia tej funkcji oraz wcześniejszych funkcji.



\---



\## Poprawka promptu i zmiana w wyniku

\* \*\*Pierwotny prompt:\*\* „Popraw logikę rezerwacji i anulowania wizyt w modelu.”

\* \*\*Poprawiony prompt:\*\* „W `models/wizyta.py` rozdziel funkcje `zarezerwuj\_termin` i `anuluj\_wizyte` tak, aby zwracały krotkę `(sukces, komunikat, ...)` z użyciem zapytań parametryzowanych SQLite, pilnowały `czy\_wolny = 1` przy rezerwacji oraz przywracały `czy\_wolny = 1` i status `Anulowana` przy anulowaniu własnej wizyty.”

\* \*\*Rezultat:\*\* Kod modelu stał się niezależny od obiektów `request`/`session` z warstwy HTTP, łatwiejszy do sprawdzenia i spójny z kontrolerem `wizyty\_controller.py`.

