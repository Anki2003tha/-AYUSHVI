"""
Application Entry Point - Flask Application Runner
"""
import os
from app import create_app, db


def main():
    """Main entry point"""
    # Create Flask app
    app = create_app()
    
    # Initialize database
    with app.app_context():
        db.create_all()
    
    # Run the application
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000,
        use_reloader=False  # Fix for "signal only works in main thread" error
    )


if __name__ == '__main__':
    main()
