from app.routes.health import health_bp
from app.routes.agents import agents_bp
from app.routes.logs import logs_bp
from app.routes.connections import connections_bp
from app.routes.security_events import security_events_bp
from app.routes.dashboard import dashboard_bp

def register_routes(app):
    app.register_blueprint(health_bp)
    app.register_blueprint(agents_bp)
    app.register_blueprint(logs_bp)
    app.register_blueprint(connections_bp)
    app.register_blueprint(security_events_bp)
    app.register_blueprint(dashboard_bp)