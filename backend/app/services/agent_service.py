
from datetime import datetime, timedelta, timezone

from app import db
from app.models import Agent


def get_agent_status(agent):
    if not agent.is_active:
        return "Disabled"

    if agent.last_seen is None:
        return "Never Connected"

    now = datetime.now(timezone.utc)

    if agent.last_seen.tzinfo is None:
        last_seen = agent.last_seen.replace(tzinfo=timezone.utc)
    else:
        last_seen = agent.last_seen

    if now - last_seen <= timedelta(seconds=90):
        return "Online"

    return "Offline"


def serialize_agent(agent):
    return {
        "agent_id": agent.agent_id,
        "agent_name": agent.agent_name,
        "hostname": agent.hostname,
        "os_name": agent.os_name,
        "os_version": agent.os_version,
        "agent_version": agent.agent_version,
        "is_active": agent.is_active,
        "status": get_agent_status(agent),
        "created_at": (
            agent.created_at.isoformat()
            if agent.created_at else None
        ),
        "last_seen": (
            agent.last_seen.isoformat()
            if agent.last_seen else None
        )
    }


def get_all_agents():
    agents = Agent.query.order_by(Agent.agent_id).all()
    return [serialize_agent(agent) for agent in agents]


def get_agent_by_id(agent_id):
    agent = db.session.get(Agent, agent_id)

    if agent is None:
        return None

    return serialize_agent(agent)
