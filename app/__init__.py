
import os
from flask import Flask

from app.database import init_db, close_db


def create_app(test_config=None):
    app = Flask(
    __name__,
    template_folder="../templates",
    instance_relative_config=True
)

    os.makedirs(app.instance_path, exist_ok=True)

    app.config.from_mapping(
        SECRET_KEY="dev-secret-key-change-later",
        DATABASE=os.path.join(app.instance_path, "students.db")
    )

    if test_config:
        app.config.update(test_config)

    from app.routes import main
    app.register_blueprint(main)

    app.teardown_appcontext(close_db)

    with app.app_context():
        init_db()

    return app
