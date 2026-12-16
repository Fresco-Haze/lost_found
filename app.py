"""
Application factory.  All routes live in routes/auth.py,
routes/items.py, and routes/admin.py.

Run:
    python app.py           (development)
    flask run               (via FLASK_APP=app)
"""

import os
from flask import Flask
from flask_wtf.csrf import CSRFProtect
from config import Config
from extensions import db


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialise extensions
    db.init_app(app)
    CSRFProtect(app)

    # Create DB tables on first run
    with app.app_context():
        import models
        db.create_all()
        os.makedirs('static/uploads', exist_ok=True)

    # Register blueprints
    from routes.auth  import auth_bp
    from routes.items import items_bp
    from routes.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(items_bp)
    app.register_blueprint(admin_bp)

    return app


app = create_app()

if __name__ == '__main__':
    app.run(debug=os.environ.get('FLASK_DEBUG') == '1')