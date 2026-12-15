\# Architektura MVC — MediSlot MVP 1.0



\## Podział odpowiedzialności (MVC)

\* \*\*Model (`M`)\*\* odpowiada za dostęp do bazy danych SQLite (`db.py`, `schema.sql`), walidację reguł domenowych (np. unikalność e-maila, długość hasła, dostępność wolnego terminu, możliwość anulowania tylko własnej aktywnej wizyty) oraz zapis i odczyt rekordów.

\* \*\*Widok (`V`)\*\* odpowiada za prezentację danych w przeglądarce (`templates/base.html`, `templates/auth/auth.html`, `templates/wizyty/lekarze.html`, `templates/wizyty/moje\_wizyty.html`), formularze oraz wyświetlanie komunikatów sukcesu i błędów.

\* \*\*Kontroler (`C`)\*\* odbiera żądania HTTP (`GET`/`POST`), sprawdza sesję użytkownika, wywołuje odpowiednie funkcje modelu i zwraca renderowany widok albo przekierowanie (`redirect`).



\## Mapa plików i odpowiedzialności



| Plik / Katalog | Warstwa | Odpowiedzialność w projekcie MediSlot |

| :--- | :--- | :--- |

| `app.py` | Konfiguracja / start | Tworzy aplikację Flask, inicjalizuje bazę przy pierwszym starcie i rejestruje Blueprinty kontrolerów. |

| `db.py` \& `schema.sql` | Infrastruktura danych (`M`) | Tworzy połączenie do `medislot.db` z `PRAGMA foreign\_keys = ON`, definiuje tabele (`Uzytkownik`, `Lekarz`, `TerminWizyty`, `Wizyta`) i zasiewa dane startowe. |

| `models/uzytkownik.py` | Model (`M`) | Rejestracja i logowanie pacjenta, walidacja danych konta oraz hashowanie/weryfikacja haseł. |

| `models/lekarz.py` | Model (`M`) | Pobieranie listy lekarzy wraz ze specjalizacją i kwotą wizyty oraz odczyt wolnych terminów (`czy\_wolny = 1`). |

| `models/wizyta.py` | Model (`M`) | Rezerwacja wolnego terminu (zapis w `Wizyta` i zmiana `czy\_wolny = 0`), odczyt wizyt pacjenta oraz anulowanie wizyty (zmiana statusu na `Anulowana` i przywrócenie `czy\_wolny = 1`). |

| `controllers/auth\_controller.py` | Kontroler (`C`) | Trasy `/`, `/wyloguj` oraz dekorator `@login\_required`; łączy formularze logowania/rejestracji z `models/uzytkownik.py`. |

| `controllers/wizyty\_controller.py` | Kontroler (`C`) | Trasy `/lekarze`, `/rezerwuj`, `/moje-wizyty`, `/anuluj/<int:wizyta\_id>`; wywołuje modele lekarzy i wizyt oraz wybiera widok lub przekierowanie. |

| `templates/` | Widok (`V`) | Szablony HTML (W00–W02) z nawigacją, tabelami, formularzami i komunikatami `flash`. |



\## Przepływ funkcji MVP przez warstwy MVC



| Funkcja MVP | Widok (`V`) | Kontroler (`C`) | Model (`M`) | Warunek poprawności |

| :--- | :--- | :--- | :--- | :--- |

| \*\*F01\*\* Rejestracja i logowanie | `auth/auth.html` (W00) | `auth\_controller.py` (`strona\_konta`, `wyloguj`) | `uzytkownik.py` (`zarejestruj\_uzytkownika`, `uwierzytelnij\_uzytkownika`) | Poprawny e-mail i hasło; przy rejestracji unikalny e-mail; przy logowaniu zgodny skrót hasła. |

| \*\*F02\*\* Lista lekarzy i kwota | `wizyty/lekarze.html` (W01) | `wizyty\_controller.py` (`lista\_lekarzy`) | `lekarz.py` (`pobierz\_wszystkich\_lekarzy`) | Użytkownik zalogowany; odczyt rekordów z tabeli `Lekarz` wraz z `kwota\_wizyty >= 0`. |

| \*\*F03\*\* Wolne terminy lekarza | `wizyty/lekarze.html` (W01) | `wizyty\_controller.py` (`lista\_lekarzy`) | `lekarz.py` (`pobierz\_lekarza\_po\_id`, `pobierz\_wolne\_terminy\_lekarza`) | Wybrano istniejącego lekarza; zwracane są wyłącznie terminy z `czy\_wolny = 1`. |

| \*\*F04\*\* Rezerwacja wolnego terminu | `wizyty/lekarze.html` (W01) -> `wizyty/moje\_wizyty.html` (W02) | `wizyty\_controller.py` (`rezerwuj`) | `wizyta.py` (`zarezerwuj\_termin`) | Termin istnieje i ma `czy\_wolny = 1`; tworzony jest rekord w `Wizyta` z kwotą i ustawiane `czy\_wolny = 0`. |

| \*\*F05\*\* Moje wizyty i anulowanie | `wizyty/moje\_wizyty.html` (W02) | `wizyty\_controller.py` (`moje\_wizyty`, `anuluj`) | `wizyta.py` (`pobierz\_wizyty\_uzytkownika`, `anuluj\_wizyte`) | Wizyta należy do zalogowanego pacjenta i ma status `Zarezerwowana`; po anulowaniu status zmienia się na `Anulowana`, a `czy\_wolny` wraca na `1`. |

