
import json
import os

from dotenv import load_dotenv
from flask import Flask

from app.database import initialize_database

load_dotenv()


def from_json(value):
    try:
        return json.loads(value)
    except (TypeError, ValueError):
        return {}


def create_app():

    app = Flask(__name__)

    secret_key = os.environ.get("SECRET_KEY")

    if not secret_key:
        raise RuntimeError(
            "SECRET_KEY environment variable is not configured."
        )

    app.config["SECRET_KEY"] = secret_key
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    app.jinja_env.filters["from_json"] = from_json

    initialize_database()

    from app.routes import main
    app.register_blueprint(main)

    return app
