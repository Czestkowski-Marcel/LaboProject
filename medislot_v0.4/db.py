import os
import sqlite3
from werkzeug.security import generate_password_hash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "medislot.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "schema.sql")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db(seed: bool = True) -> None:
    conn = get_connection()
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())

    if seed:
        existing_user = conn.execute(
            "SELECT id FROM Uzytkownik WHERE email = ?", ("jan@medislot.pl",)
        ).fetchone()
        if not existing_user:
            conn.execute(
                "INSERT INTO Uzytkownik (imie_nazwisko, email, haslo_hash) VALUES (?, ?, ?)",
                ("Jan Kowalski (Demo)", "jan@medislot.pl", generate_password_hash("haslo123")),
            )

        count_lekarze = conn.execute("SELECT COUNT(*) AS cnt FROM Lekarz").fetchone()["cnt"]
        if count_lekarze == 0:
            lekarze = [
                ("dr n. med. Anna Nowak", "Dermatolog", 220.00),
                ("lek. Piotr Zieliński", "Kardiolog", 280.00),
                ("lek. Katarzyna Wiśniewska", "Internista", 160.00),
            ]
            conn.executemany(
                "INSERT INTO Lekarz (imie_nazwisko, specjalizacja, kwota_wizyty) VALUES (?, ?, ?)",
                lekarze,
            )

            terminy = [
                (1, "2026-12-18 10:00", 1),
                (1, "2026-12-18 14:30", 1),
                (1, "2026-12-19 09:15", 1),
                (2, "2026-12-18 16:00", 1),
                (2, "2026-12-20 11:30", 1),
                (3, "2026-12-17 08:30", 1),
                (3, "2026-12-17 12:00", 1),
            ]
            conn.executemany(
                "INSERT INTO TerminWizyty (lekarz_id, data_godzina, czy_wolny) VALUES (?, ?, ?)",
                terminy,
            )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db(seed=True)
    print(f"Zainicjalizowano bazę danych: {DB_PATH}")