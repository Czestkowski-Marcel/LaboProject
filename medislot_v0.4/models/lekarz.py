from db import get_connection


def pobierz_wszystkich_lekarzy() -> list[dict]:
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT id, imie_nazwisko, specjalizacja, kwota_wizyty FROM Lekarz ORDER BY specjalizacja, imie_nazwisko"
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def pobierz_lekarza_po_id(lekarz_id: int) -> dict | None:
    if not lekarz_id:
        return None
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT id, imie_nazwisko, specjalizacja, kwota_wizyty FROM Lekarz WHERE id = ?",
            (lekarz_id,),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def pobierz_wolne_terminy_lekarza(lekarz_id: int) -> list[dict]:
    if not lekarz_id:
        return []
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT id, lekarz_id, data_godzina, czy_wolny
            FROM TerminWizyty
            WHERE lekarz_id = ? AND czy_wolny = 1
            ORDER BY data_godzina ASC
            """,
            (lekarz_id,),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()