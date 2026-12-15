from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from controllers.auth_controller import login_required
from models.lekarz import (
    pobierz_wszystkich_lekarzy,
    pobierz_lekarza_po_id,
    pobierz_wolne_terminy_lekarza,
)
from models.wizyta import (
    zarezerwuj_termin,
    pobierz_wizyty_uzytkownika,
    anuluj_wizyte,
)

wizyty_bp = Blueprint("wizyty", __name__)


@wizyty_bp.get("/lekarze")
@login_required
def lista_lekarzy():
    wybrany_lekarz_id = request.args.get("lekarz_id", type=int)
    lekarze = pobierz_wszystkich_lekarzy()
    wybrany_lekarz = pobierz_lekarza_po_id(wybrany_lekarz_id) if wybrany_lekarz_id else None
    wolne_terminy = pobierz_wolne_terminy_lekarza(wybrany_lekarz["id"]) if wybrany_lekarz else []

    return render_template(
        "wizyty/lekarze.html",
        lekarze=lekarze,
        wybrany_lekarz=wybrany_lekarz,
        wolne_terminy=wolne_terminy,
    )


@wizyty_bp.post("/rezerwuj")
@login_required
def rezerwuj():
    termin_id = request.form.get("termin_id", type=int)
    ok, komunikat, lekarz_id = zarezerwuj_termin(session["user_id"], termin_id)
    if ok:
        flash(komunikat, "success")
        return redirect(url_for("wizyty.moje_wizyty"))

    flash(komunikat, "error")
    if lekarz_id:
        return redirect(url_for("wizyty.lista_lekarzy", lekarz_id=lekarz_id))
    return redirect(url_for("wizyty.lista_lekarzy"))


@wizyty_bp.get("/moje-wizyty")
@login_required
def moje_wizyty():
    wizyty = pobierz_wizyty_uzytkownika(session["user_id"])
    return render_template("wizyty/moje_wizyty.html", wizyty=wizyty)


@wizyty_bp.post("/anuluj/<int:wizyta_id>")
@login_required
def anuluj(wizyta_id: int):
    ok, komunikat = anuluj_wizyte(wizyta_id, session["user_id"])
    flash(komunikat, "success" if ok else "error")
    return redirect(url_for("wizyty.moje_wizyty"))