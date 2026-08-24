"""
Helper Functions - Utility functions used across the application
"""
from app.utils.constants import PLANT_DATABASE, DEFAULT_PLANT_INFO


def get_plant_info(plant_name):
    """
    Get information about a plant from the database
    
    Args:
        plant_name: Name of the plant
    
    Returns:
        Dictionary with plant information
    """
    return PLANT_DATABASE.get(plant_name, DEFAULT_PLANT_INFO)


def format_confidence(confidence_percent):
    """
    Classify confidence level based on percentage
    
    Args:
        confidence_percent: Confidence percentage (0-100)
    
    Returns:
        Confidence level string: 'low', 'medium', 'high'
    """
    if confidence_percent < 55:
        return 'low'
    elif confidence_percent < 75:
        return 'medium'
    else:
        return 'high'


def validate_mood_score(mood_score):
    """
    Validate mood score input
    
    Args:
        mood_score: Mood score value
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not isinstance(mood_score, int):
        return False, "Mood score must be an integer"
    if not (1 <= mood_score <= 10):
        return False, "Mood score must be between 1 and 10"
    return True, ""
