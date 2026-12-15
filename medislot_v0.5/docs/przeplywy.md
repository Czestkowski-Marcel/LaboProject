# Przepływy funkcji — MediSlot

## F04 — Rezerwacja wolnego terminu wizyty
* **Punkt startu użytkownika:** Zalogowany pacjent na widoku `W01` (`templates/wizyty/lekarze.html`) wybiera lekarza, widzi wolne terminy oraz kwotę wizyty i klika przycisk **Zarezerwuj**.
* **Potrzebne dane:** `user_id` (z sesji), `termin_id` (z formularza `POST /rezerwuj`), rekordy z `TerminWizyty`, `Lekarz` oraz `Wizyta`.
* **Przepływ:**
  1. Kontroler `wizyty_controller.py` odbiera `POST /rezerwuj` i wywołuje `zarezerwuj_termin(uzytkownik_id, termin_id)` w `models/wizyta.py`.
  2. Model sprawdza, czy termin istnieje i czy `czy_wolny == 1`.
  3. **Przypadek poprawny (wolny termin):** model zapisuje rekord w `Wizyta` (z kwotą z `Lekarz.kwota_wizyty` i statusem `Zarezerwowana`) oraz ustawia `czy_wolny = 0` w `TerminWizyty`. Kontroler przekierowuje na `/moje-wizyty` (`W02`) z komunikatem sukcesu.
  4. **Przypadek błędny (termin zajęty lub niepoprawny):** model nie zapisuje wizyty i zwraca komunikat błędu; kontroler odsyła użytkownika z powrotem na `W01` z komunikatem o zajętym terminie.

## Próby sprawdzenia (ten sam stan początkowy bazy dla obu prób)

| Próba / Dane wejściowe | Wynik oczekiwany | Wynik faktyczny | Status |
| :--- | :--- | :--- | :--- |
| **Wolny termin (`czy_wolny = 1`)** | Wizyta zapisana w `Wizyta`, termin oznaczony jako zajęty (`czy_wolny = 0`), widoczna na liście w `W02` także po odświeżeniu. | Wizyta pojawia się w `W02` z kwotą i statusem `Zarezerwowana`, a termin znika z wolnych w `W01`. | **działa** |
| **Zajęty termin (`czy_wolny = 0`)** | Brak nowego rekordu w `Wizyta`, wyświetlenie komunikatu o zajętym terminie. | System blokuje rezerwację i wyświetla komunikat błędu bez dodania duplikatu. | **działa** |

## Polecenie użyte z agentem i decyzja zespołu
* **Użyte polecenie:** „Przeczytaj `AGENTS.md`, `docs/architektura-mvc.md` i `models/wizyta.py`. Sprawdź regułę rezerwacji dla F04, zaproponuj prosty test reguły w modelu i wskaż pliki do zmiany.”
* **Decyzja zespołu:** Przyjęliśmy propozycję wydzielenia prostego testu sprawdzającego funkcję `zarezerwuj_termin` na tymczasowej/lokalnej bazie bez konieczności ręcznego klikania formularzy w przeglądarce, przy zachowaniu dotychczasowej struktury `models/wizyta.py` i `controllers/wizyty_controller.py`.
