
from datetime import datetime, timezone

from app import db
from app.models import SystemLog, Agent


def get_all_logs(limit=100):
    logs = (
        SystemLog.query
        .order_by(SystemLog.ev_timestamp.desc())
        .limit(limit)
        .all()
    )

    return [
        {
            "system_log_id": log.system_log_id,
            "agent_id": log.agent_id,
            "event_id": log.event_id,
            "source": log.source,
            "event_timestamp": (
                log.ev_timestamp.isoformat()
                if log.ev_timestamp else None
            ),
            "account_name": log.account_name,
            "description": log.description,
            "computer_name": log.computer_name,
            "channel": log.channel,
            "provider_name": log.provider_name,
            "level": log.level,
            "ingested_at": (
                log.ingested_at.isoformat()
                if log.ingested_at else None
            )
        }
        for log in logs
    ]



def create_log(agent_id, data):
    timestamp = datetime.fromisoformat(
        data["event_timestamp"].replace("Z", "+00:00")
    )

    if timestamp.tzinfo is None:
        timestamp = timestamp.replace(tzinfo=timezone.utc)

    log = SystemLog(
        agent_id=agent_id,
        event_type_id=data.get("event_type_id"),
        event_id=data["event_id"],
        source=data.get("source"),
        ev_timestamp=timestamp,
        account_name=data.get("account_name"),
        description=data.get("description"),
        raw_data=data.get("raw_data"),
        computer_name=data.get("computer_name"),
        channel=data.get("channel"),
        provider_name=data.get("provider_name"),
        record_id=data.get("record_id"),
        level=data.get("level")
    )

    agent = db.session.get(Agent, agent_id)

    if agent is None:
        raise LookupError("Agent not found")

    agent.last_seen = datetime.now(timezone.utc)

    db.session.add(log)
    db.session.commit()

    return log

