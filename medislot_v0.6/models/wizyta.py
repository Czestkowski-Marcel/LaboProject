from db import get_connection


def zarezerwuj_termin(uzytkownik_id: int, termin_id: int) -> tuple[bool, str, int | None]:
    if not uzytkownik_id or not termin_id:
        return False, "Nie wybrano poprawnego terminu wizyty.", None

    conn = get_connection()
    try:
        termin = conn.execute(
            """
            SELECT t.id, t.lekarz_id, t.czy_wolny, l.kwota_wizyty
            FROM TerminWizyty t
            JOIN Lekarz l ON t.lekarz_id = l.id
            WHERE t.id = ?
            """,
            (termin_id,),
        ).fetchone()

        if not termin:
            return False, "Wybrany termin nie istnieje.", None

        if termin["czy_wolny"] != 1:
            return False, "Wybrany termin został właśnie zajęty. Wybierz inny termin.", termin["lekarz_id"]

        conn.execute(
            """
            INSERT INTO Wizyta (uzytkownik_id, termin_id, kwota_zapisana, status)
            VALUES (?, ?, ?, 'Zarezerwowana')
            """,
            (uzytkownik_id, termin["id"], termin["kwota_wizyty"]),
        )
        conn.execute(
            "UPDATE TerminWizyty SET czy_wolny = 0 WHERE id = ? AND czy_wolny = 1",
            (termin["id"],),
        )
        conn.commit()
        return True, "Wizyta została zarezerwowana!", termin["lekarz_id"]
    finally:
        conn.close()


def pobierz_wizyty_uzytkownika(uzytkownik_id: int) -> list[dict]:
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT w.id, w.kwota_zapisana, w.status, t.data_godzina,
                   l.imie_nazwisko AS lekarz_nazwa, l.specjalizacja
            FROM Wizyta w
            JOIN TerminWizyty t ON w.termin_id = t.id
            JOIN Lekarz l ON t.lekarz_id = l.id
            WHERE w.uzytkownik_id = ?
            ORDER BY t.data_godzina DESC, w.id DESC
            """,
            (uzytkownik_id,),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def anuluj_wizyte(wizyta_id: int, uzytkownik_id: int) -> tuple[bool, str]:
    if not wizyta_id or not uzytkownik_id:
        return False, "Niepoprawne żądanie anulowania wizyty."

    conn = get_connection()
    try:
        wizyta = conn.execute(
            "SELECT id, termin_id, status FROM Wizyta WHERE id = ? AND uzytkownik_id = ?",
            (wizyta_id, uzytkownik_id),
        ).fetchone()

        if not wizyta:
            return False, "Nie znaleziono wizyty przypisanej do Twojego konta."

        if wizyta["status"] != "Zarezerwowana":
            return False, "Ta wizyta nie jest aktywna (została już anulowana)."

        conn.execute(
            "UPDATE Wizyta SET status = 'Anulowana' WHERE id = ? AND uzytkownik_id = ?",
            (wizyta_id, uzytkownik_id),
        )
        conn.execute(
            "UPDATE TerminWizyty SET czy_wolny = 1 WHERE id = ?",
            (wizyta["termin_id"],),
        )
        conn.commit()
        return True, "Wizyta została anulowana, a termin wrócił do puli wolnych miejsc."
    finally:
        conn.close()