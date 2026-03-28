from flask import Flask
from .config import Config
from .extensions import db, jwt, migrate

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    # Register blueprints
    from .auth.routes import auth_bp
    from .core.routes import core_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(core_bp, url_prefix="/api/core")

    @app.route("/health")
    def health_check():
        return {"status": "Invincible Core API is running"}, 200

    return app