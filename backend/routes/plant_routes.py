from flask import Blueprint, request, jsonify
from ml.plant_identifier import PlantIdentifier
from services.plant_service import PlantService
from middlewares.auth_middleware import require_auth
import logging

plant_bp = Blueprint('plants', __name__, url_prefix='/api/plants')
logger = logging.getLogger(__name__)

@plant_bp.route('/identify', methods=['POST'])
@require_auth
def identify_plant(current_user):
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        image_file = request.files['image']
        if image_file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        result = PlantIdentifier.identify_plant(image_file)
        if not result['success']:
            return jsonify({'error': 'Failed to identify plant'}), 400
        
        plant_id = result['plant']['id']
        plant_details = PlantService.get_plant_by_id(plant_id)
        
        if not plant_details:
            return jsonify({'success': True, 'plant': result['plant']}), 200
        
        return jsonify({'success': True, 'plant': plant_details, 'confidence': result['plant']['confidence']}), 200
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        return jsonify({'error': 'Plant identification failed'}), 500

@plant_bp.route('/<plant_id>', methods=['GET'])
@require_auth
def get_plant(plant_id, current_user):
    try:
        plant = PlantService.get_plant_by_id(plant_id)
        if not plant:
            return jsonify({'error': 'Plant not found'}), 404
        return jsonify({'success': True, 'plant': plant}), 200
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        return jsonify({'error': 'Failed to fetch plant'}), 500

@plant_bp.route('/history', methods=['GET'])
@require_auth
def get_plant_history(current_user):
    try:
        page = request.args.get('page', 1, type=int)
        limit = request.args.get('limit', 20, type=int)
        history = PlantService.get_user_plant_history(current_user['uid'], page=page, limit=limit)
        return jsonify({'success': True, 'data': history}), 200
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        return jsonify({'error': 'Failed to fetch history'}), 500

@plant_bp.route('/history/<plant_id>', methods=['POST'])
@require_auth
def save_to_history(plant_id, current_user):
    try:
        uid = current_user['uid']
        success = PlantService.save_plant_to_user_history(uid, plant_id)
        if not success:
            return jsonify({'error': 'Failed to save plant'}), 400
        return jsonify({'success': True, 'message': 'Plant saved to history'}), 200
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        return jsonify({'error': 'Failed to save plant'}), 500
