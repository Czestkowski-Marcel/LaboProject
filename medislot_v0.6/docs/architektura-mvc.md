# Architektura MVC — MediSlot

## Zależności między modułami
* Kontroler (`controllers/wizyty_controller.py`) odbiera żądanie HTTP, wywołuje funkcję modelu (`models/wizyta.py`) oraz renderuje widok (`templates/wizyty/*.html`) lub wykonuje przekierowanie.
* Model (`models/wizyta.py`, `models/lekarz.py`, `models/uzytkownik.py`) sprawdza reguły biznesowe i komunikuje się z bazą danych przez `db.py` (zgodnie ze schematem w `schema.sql`).
* Widok (`templates/`) wyświetla dane przekazane z kontrolera oraz komunikaty dla użytkownika.

```mermaid
flowchart LR
    K[Kontroler: controllers/wizyty_controller.py] --> M[Model: models/wizyta.py]
    M --> DB[Baza danych: db.py / schema.sql]
    K --> W[Widok: templates/wizyty/*.html]
```

## Moduły (stan: działające w MVP 1.0)
* **Kontroler rezerwacji i wizyt:** [wizyty_controller.py](../controllers/wizyty_controller.py) — obsługuje trasy `/lekarze` (`GET`), `/rezerwuj` (`POST`), `/moje-wizyty` (`GET`) oraz `/anuluj/<int:wizyta_id>` (`POST`).
* **Kontroler konta:** [auth_controller.py](../controllers/auth_controller.py) — obsługuje logowanie, rejestrację i wylogowanie na trasach `/` oraz `/wyloguj`.
* **Model wizyt:** [wizyta.py](../models/wizyta.py) — sprawdza dostępność terminu (`czy_wolny == 1`), zapisuje wizytę wraz z kwotą w tabeli `Wizyta`, oznacza termin jako zajęty oraz obsługuje anulowanie wizyty.
* **Model lekarzy i użytkowników:** [lekarz.py](../models/lekarz.py), [uzytkownik.py](../models/uzytkownik.py) — pobierają lekarzy, cennik i wolne terminy oraz obsługują konta pacjentów.
* **Baza i schemat:** [db.py](../db.py), [schema.sql](../schema.sql) — połączenie z SQLite, włączone `PRAGMA foreign_keys = ON` oraz struktura tabel.
* **Widoki:** `templates/auth/auth.html`, `templates/wizyty/lekarze.html`, `templates/wizyty/moje_wizyty.html`.

## Elementy planowane (poza MVP 1.0 / iteracja v2)
* Panel zarządzania terminami i cennikiem dla lekarza/administratora.
* Filtrowanie terminów po maksymalnej kwocie i zakresie dat.
