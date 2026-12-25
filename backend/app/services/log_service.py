from app.models import SystemLog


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