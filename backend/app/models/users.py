
from app import db
from sqlalchemy.dialects.postgresql import INET
from sqlalchemy import Index


class User(db.Model):
    __tablename__ = "users"

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    role_id = db.Column(
        db.Integer,
        db.ForeignKey("roles.role_id"),
        nullable=False
    )

    is_active = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.text("true")
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    role = db.relationship(
        "Role",
        back_populates="users"
    )

    sessions = db.relationship(
        "UserSession",
        back_populates="user"
    )

    audit_logs = db.relationship(
        "AuditLog",
        back_populates="user"
    )


class UserSession(db.Model):
    __tablename__ = "user_sessions"

    __table_args__ = (
        Index(
            "idx_user_sessions_expires_at",
            "expires_at"
        ),
        Index(
            "idx_user_sessions_user_id",
            "user_id"
        ),
    )

    session_id = db.Column(db.Uuid, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id", ondelete="CASCADE"),
        nullable=False
    )

    token_hash = db.Column(db.String(255), unique=True, nullable=False)

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.text("CURRENT_TIMESTAMP")
    )

    expires_at = db.Column(db.DateTime(timezone=True), nullable=False)
    revoked_at = db.Column(db.DateTime(timezone=True))

    ip_address = db.Column(INET)
    user_agent = db.Column(db.Text)

    user = db.relationship(
        "User",
        back_populates="sessions"
    )
