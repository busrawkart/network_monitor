
from functools import wraps
from datetime import datetime, timezone

from flask import request, g

from app import db
from app.services.agent_auth_service import verify_agent_token


def require_agent_auth(func):
    @wraps(func)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")

        if not auth_header or not auth_header.startswith("Bearer "):
            return {
                "status": "error",
                "message": "Missing or invalid authorization header"
            }, 401

        token = auth_header.split(" ", 1)[1].strip()

        if not token:
            return {
                "status": "error",
                "message": "Missing agent token"
            }, 401

        agent = verify_agent_token(token)

        if agent is None:
            return {
                "status": "error",
                "message": "Invalid or inactive agent token"
            }, 401

        agent.last_seen = datetime.now(timezone.utc)
        db.session.commit()

        g.agent = agent

        return func(*args, **kwargs)

    return decorated
