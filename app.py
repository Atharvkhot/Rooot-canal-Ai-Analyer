"""
app.py - Root Canal AI Analyzer (Flask backend entry point)
============================================================
Run with:
    python app.py
or:
    flask run --host=0.0.0.0 --port=5000
"""
import os
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from config import Config
from models.database import db
from routes.auth import auth_bp
from routes.prediction import prediction_bp
from routes.history import history_bp
from routes.admin import admin_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    # Make sure upload/processed folders exist
    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(Config.PROCESSED_FOLDER, exist_ok=True)

    # --- Extensions ---
    db.init_app(app)
    JWTManager(app)
    # Allow the React dev server (default :3000) to talk to the API
    CORS(app, resources={r"/api/*": {"origins": "*"}, r"/static/*": {"origins": "*"}})

    # --- Blueprints (REST API) ---
    app.register_blueprint(auth_bp,       url_prefix="/api/auth")
    app.register_blueprint(prediction_bp, url_prefix="/api")
    app.register_blueprint(history_bp,    url_prefix="/api")
    app.register_blueprint(admin_bp,      url_prefix="/api/admin")

    # --- Static file serving for uploaded / processed images ---
    @app.route("/static/uploads/<path:filename>")
    def serve_upload(filename):
        return send_from_directory(Config.UPLOAD_FOLDER, filename)

    @app.route("/static/processed/<path:filename>")
    def serve_processed(filename):
        return send_from_directory(Config.PROCESSED_FOLDER, filename)

    # --- Health check ---
    @app.route("/")
    def index():
        return jsonify({
            "name": "Root Canal AI Analyzer API",
            "status": "ok",
            "version": "1.0.0",
            "endpoints": [
                "POST /api/auth/register",
                "POST /api/auth/login",
                "GET  /api/auth/me",
                "POST /api/upload-xray",
                "POST /api/predict",
                "GET  /api/history",
                "GET  /api/report/<id>",
                "GET  /api/report/<id>/pdf",
            ],
        })

    # --- Auto-create tables on first run ---
    with app.app_context():
        db.create_all()
        print(f"[DB] Database ready at {app.config['SQLALCHEMY_DATABASE_URI']}")

    return app


# Module-level app for `flask run` and gunicorn
app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
