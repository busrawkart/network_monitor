from flask import Blueprint, g
from app.services.agent_service import (
    get_all_agents,
    get_agent_by_id
)
from app.services.agent_auth_service import register_agent_token
from app.utils.agent_auth import require_agent_auth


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

@agents_bp.route("/<int:agent_id>/token", methods=["POST"])
def create_agent_token(agent_id):
    token = register_agent_token(agent_id)

    if token is None:
        return {
            "status": "error",
            "message": "Agent not found, inactive, or already has a token"
        }, 409

    return {
        "status": "success",
        "message": "Agent token created successfully",
        "agent_id": agent_id,
        "token": token
    }, 201

@agents_bp.route("/verify", methods=["GET"])
@require_agent_auth
def verify_agent():
    return {
        "status": "success",
        "message": "Agent authentication successful",
        "agent_id": g.agent.agent_id,
        "agent_name": g.agent.agent_name
    }, 200