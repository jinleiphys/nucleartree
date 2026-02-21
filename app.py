"""Nuclear Physics Family Tree - Flask Application."""

import logging

from flask import Flask

from config import Config
from models import db


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)

    # Register blueprints
    from routes.main import main_bp
    from routes.researcher import researcher_bp
    from routes.tree import tree_bp
    from routes.search import search_bp
    from routes.admin import admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(researcher_bp)
    app.register_blueprint(tree_bp)
    app.register_blueprint(search_bp)
    app.register_blueprint(admin_bp)

    # Create tables on first request if they don't exist
    with app.app_context():
        db.create_all()

    # Setup logging
    logging.basicConfig(level=logging.INFO)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5001)
