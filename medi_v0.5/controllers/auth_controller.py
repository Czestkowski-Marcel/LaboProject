from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.uzytkownik import zarejestruj_uzytkownika, uwierzytelnij_uzytkownika

auth_bp = Blueprint("auth", __name__)


def login_required(view_func):
    @wraps(view_func)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Zaloguj się, aby uzyskać dostęp do tego widoku.", "error")
            return redirect(url_for("auth.strona_konta"))
        return view_func(*args, **kwargs)
    return wrapped


@auth_bp.route("/", methods=["GET", "POST"])
def strona_konta():
    if "user_id" in session and request.method == "GET":
        return redirect(url_for("wizyty.lista_lekarzy"))

    if request.method == "POST":
        akcja = request.form.get("akcja", "")
        email = request.form.get("email", "")
        haslo = request.form.get("haslo", "")

        if akcja == "rejestracja":
            imie_nazwisko = request.form.get("imie_nazwisko", "")
            ok, komunikat, user = zarejestruj_uzytkownika(imie_nazwisko, email, haslo)
            if ok and user:
                session["user_id"] = user["id"]
                session["user_name"] = user["imie_nazwisko"]
                flash(komunikat, "success")
                return redirect(url_for("wizyty.lista_lekarzy"))
            flash(komunikat, "error")
            return redirect(url_for("auth.strona_konta"))

        if akcja == "logowanie":
            ok, komunikat, user = uwierzytelnij_uzytkownika(email, haslo)
            if ok and user:
                session["user_id"] = user["id"]
                session["user_name"] = user["imie_nazwisko"]
                flash(komunikat, "success")
                return redirect(url_for("wizyty.lista_lekarzy"))
            flash(komunikat, "error")
            return redirect(url_for("auth.strona_konta"))

        flash("Nieznana akcja formularza.", "error")
        return redirect(url_for("auth.strona_konta"))

    return render_template("auth/auth.html")


@auth_bp.route("/wyloguj", methods=["GET"])
def wyloguj():
    session.clear()
    flash("Wylogowano z systemu.", "success")
    return redirect(url_for("auth.strona_konta"))