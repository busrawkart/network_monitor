from flask import Blueprint, request, g, current_app
from app import db
from app.services.log_service import get_all_logs, create_log
from app.services.security_analyzer import analyze_log
from app.utils.agent_auth import require_agent_auth
from sqlalchemy.exc import IntegrityError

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
        current_app.logger.exception(
            "Failed to retrieve system logs"
        )

        return {
            "status": "error",
            "message": "Unable to retrieve system logs"
        }, 500

@logs_bp.route("", methods=["POST"])
@require_agent_auth
def add_log():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return {
            "status": "error",
            "message": "Request body must be a JSON object"
        }, 400

    required_fields = ["event_id", "event_timestamp"]

    for field in required_fields:
        if field not in data or data[field] is None:
            return {
                "status": "error",
                "message": f"Missing required field: {field}"
            }, 400

    try:
        event_id = int(data["event_id"])

        if event_id < 0:
            raise ValueError

        if not isinstance(data["event_timestamp"], str):
            raise ValueError

        if "level" in data and data["level"] is not None:
            level = int(data["level"])

            if level < 0:
                raise ValueError

        log = create_log(g.agent.agent_id, data)

        try:
            analyze_log(log)

        except Exception:
            db.session.rollback()

            current_app.logger.exception(
                "Security analysis failed for log ID %s",
                log.system_log_id
            )

        return {
            "status": "success",
            "message": "System log created successfully",
            "system_log_id": log.system_log_id,
            "agent_id": log.agent_id
        }, 201

    except (ValueError, TypeError, OverflowError):
        return {
            "status": "error",
            "message": "Invalid event_id, event_timestamp, or level"
        }, 400

    except IntegrityError:
        db.session.rollback()
        return {
            "status": "duplicate",
            "message": "This event has already been recorded"
        }, 409

    except Exception:
        db.session.rollback()
        current_app.logger.exception("Failed to save system log")
        return {
            "status": "error",
            "message": "Unable to save system log"
        }, 500