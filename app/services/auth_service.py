"""
Authentication Service - Handles user authentication and validation
"""
from app import db
from app.models import User


class AuthService:
    """Service for authentication operations"""
    
    @staticmethod
    def register_user(username, email, password):
        """
        Register a new user
        
        Args:
            username: User's username
            email: User's email
            password: User's password (plain text)
        
        Returns:
            Tuple of (success, message, user_object_or_error)
        """
        if not all([username, email, password]):
            return False, "Missing required fields", None
        
        if User.query.filter_by(username=username).first():
            return False, "Username already exists", None
        
        if User.query.filter_by(email=email).first():
            return False, "Email already exists", None
        
        try:
            user = User(username=username, email=email, password=password)
            db.session.add(user)
            db.session.commit()
            return True, "Account created successfully!", user
        except Exception as e:
            db.session.rollback()
            return False, f"Error creating account: {str(e)}", None
    
    @staticmethod
    def authenticate_user(username, password):
        """
        Authenticate a user
        
        Args:
            username: User's username
            password: User's password (plain text)
        
        Returns:
            Tuple of (success, message, user_object)
        """
        user = User.query.filter_by(username=username).first()
        
        if not user or user.password != password:
            return False, "Invalid username or password", None
        
        return True, "Logged in successfully!", user
    
    @staticmethod
    def get_user_by_id(user_id):
        """
        Get user by ID
        
        Args:
            user_id: User's ID
        
        Returns:
            User object or None
        """
        return User.query.get(user_id)
    
    @staticmethod
    def get_user_by_username(username):
        """
        Get user by username
        
        Args:
            username: User's username
        
        Returns:
            User object or None
        """
        return User.query.filter_by(username=username).first()


def get_auth_service():
    """Get the auth service instance"""
    return AuthService()
