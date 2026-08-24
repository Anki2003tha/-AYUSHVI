"""
Mood Entry Model - Handles mood tracking entries
"""
from datetime import datetime
from app import db


class MoodEntry(db.Model):
    """Mood tracking entries"""
    __tablename__ = 'mood_entry'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, index=True)
    mood_score = db.Column(db.Integer, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    notes = db.Column(db.Text, nullable=True)
    
    def __repr__(self):
        return f'<MoodEntry {self.mood_score}>'
    
    def to_dict(self):
        """Convert mood entry to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'mood_score': self.mood_score,
            'timestamp': self.timestamp.isoformat(),
            'notes': self.notes
        }
