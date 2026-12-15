PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS Uzytkownik (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    imie_nazwisko TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    haslo_hash TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS Lekarz (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    imie_nazwisko TEXT NOT NULL,
    specjalizacja TEXT NOT NULL,
    kwota_wizyty REAL NOT NULL CHECK (kwota_wizyty >= 0)
);

CREATE TABLE IF NOT EXISTS TerminWizyty (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lekarz_id INTEGER NOT NULL,
    data_godzina TEXT NOT NULL,
    czy_wolny INTEGER NOT NULL DEFAULT 1,
    FOREIGN KEY (lekarz_id) REFERENCES Lekarz(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS Wizyta (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    uzytkownik_id INTEGER NOT NULL,
    termin_id INTEGER NOT NULL,
    kwota_zapisana REAL NOT NULL,
    status TEXT NOT NULL DEFAULT 'Zarezerwowana',
    FOREIGN KEY (uzytkownik_id) REFERENCES Uzytkownik(id) ON DELETE CASCADE,
    FOREIGN KEY (termin_id) REFERENCES TerminWizyty(id) ON DELETE CASCADE
);