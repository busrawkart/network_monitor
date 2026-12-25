from flask import Blueprint, request
from app.services.connection_service import get_all_connections

connections_bp = Blueprint(
    "connections",
    __name__,
    url_prefix="/api/connections"
)


@connections_bp.route("", methods=["GET"])
def list_connections():
    try:
        limit = request.args.get("limit", default=100, type=int)

        if limit < 1 or limit > 500:
            return {
                "status": "error",
                "message": "Limit must be between 1 and 500"
            }, 400

        connections = get_all_connections(limit)

        return {
            "status": "success",
            "count": len(connections),
            "data": connections
        }, 200

    except Exception:
        return {
            "status": "error",
            "message": "Unable to retrieve network connections"
        }, 500