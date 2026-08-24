"""
Plant Scanner Routes - Handles plant identification API
"""
from flask import Blueprint, render_template, request, jsonify
from app.services import get_plant_service
from app.utils.decorators import login_required

plant_scanner_bp = Blueprint('plant_scanner', __name__)
plant_service = get_plant_service()


@plant_scanner_bp.route('/scanner')
def scanner():
    """Plant scanner page"""
    return render_template('scanner.html')


@plant_scanner_bp.route('/api/identify-plant', methods=['POST'])
@login_required
def identify_plant():
    """API endpoint to identify plant from image"""
    try:
        if not plant_service.is_model_loaded():
            return jsonify({
                'error': 'Plant identification model not loaded. Please train the model first.'
            }), 503
        
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Use plant service to identify plant
        result = plant_service.identify_plant_from_file(file.stream, top_k=3)
        
        if result['success']:
            return jsonify(result), 200
        else:
            return jsonify({'error': result['error']}), 422
    
    except Exception as e:
        return jsonify({'error': f'Error identifying plant: {str(e)}'}), 500
