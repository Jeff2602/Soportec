import os

from flask import Flask

from . import db, rutas


def create_app(config=None):
    app = Flask(__name__, instance_relative_config=True)
    os.makedirs(app.instance_path, exist_ok=True)
    app.config.update(SECRET_KEY="dev", USUARIO_ACTUAL="recepcion",
                      DATABASE=os.path.join(app.instance_path, "soportec.db"))
    app.config.update(config or {})
    app.teardown_appcontext(db.cerrar)
    app.register_blueprint(rutas.bp)
    with app.app_context():
        db.iniciar()
    return app
