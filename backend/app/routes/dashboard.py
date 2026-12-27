from flask import Blueprint

from app.services.dashboard_service import get_dashboard_summary


dashboard_bp = Blueprint(
    "dashboard",
    __name__,
    url_prefix="/api/dashboard"
)


@dashboard_bp.route("/summary", methods=["GET"])
def dashboard_summary():
    try:
        summary = get_dashboard_summary()

        return {
            "status": "success",
            "data": summary
        }, 200

    except Exception:
        return {
            "status": "error",
            "message": "Unable to retrieve dashboard summary"
        }, 500