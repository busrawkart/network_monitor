
from flask import Blueprint, request, g, current_app

from app.services.connection_service import (
    get_all_connections,
    save_connections
)
from app.utils.agent_auth import require_agent_auth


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
        current_app.logger.exception(
            "Failed to retrieve network connections"
        )

        return {
            "status": "error",
            "message": "Unable to retrieve network connections"
        }, 500


@connections_bp.route("", methods=["POST"])
@require_agent_auth
def add_connections():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return {
            "status": "error",
            "message": "Request body must be a JSON object"
        }, 400

    connections = data.get("connections")

    if not isinstance(connections, list):
        return {
            "status": "error",
            "message": "Connections must be a list"
        }, 400

    if not connections:
        return {
            "status": "success",
            "created": 0,
            "updated": 0,
            "total": 0
        }, 200

    if len(connections) > 1000:
        return {
            "status": "error",
            "message": "Maximum 1000 connections per request"
        }, 400

    try:
        result = save_connections(
            g.agent.agent_id,
            connections
        )

        return {
            "status": "success",
            "message": "Network connections processed successfully",
            **result
        }, 200

    except (ValueError, KeyError, TypeError, OverflowError) as error:
        return {
            "status": "error",
            "message": str(error)
        }, 400

    except LookupError:
        return {
            "status": "error",
            "message": "Agent not found or inactive"
        }, 404
    
    except Exception:
        current_app.logger.exception(
            "Failed to save network connections"
        )
        return {
            "status": "error",
            "message": "Unable to save network connections"
        }, 500