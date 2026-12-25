from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from config import Config

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    from app import models
    from app.routes import register_routes
    
    register_routes(app)

    @app.route("/", methods=["GET"])
    def home():
        return {
            "message": "Network Monitor API is running",
            "status": "success"
        }

    @app.route("/db-test", methods=["GET"])
    def db_test():
        try:
            db.session.execute(text("SELECT 1"))

            return {
                "message": "Database connection successful",
                "status": "success"
            }

        except Exception as e:
            return {
                "message": "Database connection failed",
                "error": str(e)
            }, 500

    return app