"""
Ayushvi - Plant Identification & Health Tracking Application
Main Flask Application Entry Point
"""
from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from functools import wraps
import os
from datetime import datetime
import json
import numpy as np
from PIL import Image
from io import BytesIO
import base64
import tensorflow as tf
from werkzeug.utils import secure_filename

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///ayushvi.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create upload folder
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize database
db = SQLAlchemy(app)

# Load plant identification model
MODEL_PATH = 'models/plant_model.h5'
CLASSES_PATH = 'models/plant_classes.json'

plant_model = None
plant_classes = None
model_loaded = False

def load_plant_model():
    """Load the trained plant identification model"""
    global plant_model, plant_classes, model_loaded
    try:
        if os.path.exists(MODEL_PATH) and os.path.exists(CLASSES_PATH):
            plant_model = tf.keras.models.load_model(MODEL_PATH)
            with open(CLASSES_PATH, 'r') as f:
                plant_classes = json.load(f)
            model_loaded = True
            print("✓ Plant identification model loaded successfully")
            return True
        else:
            print("⚠ Plant model not found. Run train_model.py to train the model.")
            return False
    except Exception as e:
        print(f"Error loading model: {e}")
        return False

# Try to load model at startup
load_plant_model()

# ==================== Database Models ====================
class User(db.Model):
    """User model for authentication"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    mood_entries = db.relationship('MoodEntry', backref='user', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<User {self.username}>'

class MoodEntry(db.Model):
    """Mood tracking entries"""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    mood_score = db.Column(db.Integer, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<MoodEntry {self.mood_score}>'

# ==================== Helper Functions ====================
def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('signup'))
        return f(*args, **kwargs)
    return decorated_function

# ==================== Routes ====================

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    """User signup page"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        if not all([username, email, password]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already exists'}), 400
        
        if User.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already exists'}), 400
        
        user = User(username=username, email=email, password=password)
        db.session.add(user)
        db.session.commit()
        
        session['user_id'] = user.id
        session['username'] = user.username
        
        return jsonify({'success': True, 'message': 'Account created successfully!'}), 201
    
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if not user or user.password != password:
            return jsonify({'error': 'Invalid username or password'}), 401
        
        session['user_id'] = user.id
        session['username'] = user.username
        
        return jsonify({'success': True, 'message': 'Logged in successfully!'}), 200
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    user_id = session.get('user_id')
    moods = MoodEntry.query.filter_by(user_id=user_id).all()
    return render_template('dashboard.html', moods=moods)

@app.route('/mood-tracker')
@login_required
def mood_tracker():
    """Mood tracking page"""
    return render_template('mood-tracker.html')

@app.route('/scanner')
def scanner():
    """Plant scanner page"""
    return render_template('scanner.html')

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

def predict_plant(image_array, top_k=3):
    """Predict plant from image array and return top-k candidates"""
    if not model_loaded or plant_model is None:
        return None, 0, []
    
    try:
        # Prepare image for model
        img = tf.image.resize(image_array, (224, 224))
        img = np.expand_dims(img, axis=0)
        img = img / 255.0
        
        # Make prediction
        predictions = plant_model.predict(img, verbose=0)[0]
        sorted_idx = np.argsort(predictions)[::-1]
        candidates = []
        for idx in sorted_idx[:top_k]:
            candidates.append({
                'name': plant_classes[idx],
                'confidence': float(predictions[idx])
            })
        best_idx = sorted_idx[0]
        best_name = plant_classes[best_idx]
        best_conf = float(predictions[best_idx])
        
        return best_name, best_conf, candidates
    except Exception as e:
        print(f"Error in prediction: {e}")
        return None, 0, []

@app.route('/api/identify-plant', methods=['POST'])
@login_required
def identify_plant():
    """API endpoint to identify plant from image"""
    try:
        if not model_loaded:
            return jsonify({'error': 'Plant identification model not loaded. Please train the model first.'}), 503
        
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Read and process image
        img = Image.open(file.stream).convert('RGB')
        img_array = np.array(img)
        
        # Predict plant (with top candidates)
        plant_name, confidence, candidates = predict_plant(img_array, top_k=3)
        
        if plant_name is None:
            return jsonify({'error': 'Failed to identify plant'}), 500
        
        # Get plant info (you can expand this with a database)
        plant_info_map = {c['name']: get_plant_info(c['name']) for c in candidates} if candidates else {}
        plant_info = plant_info_map.get(plant_name, get_plant_info(plant_name))

        confidence_pct = round(confidence * 100, 2)
        confidence_level = 'high'
        if confidence_pct < 55:
            confidence_level = 'low'
        elif confidence_pct < 75:
            confidence_level = 'medium'

        return jsonify({
            'success': True,
            'plant_name': plant_name,
            'confidence': confidence_pct,
            'confidence_level': confidence_level,
            'info': plant_info,
            'candidates': [{'name': c['name'], 'confidence': round(c['confidence'] * 100, 2)} for c in candidates],
            'candidate_info': plant_info_map,
            'note': ''
        }), 200
        
    except Exception as e:
        print(f"Error identifying plant: {e}")
        return jsonify({'error': str(e)}), 500

