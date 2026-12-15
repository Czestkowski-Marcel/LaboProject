# Wymagania wersji 1.1

Kolejność: **F06** przed **F07**, ponieważ F06 wykorzystuje istniejącą kolumnę `kwota_wizyty` w tabeli `Lekarz` i nie wymaga zmiany schematu bazy danych (`schema.sql`), natomiast F07 wymaga dodania nowej kolumny tekstowej `notatka` w tabeli `Wizyta` z zachowaniem dotychczasowych rekordów.

---

## F06 Filtrowanie lekarzy i terminów po maksymalnej kwocie wizyty

* **Potrzeba i źródło:** Podczas przechodzenia przez widok `W01` (`templates/wizyty/lekarze.html`) w MVP 1.0 zauważyliśmy (własna obserwacja z testów aplikacji), że pacjent widzi wszystkich lekarzy naraz i musi ręcznie sprawdzać ceny konsultacji. Zakładamy (przypuszczenie), że pacjent szukający wizyty w określonym budżecie chce od razu zawęzić listę do specjalistów mieszczących się w podanej maksymalnej kwocie.
* **Użytkownik:** Jako zalogowany pacjent chcę filtrować listę lekarzy i terminów według maksymalnej kwoty wizyty, aby szybko znaleźć konsultację mieszczącą się w moim budżecie.
* **W zakresie:** Pole wpisania maksymalnej kwoty (liczba dodatnia w PLN, np. `220`) oraz przycisk **Filtruj** (i link resetujący filtr) na widoku `W01` (`templates/wizyty/lekarze.html`), wyświetlające wyłącznie lekarzy, których `kwota_wizyty <= maksymalna_kwota`.
* **Poza zakresem:** Filtrowanie po przedziale dat, sortowanie wyników oraz zapisywanie ulubionych filtrów na koncie użytkownika.
* **Powiązanie z architekturą:**
  * **Widok (`V`):** `templates/wizyty/lekarze.html` (W01 — formularz GET z polem `max_kwota`).
  * **Kontroler (`C`):** `controllers/wizyty_controller.py` (trasa `GET /lekarze`).
  * **Model (`M`):** `models/lekarz.py` (nowa funkcja `pobierz_lekarzy_do_kwoty(max_kwota)` odczytująca dane z `Lekarz`).
  * **Baza danych:** tabela `Lekarz` (`kwota_wizyty`) — bez zmian w `schema.sql`.
* **Zależność od drugiej funkcji:** Brak — F06 działa niezależnie od F07.

| Kryterium | Stan początkowy | Działanie | Oczekiwany wynik |
| :--- | :--- | :--- | :--- |
| **F06-K1** (typowy) | W bazie są trzej lekarze z kwotami: `160.00 zł`, `220.00 zł` i `280.00 zł`. Zalogowany pacjent otwiera widok `W01` (`/lekarze`). | Pacjent wpisuje `220` w pole maksymalnej kwoty i klika przycisk **Filtruj**. | Na liście w `W01` wyświetlają się dokładnie dwaj lekarze (z kwotami `160.00 zł` i `220.00 zł`), a lekarz z kwotą `280.00 zł` jest ukryty. |
| **F06-K2** (błędny) | Zalogowany pacjent znajduje się na widoku `W01` (`/lekarze`), gdzie widoczni są wszyscy trzej lekarze. | Pacjent wpisuje wartość ujemną `-50` (lub tekst `abc`) w pole maksymalnej kwoty i klika **Filtruj**. | System wyświetla komunikat błędu *„Podaj poprawną, nieujemną kwotę maksymalną”* i nie filtruje niepoprawnie listy (pokazuje pełną listę lekarzy). |
| **F06-K3** (brzegowy) | W bazie najtańsza wizyta kosztuje `160.00 zł`. Zalogowany pacjent otwiera widok `W01` (`/lekarze`). | Pacjent wpisuje `100` w pole maksymalnej kwoty i klika **Filtruj**. | Lista lekarzy jest pusta i wyświetla się czytelny komunikat *„Brak lekarzy spełniających podane kryterium kwoty”*. |

---

## F07 Zapis notatki pacjenta do zarezerwowanej wizyty

