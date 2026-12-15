import os
from flask import Flask
from db import DB_PATH, init_db
from controllers.auth_controller import auth_bp
from controllers.wizyty_controller import wizyty_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = os.environ.get("MEDISLOT_SECRET_KEY", "medislot-mvp-1-0-dev-key")

    if not os.path.exists(DB_PATH):
        init_db(seed=True)

    app.register_blueprint(auth_bp)
    app.register_blueprint(wizyty_bp)
    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)