from flask import Flask
from flask_migrate import Migrate

from blueprintapp.core import db
from blueprintapp.core.routes import core
from blueprintapp.miembros.routes import bp_miembro
from blueprintapp.tareas.routes import bp_tarea

migrate = Migrate()

def create_app():

    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'clave123'

    db.init_app(app)

    migrate.init_app(app, db)

    from blueprintapp.miembros.models import Miembro
    from blueprintapp.tareas.models import Tarea

    with app.app_context():
        db.create_all()

    app.register_blueprint(
        bp_miembro,
        url_prefix='/miembros'
    )

    app.register_blueprint(
        bp_tarea,
        url_prefix='/tareas'
    )

    app.register_blueprint(core)

    return app