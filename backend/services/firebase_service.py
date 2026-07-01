import logging

logger = logging.getLogger(__name__)

class FirebaseService:
    @classmethod
    def initialize(cls):
        logger.info("Firebase service initialized (mock mode)")
    
    @classmethod
    def verify_token(cls, token):
        if token:
            return {'uid': 'demo-user-123', 'email': 'user@example.com'}
        return None
    
    @classmethod
    def get_user(cls, uid):
        if uid:
            return {'uid': uid, 'role': 'user', 'email': 'user@example.com'}
        return None
