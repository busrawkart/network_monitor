from flask import Blueprint, request
from app.services.log_service import get_all_logs

logs_bp = Blueprint("logs", __name__, url_prefix="/api/logs")


@logs_bp.route("", methods=["GET"])
def list_logs():
    try:
        limit = request.args.get("limit", default=100, type=int)

        if limit < 1 or limit > 500:
            return {
                "status": "error",
                "message": "Limit must be between 1 and 500"
            }, 400

        logs = get_all_logs(limit)

        return {
            "status": "success",
            "count": len(logs),
            "data": logs
        }, 200

    except Exception:
        return {
            "status": "error",
            "message": "Unable to retrieve system logs"
        }, 500