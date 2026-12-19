from flask import Flask

from app.config import Config
from app.extensions import db


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)
    Config.validate()

    db.init_app(app)

    from app.api.health import health_bp
    from app.api.readings import readings_bp
    from app.admin.routes import admin_bp
    from app.public import public_bp
    from app.models import Node, Reading  # noqa: F401

    app.register_blueprint(
        health_bp,
        url_prefix="/api/v1"
    )
    app.register_blueprint(readings_bp, url_prefix="/api/v1")
    app.register_blueprint(admin_bp)
    app.register_blueprint(public_bp)

    with app.app_context():
        db.create_all()

    return app
