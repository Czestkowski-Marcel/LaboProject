import os
import tempfile
import db
from models.wizyta import zarezerwuj_termin


def run_tests():
    with tempfile.TemporaryDirectory() as tmpdir:
        db.DB_PATH = os.path.join(tmpdir, "test_medislot.db")
        db.init_db(seed=True)

        # 1. Poprawna rezerwacja wolnego terminu (termin_id=1, uzytkownik_id=1)
        ok, msg, lekarz_id = zarezerwuj_termin(uzytkownik_id=1, termin_id=1)
        assert ok is True, f"Oczekiwano sukcesu, otrzymano: {msg}"
        assert lekarz_id == 1

        # 2. Ponowna próba rezerwacji tego samego terminu -> musi zostać odrzucona
        ok2, msg2, _ = zarezerwuj_termin(uzytkownik_id=1, termin_id=1)
        assert ok2 is False, "Oczekiwano odrzucenia zajętego terminu"
        assert "zajęty" in msg2.lower()

    print("Wszystkie testy reguły F04 przeszły pomyślnie.")


if __name__ == "__main__":
    run_tests()
