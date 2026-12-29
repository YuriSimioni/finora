from flask import Flask, redirect, url_for

from app.core.config import Config
from app.core.extensions import db, login_manager
from app.services.users import UserServices


def create_app() -> Flask:

    app = Flask(__name__)

    app.config.from_object(Config)

    # Inicialização das extensões
    db.init_app(app)
    login_manager.init_app(app)

    # Configurações do Flask-Login
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Faça login para acessar essa página."
    login_manager.login_message_category = "warning"

    # Rotas
    from app.routes import auth_bp, dashboard_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)

    @app.route("/")
    def index():
        return redirect(url_for("auth.login"))

    # Importação dos models
    from app.models.users import User

    with app.app_context():

        db.create_all()

    return app