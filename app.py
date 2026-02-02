# app.py
from flask import Flask

def create_app():
    app = Flask(__name__)

    from review.routes import bp
    app.register_blueprint(bp, url_prefix="/review")

    return app

if __name__ == "__main__":
    create_app().run(debug=True)
