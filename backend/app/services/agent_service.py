from app import db
from app.models import Agent


def get_all_agents():
    agents = Agent.query.order_by(Agent.agent_id).all()

    return [
        {
            "agent_id": agent.agent_id,
            "agent_name": agent.agent_name,
            "hostname": agent.hostname,
            "os_name": agent.os_name,
            "os_version": agent.os_version,
            "agent_version": agent.agent_version,
            "is_active": agent.is_active,
            "created_at": agent.created_at.isoformat() if agent.created_at else None,
            "last_seen": agent.last_seen.isoformat() if agent.last_seen else None
        }
        for agent in agents
    ]


def get_agent_by_id(agent_id):
    agent = db.session.get(Agent, agent_id)

    if agent is None:
        return None

    return {
        "agent_id": agent.agent_id,
        "agent_name": agent.agent_name,
        "hostname": agent.hostname,
        "os_name": agent.os_name,
        "os_version": agent.os_version,
        "agent_version": agent.agent_version,
        "is_active": agent.is_active,
        "created_at": agent.created_at.isoformat() if agent.created_at else None,
        "last_seen": agent.last_seen.isoformat() if agent.last_seen else None
    }