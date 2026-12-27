from app import db
from app.models import SecurityEvent, SecurityStatus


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


def update_security_event_status(security_id, status_name):
    """
    Update the status of an existing security event.
    """

    allowed_statuses = {
        "New",
        "Acknowledged",
        "Resolved",
        "FalsePositive"
    }

    if status_name not in allowed_statuses:
        raise ValueError("Invalid security event status")

    event = db.session.get(SecurityEvent, security_id)

    if event is None:
        raise LookupError("Security event not found")

    status = SecurityStatus.query.filter_by(
        status_name=status_name
    ).first()

    if status is None:
        raise LookupError("Security status not found")

    try:
        event.sec_status_id = status.sec_status_id
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise

    return event
