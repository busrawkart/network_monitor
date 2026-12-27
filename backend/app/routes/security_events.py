from flask import Blueprint, request
from app.services.security_service import get_all_security_events, update_security_event_status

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


@security_events_bp.route("/<int:security_id>", methods=["PATCH"])
def update_security_event(security_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return {
            "status": "error",
            "message": "Request body must be a JSON object"
        }, 400

    status_name = data.get("status")

    if not isinstance(status_name, str) or not status_name.strip():
        return {
            "status": "error",
            "message": "Status is required"
        }, 400

    try:
        event = update_security_event_status(
            security_id,
            status_name
        )

        return {
            "status": "success",
            "message": "Security event status updated successfully",
            "security_id": event.security_id,
            "status": event.status.status_name
        }, 200

    except ValueError as error:
        return {
            "status": "error",
            "message": str(error)
        }, 400

    except LookupError as error:
        return {
            "status": "error",
            "message": str(error)
        }, 404

    except Exception:
        return {
            "status": "error",
            "message": "Unable to update security event"
        }, 500
