from flask import Blueprint
from app.services.agent_service import (
    get_all_agents,
    get_agent_by_id
)

agents_bp = Blueprint("agents", __name__, url_prefix="/api/agents")


@agents_bp.route("", methods=["GET"])
def list_agents():
    agents = get_all_agents()

    return {
        "status": "success",
        "count": len(agents),
        "data": agents
    }, 200


@agents_bp.route("/<int:agent_id>", methods=["GET"])
def agent_detail(agent_id):
    agent = get_agent_by_id(agent_id)

    if agent is None:
        return {
            "status": "error",
            "message": "Agent not found"
        }, 404

    return {
        "status": "success",
        "data": agent
    }, 200