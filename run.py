from flask import Flask

from app import create_app

if __name__ == "__main__":
    app: Flask = create_app()
    
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )