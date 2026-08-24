# 🌿 Ayushvi - Plant Health & Mood Tracking Application

Welcome to Ayushvi! A modern, innovative application that combines plant identification with mood tracking for a holistic wellness experience.

## ✨ Features

- **📸 AI Plant Scanner** - Identify plants using image recognition
- **💚 Mood Tracker** - Track your emotional wellness daily
- **📊 Dashboard** - Visualize your plant collection and mood trends
- **🌿 Plant Database** - Comprehensive information about thousands of plants
- **📈 Analytics** - Beautiful charts showing your mood and plant journey
- **🔐 Secure** - Safe, encrypted data storage
- **📱 Responsive Design** - Works on desktop, tablet, and mobile

## 🏗️ Architecture

This project uses a **Component-Driven Architecture** for better scalability and maintainability:

```
app/
├── models/           (Database layer)
├── services/         (Business logic)
├── routes/           (HTTP endpoints)
└── utils/            (Utilities & helpers)
```

### ✅ Single-Project Layout (Unified AYUSHVI)

This is now a **single project folder** (not two projects). Ayurvedic model assets are embedded locally:

```
AYUSHVI/
├── app/
│   ├── routes/plant_scanner.py
│   ├── services/plant_service.py
│   └── utils/constants.py
├── assets/
│   └── ayurvedic/
│       ├── plant_data.json
│       └── weights/best.pt
├── templates/
├── static/
└── run.py
```

### 🔄 Plant Identification Flow (Easy to follow)

1. User uploads image in `/scanner`
2. Route calls `PlantService.identify_plant_from_file(...)`
3. Service loads Ayurvedic YOLO model (`assets/ayurvedic/weights/best.pt`)
4. Top prediction is mapped to detailed data from `assets/ayurvedic/plant_data.json`
5. API returns:
  - predicted plant name
  - confidence
  - candidate plants
  - medicinal/usage details (Hindi/common/scientific + info)

📚 **Architecture Documentation:**
- [Component Architecture Guide](COMPONENT_ARCHITECTURE_GUIDE.md) - Detailed explanation
- [Migration Guide](MIGRATION_GUIDE.md) - How to use the new structure
- [Quick Reference](ARCHITECTURE_QUICK_REFERENCE.md) - Quick lookup guide

## 🚀 Quick Start

### Windows Users - RECOMMENDED WAY

1. **Double-click `run.bat`** in the project folder
   - The script will automatically:
     - Create a virtual environment
     - Install dependencies
     - Initialize the database
     - Start the application

2. **In a NEW terminal window, train the plant model:**
   ```bash
   cd "c:\path\to\mini_project"
   # Activate venv
   venv\Scripts\activate.bat
   
   # Train the model (one-time setup)
   python train_model.py
   ```

3. **Open your browser** to `http://localhost:5000`

4. **Create an account** and start using Ayushvi!

### Mac/Linux Users

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# In one terminal - Train the model (one time)
python train_model.py

# In another terminal - Run the application (NEW component-driven way)
python run.py

# OR run the legacy way
python app.py
```

Then open `http://localhost:5000` in your browser.

### Using Flask CLI (Recommended for Development)

```bash
# Activate virtual environment first
source venv/bin/activate  # Mac/Linux
# or
venv\Scripts\activate.bat  # Windows

# Set Flask environment
export FLASK_ENV=development  # Mac/Linux
# or
set FLASK_ENV=development  # Windows

# Run the app
flask run

# Or use the entry point
python run.py
```

### Flask Commands

```bash
# Initialize database
flask init-db

# Seed database with sample data
flask seed-db

# Interactive Flask shell
flask shell
```

## 🤖 Training the Plant Identification Model

**Important:** You must train the model before plant identification will work.

### Automatic Training
```bash
python train_model.py
```

This script will:
- Load the plant dataset from the `train/` directory (65 plant classes!)
- Build a deep CNN model
- Train for up to 20 epochs with validation
- Save the model to `models/plant_model.h5`
- Save class names to `models/plant_classes.json`

### What It Trains On
- **65 plant classes** including:
  - Medicinal plants (Neem, Tulsi, Mint, etc.)
  - Vegetables (Onion, Garlic, Chilly, etc.)
  - Fruits (Mango, Papaya, Guava, etc.)
  - Flowers (Rose, Marigold, Jasmine, etc.)
  - And many more!

