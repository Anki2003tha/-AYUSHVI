from flask import request, jsonify
from functools import wraps
from services.firebase_service import FirebaseService
import logging

logger = logging.getLogger(__name__)

def require_auth(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            auth_header = request.headers.get('Authorization')
            if not auth_header:
                return jsonify({'error': 'No authorization header'}), 401
            
            parts = auth_header.split()
            if len(parts) != 2 or parts[0] != 'Bearer':
                return jsonify({'error': 'Invalid authorization header'}), 401
            
            token = parts[1]
            decoded_token = FirebaseService.verify_token(token)
            
            if not decoded_token:
                return jsonify({'error': 'Invalid token'}), 401
            
            user = FirebaseService.get_user(decoded_token['uid'])
            if not user:
                user = {'role': 'user'}
            
            kwargs['current_user'] = {
                'uid': decoded_token['uid'],
                'email': decoded_token.get('email'),
                'role': user.get('role', 'user')
            }
            return f(*args, **kwargs)
        except Exception as e:
            logger.error(f"Auth error: {str(e)}")
            return jsonify({'error': 'Authentication failed'}), 401
    
    return decorated_function
