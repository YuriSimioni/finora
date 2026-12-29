from flask import Flask, render_template

def create_app() -> Flask:
    
    app: Flask = Flask(__name__)
    
    @app.route("/")
    def index():
        return render_template("auth/login.html")
    
    return app