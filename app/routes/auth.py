"""
Authentication Routes - Handles user signup, login, and logout
"""
from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
from app.services import get_auth_service
from app.utils.decorators import json_required

auth_bp = Blueprint('auth', __name__)
auth_service = get_auth_service()


@auth_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    """User signup"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        success, message, user = auth_service.register_user(username, email, password)
        
        if success:
            session['user_id'] = user.id
            session['username'] = user.username
            return jsonify({'success': True, 'message': message}), 201
        else:
            return jsonify({'error': message}), 400
    
    return render_template('signup.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        success, message, user = auth_service.authenticate_user(username, password)
        
        if success:
            session['user_id'] = user.id
            session['username'] = user.username
            return jsonify({'success': True, 'message': message}), 200
        else:
            return jsonify({'error': message}), 401
    
    return render_template('login.html')


@auth_bp.route('/logout')
def logout():
    """User logout"""
    session.clear()
    return redirect(url_for('main.index'))
