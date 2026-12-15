# Instrukcje dla agentów

## Projekt i granice zmian
* Projekt: **MediSlot** (system rezerwacji wizyt lekarskich, terminów, kwot i konta pacjenta).
* Stos technologiczny: Python 3, Flask, SQLite (`sqlite3`), HTML/CSS (szablony Jinja2).
* Przed rozpoczęciem pracy przeczytaj `README.md`, `docs/architektura-mvc.md` oraz `docs/przeplywy.md`.
* Zachowuj podział **MVC**:
  * logikę biznesową, walidację i zapytania SQL umieszczaj w modelach (`models/*.py`, `db.py`, `schema.sql`),
  * obsługę żądań HTTP, sesji i przekierowań trzymaj w kontrolerach (`controllers/*.py`),
  * prezentację danych, formularze i komunikaty trzymaj w szablonach (`templates/**/*.html`).
* Zmiany tras, schematu bazy danych i zależności uzgodnij z zespołem.
* Korzystaj wyłącznie z lokalnych danych testowych; nie umieszczaj w plikach haseł produkcyjnych ani kluczy dostępu.
* Nie wykonuj poleceń `git commit`, `git push` ani wdrożeń bez wyraźnego polecenia użytkownika.

## Komendy z katalogu głównego (Windows PowerShell)
* Start lokalny: `.\.venv\Scripts\python.exe -m flask --app app run`
* Inicjalizacja / reset bazy lokalnej: `.\.venv\Scripts\python.exe db.py`
* Testy reguły rezerwacji: `.\.venv\Scripts\python.exe tests/test_rezerwacja.py`
* Przegląd zmian: `git status -short` oraz `git diff HEAD`

## Sposób pracy
* Najpierw opisz proponowany plan i wskaż pliki do modyfikacji; poczekaj na akceptację przed edycją kodu.
* Jeśli aktualny kod różni się od dokumentacji lub planu, wskaż rozbieżność przed zmianą.
* Po wykonaniu zmiany wypisz zmodyfikowane pliki, uruchomione komendy oraz faktyczne wyniki sprawdzenia.
* Oznacz testy lub próby niewykonane i podaj przyczynę ich niewykonania.
