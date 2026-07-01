from flask import Blueprint, request, jsonify
from services.firebase_service import FirebaseService
import logging

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')
logger = logging.getLogger(__name__)

@auth_bp.route('/verify-token', methods=['POST'])
def verify_token():
    try:
        data = request.get_json()
        token = data.get('token')
        if not token:
            return jsonify({'error': 'No token provided'}), 400
        
        decoded_token = FirebaseService.verify_token(token)
        if not decoded_token:
            return jsonify({'error': 'Invalid token'}), 401
        
        user = FirebaseService.get_user(decoded_token['uid'])
        return jsonify({'success': True, 'user': user, 'uid': decoded_token['uid']}), 200
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        return jsonify({'error': 'Token verification failed'}), 500

@auth_bp.route('/sync-user', methods=['POST'])
def sync_user():
    try:
        data = request.get_json()
        uid = data.get('uid')
        if not uid:
            return jsonify({'error': 'User ID required'}), 400
        
        logger.info(f"Syncing user: {uid}")
        return jsonify({'success': True, 'message': 'User synced successfully'}), 200
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        return jsonify({'error': 'User sync failed'}), 500
