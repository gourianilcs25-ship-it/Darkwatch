from flask import Flask, send_from_directory
from flask_cors import CORS
import os

from config import Config
from extensions import db, migrate, jwt


def create_app(config_class=Config):
    # Serve the frontend build directory as static files when available
    base_dir = os.path.dirname(__file__)
    frontend_build = os.path.abspath(os.path.join(base_dir, '..', 'Frontend', 'build'))
    # If the frontend build exists, tell Flask to serve it. Otherwise disable static serving.
    if os.path.isdir(frontend_build):
        app = Flask(__name__, static_folder=frontend_build)
    else:
        app = Flask(__name__, static_folder=None)
    app.config.from_object(config_class)

    CORS(app)
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    from models import User, Threat, Leak, IOC, Alert  # noqa: F401
    from routes import bp as api_bp
    app.register_blueprint(api_bp, url_prefix='/api')

    # API health endpoint
    @app.route('/api/health')
    def health():
        return {'status': 'DarkWatch API running'}

    # Serve frontend for all other non-API routes when build exists
    if app.static_folder:
        @app.route('/', defaults={'path': ''})
        @app.route('/<path:path>')
        def serve_frontend(path):
            # Don't interfere with API routes
            if path.startswith('api'):
                return {'msg': 'Not found'}, 404
            # If the requested path maps to an actual file in the build, serve it.
            requested = path or 'index.html'
            safe_path = os.path.join(app.static_folder, requested)
            if os.path.isfile(safe_path):
                return send_from_directory(app.static_folder, requested)
            # Otherwise return the SPA entrypoint
            return send_from_directory(app.static_folder, 'index.html')

    return app


if __name__ == '__main__':
    app = create_app()
    port = int(os.environ.get('PORT', 5000))
    # Enable debug only when explicitly requested via DEBUG env var.
    debug_flag = os.environ.get('DEBUG', os.environ.get('FLASK_DEBUG', '0')).lower() in ('1', 'true', 'yes')
    app.run(host='0.0.0.0', port=port, debug=debug_flag)
