"""
Mood Service - Handles mood tracking operations
"""
from app import db
from app.models import MoodEntry
from app.utils.helpers import validate_mood_score


class MoodService:
    """Service for mood tracking operations"""
    
    @staticmethod
    def add_mood_entry(user_id, mood_score, notes=None):
        """
        Add a new mood entry
        
        Args:
            user_id: ID of the user
            mood_score: Mood score (1-10)
            notes: Optional notes about the mood
        
        Returns:
            Tuple of (success, message, entry_object)
        """
        # Validate mood score
        is_valid, error_msg = validate_mood_score(mood_score)
        if not is_valid:
            return False, error_msg, None
        
        try:
            entry = MoodEntry(user_id=user_id, mood_score=mood_score, notes=notes)
            db.session.add(entry)
            db.session.commit()
            return True, "Mood recorded!", entry
        except Exception as e:
            db.session.rollback()
            return False, f"Error recording mood: {str(e)}", None
    
    @staticmethod
    def get_user_moods(user_id):
        """
        Get all mood entries for a user
        
        Args:
            user_id: ID of the user
        
        Returns:
            List of mood entries
        """
        return MoodEntry.query.filter_by(user_id=user_id).all()
    
    @staticmethod
    def get_mood_by_id(mood_id, user_id):
        """
        Get a specific mood entry
        
        Args:
            mood_id: ID of the mood entry
            user_id: ID of the user (for security)
        
        Returns:
            MoodEntry object or None
        """
        return MoodEntry.query.filter_by(id=mood_id, user_id=user_id).first()
    
    @staticmethod
    def update_mood_entry(mood_id, user_id, mood_score=None, notes=None):
        """
        Update a mood entry
        
        Args:
            mood_id: ID of the mood entry
            user_id: ID of the user (for security)
            mood_score: New mood score (optional)
            notes: New notes (optional)
        
        Returns:
            Tuple of (success, message, entry_object)
        """
        entry = MoodEntry.query.filter_by(id=mood_id, user_id=user_id).first()
        
        if not entry:
            return False, "Mood entry not found", None
        
        try:
            if mood_score is not None:
                is_valid, error_msg = validate_mood_score(mood_score)
                if not is_valid:
                    return False, error_msg, None
                entry.mood_score = mood_score
            
            if notes is not None:
                entry.notes = notes
            
            db.session.commit()
            return True, "Mood entry updated!", entry
        except Exception as e:
            db.session.rollback()
            return False, f"Error updating mood: {str(e)}", None
    
    @staticmethod
    def delete_mood_entry(mood_id, user_id):
        """
        Delete a mood entry
        
        Args:
            mood_id: ID of the mood entry
            user_id: ID of the user (for security)
        
        Returns:
            Tuple of (success, message)
        """
        entry = MoodEntry.query.filter_by(id=mood_id, user_id=user_id).first()
        
        if not entry:
            return False, "Mood entry not found"
        
        try:
            db.session.delete(entry)
            db.session.commit()
            return True, "Mood entry deleted!"
        except Exception as e:
            db.session.rollback()
            return False, f"Error deleting mood: {str(e)}"
    
    @staticmethod
    def get_mood_stats(user_id):
        """
        Get mood statistics for a user
        
        Args:
            user_id: ID of the user
        
        Returns:
            Dictionary with mood statistics
        """
        moods = MoodEntry.query.filter_by(user_id=user_id).all()
        
        if not moods:
            return {
                'count': 0,
                'average': 0,
                'min': 0,
                'max': 0
            }
        
        scores = [m.mood_score for m in moods]
        return {
            'count': len(scores),
            'average': sum(scores) / len(scores),
            'min': min(scores),
            'max': max(scores)
        }


def get_mood_service():
    """Get the mood service instance"""
    return MoodService()
