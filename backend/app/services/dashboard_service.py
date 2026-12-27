
from sqlalchemy import func

from app import db
from app.models import (
    Agent,
    SystemLog,
    SecurityEvent,
    SecurityStatus,
    Severity
)

from app.services.agent_service import get_agent_status


def get_dashboard_summary():
    agents = Agent.query.all()

    agent_counts = {
        "total": len(agents),
        "online": 0,
        "offline": 0,
        "disabled": 0,
        "never_connected": 0
    }

    for agent in agents:
        status = get_agent_status(agent)

        if status == "Online":
            agent_counts["online"] += 1
        elif status == "Offline":
            agent_counts["offline"] += 1
        elif status == "Disabled":
            agent_counts["disabled"] += 1
        elif status == "Never Connected":
            agent_counts["never_connected"] += 1

    total_logs = db.session.query(
        func.count(SystemLog.system_log_id)
    ).scalar()

    total_security_events = db.session.query(
        func.count(SecurityEvent.security_id)
    ).scalar()

    new_status = SecurityStatus.query.filter_by(
        status_name="New"
    ).first()

    critical_severity = Severity.query.filter_by(
        severity_name="Critical"
    ).first()

    new_events = 0
    critical_events = 0

    if new_status:
        new_events = SecurityEvent.query.filter_by(
            sec_status_id=new_status.sec_status_id
        ).count()

    if critical_severity:
        critical_events = SecurityEvent.query.filter_by(
            severity_id=critical_severity.severity_id
        ).count()

    return {
        "agents": agent_counts,
        "system_logs": {
            "total": total_logs
        },
        "security_events": {
            "total": total_security_events,
            "new": new_events,
            "critical": critical_events
        }
    }
