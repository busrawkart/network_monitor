from flask import Blueprint, request
from app.services.security_service import get_all_security_events

security_events_bp = Blueprint(
    "security_events",
    __name__,
    url_prefix="/api/security-events"
)


@security_events_bp.route("", methods=["GET"])
def list_security_events():
    try:
        limit = request.args.get("limit", default=100, type=int)

        if limit < 1 or limit > 500:
            return {
                "status": "error",
                "message": "Limit must be between 1 and 500"
            }, 400

        events = get_all_security_events(limit)

        return {
            "status": "success",
            "count": len(events),
            "data": events
        }, 200

    except Exception:
        return {
            "status": "error",
            "message": "Unable to retrieve security events"
        }, 500