def get_plant_info(plant_name):
    """Get information about a plant"""
    # Plant database - expand this as needed
    plant_database = {
        'Neem': {
            'scientific_name': 'Azadirachta indica',
            'family': 'Meliaceae',
            'benefits': ['Antimicrobial', 'Anti-inflammatory', 'Immune booster'],
            'care_tips': ['Water regularly', 'Place in bright sunlight', 'Use well-draining soil'],
            'uses': ['Traditional medicine', 'Pest control', 'Skincare'],
            'ayurvedic_uses': ['Neem leaf paste for skin soothing', 'Neem water gargle for oral hygiene', 'Neem oil as a mild scalp cleanser'],
            'home_remedies': ['Boil 5-7 leaves in water and use as a facial rinse for acne-prone skin', 'Mix neem powder with turmeric for a purifying face pack', 'Neem twigs traditionally used as a natural toothbrush']
        },
        'Mint': {
            'scientific_name': 'Mentha',
            'family': 'Lamiaceae',
            'benefits': ['Aids digestion', 'Cooling effect', 'Fresh aroma'],
            'care_tips': ['Keep soil moist', 'Partial shade acceptable', 'Prune regularly'],
            'uses': ['Cooking', 'Tea', 'Aromatherapy'],
            'ayurvedic_uses': ['Pudina tea for easing bloating', 'Mint steam inhalation for nasal relief'],
            'home_remedies': ['Crush fresh mint with honey for a soothing throat mix', 'Mint leaves in buttermilk to calm the stomach', 'Use mint paste with sandalwood to cool the skin']
        },
        'Tulsi': {
            'scientific_name': 'Ocimum tenuiflorum',
            'family': 'Lamiaceae',
            'benefits': ['Boosts immunity', 'Antistress', 'Antibacterial'],
            'care_tips': ['Regular watering', 'Bright sunlight', 'Well-draining soil'],
            'uses': ['Religious significance', 'Herbal tea', 'Traditional medicine'],
            'ayurvedic_uses': ['Tulsi tea to soothe cough and cold', 'Chew 2-3 leaves daily for respiratory support'],
            'home_remedies': ['Tulsi ginger tea for sore throat', 'Tulsi leaves with honey for mild cough', 'Tulsi steam inhalation for congestion relief']
        },
        'Lemon': {
            'scientific_name': 'Citrus limon',
            'family': 'Rutaceae',
            'benefits': ['Vitamin C', 'Aids digestion', 'Detoxifying'],
            'care_tips': ['6-8 hours sunlight', 'Well-draining soil', 'Regular watering'],
            'uses': ['Cooking', 'Juice', 'Cleaning'],
            'ayurvedic_uses': ['Warm lemon water in the morning for digestion', 'Lemon zest as a mild appetite stimulant'],
            'home_remedies': ['Honey-lemon water for soothing throat', 'Lemon peel steam for stuffy nose', 'Lemon juice with rock salt as a digestive sherbet']
        },
        'Rose': {
            'scientific_name': 'Rosa',
            'family': 'Rosaceae',
            'benefits': ['Aesthetic beauty', 'Fragrance', 'Mood booster'],
            'care_tips': ['Full sunlight', 'Regular pruning', 'Moist soil'],
            'uses': ['Decoration', 'Perfume', 'Skincare'],
            'ayurvedic_uses': ['Rose petal infusion for cooling the body (sheetal)', 'Gulkand (rose petal preserve) for mild acidity relief'],
            'home_remedies': ['Rose water as a gentle facial toner', 'Cool rose petal tea to reduce heat rash feeling', 'Mix rose petals with milk for a calming face pack']
        },
        'Papaya': {
            'scientific_name': 'Carica papaya',
            'family': 'Caricaceae',
            'benefits': ['Rich in enzymes', 'Supports digestion', 'Vitamin A source'],
            'care_tips': ['Plenty of sunlight', 'Deep but infrequent watering', 'Well-draining soil with compost'],
            'uses': ['Fruit consumption', 'Enzyme source', 'Skincare'],
            'ayurvedic_uses': ['Papaya pulp face mask for mild exfoliation', 'Raw papaya pieces with black salt to aid digestion'],
            'home_remedies': ['Mashed ripe papaya with honey as a gentle skin brightener', 'Papaya leaf decoction traditionally used for platelet support (consult doctor)']
        },
        'Palak(Spinach)': {
            'scientific_name': 'Spinacia oleracea',
            'family': 'Amaranthaceae',
            'benefits': ['Iron rich', 'Supports hemoglobin', 'Good for eyes'],
            'care_tips': ['Partial shade to sun', 'Consistent moisture', 'Loose fertile soil'],
            'uses': ['Cooking', 'Green smoothies', 'Iron supplementation'],
            'ayurvedic_uses': ['Lightly cooked palak with ghee for better absorption', 'Palak soup for gentle nourishment post-illness'],
            'home_remedies': ['Palak dal for iron boost', 'Palak with lemon to improve iron uptake']
        },
        'Parijatha': {
            'scientific_name': 'Nyctanthes arbor-tristis',
            'family': 'Oleaceae',
            'benefits': ['Fragrant flowers', 'Traditionally soothing joints'],
            'care_tips': ['Well-drained soil', 'Full to partial sun', 'Avoid overwatering'],
            'uses': ['Ornamental', 'Traditional decoctions'],
            'ayurvedic_uses': ['Leaves decoction traditionally used for joint comfort', 'Flowers used in mild aromatic teas'],
            'home_remedies': ['Parijatha leaf tea (light) for seasonal aches, consult practitioner', 'Use flowers in warm bath for relaxation']
        },
        'Pomoegranate': {
            'scientific_name': 'Punica granatum',
            'family': 'Lythraceae',
            'benefits': ['Antioxidant rich', 'Iron supportive', 'Heart friendly'],
            'care_tips': ['Full sun', 'Deep watering every 7-10 days', 'Prune to open canopy'],
            'uses': ['Fruit', 'Juice', 'Culinary'],
            'ayurvedic_uses': ['Dried peel powder with honey for mild digestive support', 'Pomegranate juice for anemia support'],
            'home_remedies': ['Pomegranate rind infusion for loose motions (light and short-term)', 'Seeds with black salt to aid digestion']
        },
        'Pumpkin': {
            'scientific_name': 'Cucurbita maxima',
            'family': 'Cucurbitaceae',
            'benefits': ['Beta-carotene rich', 'Gut friendly', 'Cooling'],
            'care_tips': ['Full sun', 'Even moisture', 'Nutrient-rich soil'],
            'uses': ['Cooking', 'Soups', 'Seeds as snacks'],
            'ayurvedic_uses': ['Pumpkin soup for light, sattvic meals', 'Roasted seeds for healthy fats'],
            'home_remedies': ['Pumpkin mash with a pinch of cumin for easy digestion', 'Pumpkin seed powder in smoothies for zinc']
        },
        'Raddish': {
            'scientific_name': 'Raphanus sativus',
            'family': 'Brassicaceae',
            'benefits': ['Supports liver function', 'Rich in fiber'],
            'care_tips': ['Full sun', 'Light well-drained soil', 'Regular watering to avoid bitterness'],
            'uses': ['Salads', 'Pickles', 'Juice'],
            'ayurvedic_uses': ['Mooli with ajwain to ease bloating', 'Radish juice in small quantities for detox support'],
            'home_remedies': ['Lightly sautéed radish with turmeric to reduce pungency', 'Radish leaf stir-fry for additional iron']
        }
    }
    
    # Return info if available, otherwise return generic info
    if plant_name in plant_database:
        return plant_database[plant_name]
    else:
        return {
            'scientific_name': 'Unknown',
            'family': 'Unknown',
            'benefits': ['Provides oxygen', 'Natural beauty', 'Air purification'],
            'care_tips': ['Regular watering', 'Adequate sunlight', 'Well-draining soil'],
            'uses': ['Decoration', 'Air purification'],
            'ayurvedic_uses': ['General green presence helps lower stress perception'],
            'home_remedies': ['Keep nearby for visual calm; add fresh leaves of known herbs to warm water for gentle inhalation']
        }