* **Potrzeba i źródło:** Podczas sprawdzania widoku `W02` (`templates/wizyty/moje_wizyty.html`) w MVP 1.0 zauważyliśmy (własna obserwacja), że na liście wizyt widoczne są tylko data, lekarz, kwota i status — brakuje informacji, w jakiej sprawie pacjent umówił konsultację. Zakładamy (przypuszczenie), że pacjent umawiający kilka wizyt chce dopisać krótką notatkę (np. cel wizyty lub objawy), aby przygotować się do spotkania.
* **Użytkownik:** Jako zalogowany pacjent chcę zapisać krótką notatkę przy swojej zarezerwowanej wizycie, aby pamiętać cel konsultacji lub pytania do lekarza.
* **W zakresie:** Pole tekstowe i przycisk **Zapisz notatkę** przy aktywnej (`Zarezerwowana`) wizycie w widoku `W02` (`templates/wizyty/moje_wizyty.html`), obsługa notatki o długości od `1` do `120` znaków oraz jej wyświetlanie przy wizycie po odświeżeniu strony. Istniejące wizyty w bazie pozostają bez notatki (`NULL` / pusty tekst).
* **Poza zakresem:** Dodawanie załączników (np. wyników badań PDF), historia edycji notatek oraz edycja notatki dla wizyt już anulowanych (`Anulowana`).
* **Powiązanie z architekturą:**
  * **Widok (`V`):** `templates/wizyty/moje_wizyty.html` (W02 — pole tekstowe i formularz `POST` przy rekordzie wizyty).
  * **Kontroler (`C`):** `controllers/wizyty_controller.py` (nowa trasa `POST /moje-wizyty/<int:wizyta_id>/notatka`).
  * **Model (`M`):** `models/wizyta.py` (nowa funkcja `zapisz_notatke_wizyty(wizyta_id, uzytkownik_id, notatka)` sprawdzająca długość tekstu i własność wizyty).
  * **Baza danych:** `schema.sql` oraz `db.py` — dodanie kolumny `notatka TEXT` w tabeli `Wizyta`.
* **Zależność od drugiej funkcji:** Brak bezpośredniej zależności technicznej od F06, ale zalecamy realizację po F06 ze względu na konieczność migracji/rozszerzenia tabeli `Wizyta`.

| Kryterium | Stan początkowy | Działanie | Oczekiwany wynik |
| :--- | :--- | :--- | :--- |
| **F07-K1** (typowy) | Zalogowany pacjent ma w `W02` aktywną wizytę (`status = 'Zarezerwowana'`) bez zapisanej notatki. | Pacjent wpisuje w pole notatki tekst `Konsultacja wyników badań krwi` i klika **Zapisz notatkę**. | System wyświetla komunikat sukcesu, zapisuje tekst w bazie danych, a po odświeżeniu `W02` przy wizycie widoczna jest treść `Konsultacja wyników badań krwi`. |
| **F07-K2** (błędny) | Zalogowany pacjent ma w `W02` aktywną wizytę z dotychczasową notatką `Kontrola`. | Pacjent wpisuje ciąg o długości `121` znaków (np. 121 liter `A`) i klika **Zapisz notatkę**. | System odrzuca zapis, wyświetla komunikat *„Notatka może mieć maksymalnie 120 znaków”*, a po odświeżeniu przy wizycie nadal widnieje poprzednia notatka `Kontrola`. |
| **F07-K3** (brzegowy) | Zalogowany pacjent ma w `W02` aktywną wizytę bez notatki. | Pacjent wpisuje ciąg o długości dokładnie `120` znaków (120 liter `A`) i klika **Zapisz notatkę**. | System akceptuje i zapisuje pełną treść `120` znaków w bazie danych i wyświetla ją przy wizycie po odświeżeniu strony. |
```[cite: 30, 31, 32]

---

### 2. Odnośnik do dopisania w `README.md`

W sekcji `## Dokumentacja i zasady pracy` w głównym pliku `README.md` dopisz jeden wiersz:

```markdown
* [Wymagania wersji 1.1](docs/wymagania-v1.1.md)
```[cite: 32]

---

### 3. Szybka checklista przed oddaniem (punkt 4 i 5 instrukcji)
1. **Podział w zespole (2 commity):** Niech **Osoba 1** doda nagłówek, kolejność oraz kartę **F06**, a **Osoba 2** dopisze kartę **F07** oraz odnośnik w `README.md` — każdy we własnym commicie na GitHubie[cite: 32].
2. **Wzajemne sprawdzenie (punkt 4):** Przeczytajcie nawzajem swoje karty i upewnijcie się, że dla każdego kryterium (`K1`, `K2`, `K3`) jasno widać stan początkowy, konkretne dane wejściowe i jednoznaczny wynik oczekiwany (gotowy do zaimplementowania w Lab 07)[cite: 32].
3. **LaboChat.com:** Wklejcie link do pliku `docs/wymagania-v1.1.md` w repozytorium GitHub i zaktualizujcie stan zadań[cite: 32].

Chcesz, żebym wygenerował gotowy plik `docs/wymagania-v1.1.md` do pobrania?