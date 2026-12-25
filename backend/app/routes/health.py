from flask import Blueprint
from sqlalchemy import text
from app import db

health_bp = Blueprint("health", __name__, url_prefix="/api")


@health_bp.route("/health", methods=["GET"])
def health_check():
    try:
        db.session.execute(text("SELECT 1"))

        return {
            "status": "success",
            "api": "online",
            "database": "connected"
        }, 200

    except Exception:
        db.session.rollback()

        return {
            "status": "error",
            "api": "online",
            "database": "disconnected"
        }, 503