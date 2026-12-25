from app.models import SecurityEvent


def get_all_security_events(limit=100):
    events = (
        SecurityEvent.query
        .order_by(SecurityEvent.detected_at.desc())
        .limit(limit)
        .all()
    )

    return [
        {
            "security_id": event.security_id,
            "agent_id": event.agent_id,
            "system_log_id": event.system_log_id,
            "connection_id": event.connection_id,
            "title": event.title,
            "description": event.description,
            "severity": (
                event.severity.severity_name
                if event.severity else None
            ),
            "rule": (
                event.rule.rule_name
                if event.rule else None
            ),
            "status": (
                event.status.status_name
                if event.status else None
            ),
            "detected_at": (
                event.detected_at.isoformat()
                if event.detected_at else None
            )
        }
        for event in events
    ]