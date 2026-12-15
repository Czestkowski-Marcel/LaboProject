import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from db import get_connection


def zarejestruj_uzytkownika(imie_nazwisko: str, email: str, haslo: str) -> tuple[bool, str, dict | None]:
    imie_czyste = (imie_nazwisko or "").strip()
    email_czysty = (email or "").strip().lower()

    if not imie_czyste:
        return False, "Podaj imię i nazwisko.", None
    if not email_czysty or "@" not in email_czysty or "." not in email_czysty.split("@")[-1]:
        return False, "Podaj poprawny adres e-mail.", None
    if not haslo or len(haslo) < 6:
        return False, "Hasło musi mieć co najmniej 6 znaków.", None

    conn = get_connection()
    try:
        cur = conn.execute(
            "INSERT INTO Uzytkownik (imie_nazwisko, email, haslo_hash) VALUES (?, ?, ?)",
            (imie_czyste, email_czysty, generate_password_hash(haslo)),
        )
        conn.commit()
        user_id = cur.lastrowid
        return True, "Konto zostało utworzone. Witamy w MediSlot!", {
            "id": user_id,
            "imie_nazwisko": imie_czyste,
            "email": email_czysty,
        }
    except sqlite3.IntegrityError:
        return False, "Konto z podanym adresem e-mail już istnieje.", None
    finally:
        conn.close()


def uwierzytelnij_uzytkownika(email: str, haslo: str) -> tuple[bool, str, dict | None]:
    email_czysty = (email or "").strip().lower()
    if not email_czysty or not haslo:
        return False, "Podaj adres e-mail oraz hasło.", None

    conn = get_connection()
    try:
        user = conn.execute(
            "SELECT id, imie_nazwisko, email, haslo_hash FROM Uzytkownik WHERE email = ?",
            (email_czysty,),
        ).fetchone()
        if user and check_password_hash(user["haslo_hash"], haslo):
            return True, "Zalogowano pomyślnie.", {
                "id": user["id"],
                "imie_nazwisko": user["imie_nazwisko"],
                "email": user["email"],
            }
        return False, "Nieprawidłowy e-mail lub hasło.", None
    finally:
        conn.close()