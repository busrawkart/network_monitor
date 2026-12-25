import hashlib
import secrets

from app import db
from app.models import Agent


def generate_agent_token():
    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    return token, token_hash


def register_agent_token(agent_id):
    agent = db.session.get(Agent, agent_id)

    if agent is None or not agent.is_active:
        return None

    if agent.api_token_hash is not None:
        return None

    token, token_hash = generate_agent_token()

    agent.api_token_hash = token_hash
    db.session.commit()

    return token


def verify_agent_token(token):
    if not token:
        return None

    token_hash = hashlib.sha256(token.encode()).hexdigest()

    agent = Agent.query.filter_by(
        api_token_hash=token_hash,
        is_active=True
    ).first()

    return agent