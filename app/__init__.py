"""
Flask Application Factory
Initializes and configures the Flask application with all components
"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
from sqlalchemy import text

# Initialize database
db = SQLAlchemy()


def create_app(config_name=None):
    """
    Application factory function
    
    Args:
        config_name: Configuration environment name (development, production, testing)
    
    Returns:
        Configured Flask application instance
    """
    from config import get_config
    
    app = Flask(__name__, 
                 template_folder='../templates',
                 static_folder='../static')
    
    # Load configuration
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    
    config = get_config(config_name)
    app.config.from_object(config)
    
    # Initialize extensions
    db.init_app(app)
    
    # Create upload folder
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Register blueprints
    from app.routes import auth_bp, plant_scanner_bp, mood_tracker_bp, main_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(plant_scanner_bp)
    app.register_blueprint(mood_tracker_bp)
    app.register_blueprint(main_bp)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register CLI commands
    register_cli_commands(app)

    # Register shell context
    register_shell_context(app)
    
    # Load plant model on app startup
    with app.app_context():
        db.create_all()
        ensure_sqlite_schema()
        from app.services.plant_service import initialize_plant_model
        initialize_plant_model()
    
    return app


def register_error_handlers(app):
    """Register error handlers"""
    from flask import render_template
    
    @app.errorhandler(404)
    def not_found(error):
        return render_template('404.html'), 404
    
    @app.errorhandler(500)
    def server_error(error):
        return render_template('500.html'), 500


def register_cli_commands(app):
    """Register CLI commands"""
    @app.cli.command()
    def init_db():
        """Initialize the database"""
        db.create_all()
        print("✓ Database initialized!")
    
    @app.cli.command()
    def seed_db():
        """Seed database with sample data"""
        from app.models import User, MoodEntry
        
        # Add sample users
        if not User.query.first():
            user = User(username='demo', email='demo@example.com', password='demo123')
            db.session.add(user)
            db.session.commit()
            print("✓ Database seeded with sample data!")
        else:
            print("ℹ Database already contains data")


def register_shell_context(app):
    """Register shell context processor on the app instance."""
    @app.shell_context_processor
    def make_shell_context():
        from app.models import User, MoodEntry
        return {
            'db': db,
            'User': User,
            'MoodEntry': MoodEntry
        }


def ensure_sqlite_schema():
    """Apply lightweight SQLite schema fixes for existing local databases."""
    try:
        # Only for SQLite local DBs
        if not str(db.engine.url).startswith('sqlite'):
            return

        cols = db.session.execute(text("PRAGMA table_info(mood_entry)")).fetchall()
        col_names = {row[1] for row in cols}

        if 'notes' not in col_names:
            db.session.execute(text("ALTER TABLE mood_entry ADD COLUMN notes TEXT"))
            db.session.commit()
            print("✓ Database schema updated: added mood_entry.notes")
    except Exception as e:
        db.session.rollback()
        print(f"⚠ Schema sync warning: {e}")
