"""
Routes Package - Exports all route blueprints
"""
from app.routes.auth import auth_bp
from app.routes.plant_scanner import plant_scanner_bp
from app.routes.mood_tracker import mood_tracker_bp
from app.routes.main import main_bp

__all__ = ['auth_bp', 'plant_scanner_bp', 'mood_tracker_bp', 'main_bp']
