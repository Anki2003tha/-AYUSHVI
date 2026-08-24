"""
Mood Tracker Routes - Handles mood tracking API
"""
from flask import Blueprint, render_template, request, jsonify, session
from app.services import get_mood_service
from app.utils.decorators import login_required, json_required

mood_tracker_bp = Blueprint('mood_tracker', __name__)
mood_service = get_mood_service()


@mood_tracker_bp.route('/mood-tracker')
@login_required
def mood_tracker():
    """Mood tracking page"""
    return render_template('mood-tracker.html')


@mood_tracker_bp.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    user_id = session.get('user_id')
    moods = mood_service.get_user_moods(user_id)
    return render_template('dashboard.html', moods=moods)


@mood_tracker_bp.route('/api/mood', methods=['POST'])
@login_required
@json_required
def add_mood():
    """API endpoint to add mood entry"""
    data = request.get_json()
    mood_score = data.get('mood_score')
    notes = data.get('notes', '')
    
    success, message, entry = mood_service.add_mood_entry(
        session.get('user_id'),
        mood_score,
        notes
    )
    
    if success:
        return jsonify({'success': True, 'message': message, 'data': entry.to_dict()}), 201
    else:
        return jsonify({'error': message}), 400


@mood_tracker_bp.route('/api/moods', methods=['GET'])
@login_required
def get_moods():
    """API endpoint to get user moods"""
    user_id = session.get('user_id')
    moods = mood_service.get_user_moods(user_id)
    return jsonify({
        'moods': [m.to_dict() for m in moods]
    }), 200


@mood_tracker_bp.route('/api/mood/<int:mood_id>', methods=['PUT'])
@login_required
@json_required
def update_mood(mood_id):
    """API endpoint to update mood entry"""
    user_id = session.get('user_id')
    data = request.get_json()
    
    success, message, entry = mood_service.update_mood_entry(
        mood_id,
        user_id,
        data.get('mood_score'),
        data.get('notes')
    )
    
    if success:
        return jsonify({'success': True, 'message': message, 'data': entry.to_dict()}), 200
    else:
        return jsonify({'error': message}), 400


@mood_tracker_bp.route('/api/mood/<int:mood_id>', methods=['DELETE'])
@login_required
def delete_mood(mood_id):
    """API endpoint to delete mood entry"""
    user_id = session.get('user_id')
    success, message = mood_service.delete_mood_entry(mood_id, user_id)
    
    if success:
        return jsonify({'success': True, 'message': message}), 200
    else:
        return jsonify({'error': message}), 400


@mood_tracker_bp.route('/api/mood-stats', methods=['GET'])
@login_required
def mood_stats():
    """API endpoint to get mood statistics"""
    user_id = session.get('user_id')
    stats = mood_service.get_mood_stats(user_id)
    return jsonify(stats), 200