@app.route('/api/mood', methods=['POST'])
@login_required
def add_mood():
    """API endpoint to add mood entry"""
    data = request.get_json()
    mood_score = data.get('mood_score')
    
    if not mood_score or not isinstance(mood_score, int) or not (1 <= mood_score <= 10):
        return jsonify({'error': 'Invalid mood score'}), 400
    
    entry = MoodEntry(user_id=session.get('user_id'), mood_score=mood_score)
    db.session.add(entry)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Mood recorded!'}), 201

@app.route('/api/moods')
@login_required
def get_moods():
    """API endpoint to get user moods"""
    user_id = session.get('user_id')
    moods = MoodEntry.query.filter_by(user_id=user_id).all()
    return jsonify({
        'moods': [{'id': m.id, 'score': m.mood_score, 'timestamp': m.timestamp.isoformat()} for m in moods]
    })

# ==================== Error Handlers ====================
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500

# ==================== Application Context ====================
@app.shell_context_processor
def make_shell_context():
    """Context for Flask shell"""
    return {'db': db, 'User': User, 'MoodEntry': MoodEntry}

# ==================== Database Initialization ====================
def init_db():
    """Initialize database"""
    with app.app_context():
        db.create_all()
        print("Database initialized!")

if __name__ == '__main__':
    init_db()
    # use_reloader=False fixes "signal only works in main thread" error
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