### Training Time
- Initial setup: 2-5 minutes (depends on your computer)
- Training itself: 30-120 minutes (depends on hardware)
- For GPU acceleration, install `tensorflow-gpu`

### Model Performance
- Expected accuracy: 85-92% on test data
- Works best with clear, well-lit images
- Recognizes plants from multiple angles

## 🧹 Clean Up Project (Optional)

Remove unnecessary files from the project:
```bash
python cleanup.py
```

This will remove:
- Old HTML files
- Jupyter notebook cache
- Unused datasets
- Build artifacts

## 📋 System Requirements

- Python 3.7 or higher
- Modern web browser (Chrome, Firefox, Safari, Edge)
- Internet connection (for initial setup)

## 🎯 Main Pages

### Home Page
Landing page showcasing Ayushvi's features and value proposition. Features an attractive hero section with call-to-action buttons.

### Sign Up / Login
Modern authentication pages with form validation and error handling. Secure user account creation and management.

### Dashboard
Personal dashboard showing:
- Total mood entries
- Average mood score
- Current streak
- Mood history chart
- Quick access to main features

### Mood Tracker
Beautiful mood tracking interface with:
- Emoji-based mood selection
- Slider for precise scoring
- Notes and observations
- Daily mood history

### Plant Scanner
Advanced plant identification featuring:
- Drag-and-drop image upload
- Real-time image preview
- Plant identification (mock demo)
- Detailed care information
- Plant benefits and tips

### About Page
Information about:
- Ayushvi's mission and vision
- Scientific research on plants
- Feature explanations
- Contact information

## 🎨 Design Highlights

- **Modern UI** - Clean, contemporary design with smooth animations
- **Responsive** - Perfect on all screen sizes
- **Accessible** - Easy to use for everyone
- **Interactive** - Engaging features with real-time updates
- **Professional** - Enterprise-grade styling and interactions

## 💾 Database

Ayushvi uses SQLite for data storage. The database is automatically created when you first run the application.

### Models
- **User** - User accounts with authentication
- **MoodEntry** - Daily mood tracking entries

## 🔧 Configuration

### Environment Variables (Optional)

Create a `.env` file in the project root:

```
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///ayushvi.db
```

## 📱 API Endpoints

### Authentication
- `POST /signup` - Create new account
- `POST /login` - Login to account
- `/logout` - Logout

### Mood Tracking
- `POST /api/mood` - Add mood entry
- `GET /api/moods` - Get user's mood entries

### Pages
- `/` - Home page
- `/dashboard` - User dashboard
- `/mood-tracker` - Mood tracking interface
- `/scanner` - Plant scanner
- `/about` - About page

## 🐛 Troubleshooting

### "Python not found"
- Make sure Python is installed and added to PATH
- Download from https://www.python.org/

### "Port 5000 already in use"
- Another application is using port 5000
- Modify the port in `app.py` line: `app.run(debug=True, host='0.0.0.0', port=5001)`

### Database issues
- Delete `ayushvi.db` file and restart the application

## 📚 Technologies Used

- **Backend** - Flask (Python web framework)
- **Database** - SQLAlchemy ORM with SQLite
- **Frontend** - HTML5, CSS3, Vanilla JavaScript
- **Charts** - Chart.js for data visualization
- **Design** - Modern CSS with gradient backgrounds

## 🚀 Deployment

For production deployment:

1. Set `debug=False` in app.py
2. Use a production WSGI server (Gunicorn)
3. Set up a proper database (PostgreSQL recommended)
4. Configure environment variables securely
5. Use HTTPS with proper SSL certificates

## 📝 Future Enhancements

- [ ] Real plant identification using TensorFlow
- [ ] Integration with Plant.id API
- [ ] Social features (sharing plant photos)
- [ ] Push notifications for watering reminders
- [ ] Plant care calendar
- [ ] Wellness recommendations based on mood trends
- [ ] Multi-language support
- [ ] Dark mode theme

## 💬 Support

For issues, questions, or suggestions:
- Open an issue on the project repository
- Email: hello@ayushvi.com

## 📄 License

This project is open source and available under the MIT License.

## ❤️ Credits

Built with care for plant lovers and wellness enthusiasts everywhere.

---

**Happy plant tracking and mood monitoring! 🌿💚**
