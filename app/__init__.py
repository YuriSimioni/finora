from flask import Flask, redirect, url_for
def create_app() -> Flask:
    
    app: Flask = Flask(__name__)
    
    from app.routes import auth_bp
    app.register_blueprint(auth_bp)
    
    @app.route("/")
    def index():
        return redirect(url_for("auth.login"))
    
    return app