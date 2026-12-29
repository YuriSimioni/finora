from flask import Flask

def create_app() -> Flask:
    
    app: Flask = Flask(__name__)
    
    @app.route("/")
    def index():
        return "Hello World Finora!"
    
    return app