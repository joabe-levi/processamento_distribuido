from flask import Flask
from banking_importer.urls import imports_bp
from config import FLASK_DEBUG, FLASK_HOST, FLASK_PORT


def create_app():
    app = Flask(__name__)
    app.register_blueprint(imports_bp)
    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host=FLASK_HOST,
        port=FLASK_PORT,
        debug=FLASK_DEBUG
    )
