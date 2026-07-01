from flask import Flask, jsonify
from flask_cors import CORS
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv
import os
import logging
# pyrefly: ignore [missing-import]
from config.config import config
from routes.auth_routes import auth_bp
from routes.plant_routes import plant_bp
# pyrefly: ignore [missing-import]
from services.firebase_service import FirebaseService

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)

# Load config
config_name = os.getenv('FLASK_ENV', 'development')
app.config.from_object(config[config_name])

# Initialize CORS
CORS(app, origins=os.getenv('ALLOWED_ORIGINS', 'http://localhost:3000').split(','))

# Initialize Firebase (optional)
try:
    FirebaseService.initialize()
    logger.info("Firebase initialized")
except Exception as e:
    logger.warning(f"Firebase not available: {str(e)}")

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(plant_bp)

# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'service': 'AYUSHVI API',
        'version': '1.0.0'
    }), 200

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def server_error(error):
    logger.error(f"Server error: {str(error)}")
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    port = int(os.getenv('API_PORT', 5000))
    logger.info(f"Starting AYUSHVI API on port {port}")
    app.run(
        host=os.getenv('API_HOST', '0.0.0.0'),
        port=port,
        debug=app.config['DEBUG']
    )