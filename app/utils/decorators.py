"""
Decorators - Reusable function decorators for common patterns
"""
from functools import wraps
from flask import session, redirect, url_for, jsonify, request


def login_required(f):
    """Decorator to require user login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            # API endpoints should always return JSON errors, including multipart uploads
            if request.is_json or request.path.startswith('/api/'):
                return jsonify({'error': 'Unauthorized - Please login first'}), 401
            return redirect(url_for('auth.signup'))
        return f(*args, **kwargs)
    return decorated_function


def json_required(f):
    """Decorator to require JSON content type"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not request.is_json:
            return jsonify({'error': 'Content-Type must be application/json'}), 400
        return f(*args, **kwargs)
    return decorated_function
