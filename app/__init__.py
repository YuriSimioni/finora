from flask import Flask, redirect, url_for
from app.core.config import Config
from app.core.extensions import db

def create_app() -> Flask:
    
    app: Flask = Flask(__name__)
    
    app.config.from_object(Config)
    
    db.init_app(app)
    
    from app.routes import auth_bp
    app.register_blueprint(auth_bp)
    
    @app.route("/")
    def index():
        return redirect(url_for("auth.login"))
    
    from app.models import User
    
    with app.app_context():
  
        db.create_all()
    
    return app