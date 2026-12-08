# MindPulse AI - Mental Health Assessment Platform

A comprehensive Flask-based mental health assessment application with integrated machine learning models for analyzing student mental health patterns, burnout risk, distraction levels, and overall wellness.

## 📋 Table of Contents
- [Features](#features)
- [Project Structure](#project-structure)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [ML Models](#ml-models)
- [Database](#database)
- [Troubleshooting](#troubleshooting)

## ✨ Features

### Core Features
- **User Authentication**: Secure registration and login with password hashing
- **Mental Health Assessments**: PHQ-9 and GAD-7 screening questionnaires
- **Risk Level Analysis**: Automatic risk assessment based on screening scores
- **Dashboard**: Comprehensive view of user assessments and mental health metrics
- **Assessment History**: Track assessment records over time
- **Personalized Reports**: Generate detailed mental health reports

### ML-Powered Analytics
- **Burnout Detection Model**: Predicts burnout risk based on lifestyle and academic factors
- **Distraction Classification**: Analyzes digital habits and distraction patterns
- **Wellness Assessment**: Evaluates overall wellness metrics
- **Productivity Analysis**: Predicts productivity scores based on multiple factors

### Responsive UI
- Bootstrap 5-based responsive design
- Modern purple and pink color scheme
- Interactive dashboard with charts
- Mobile-friendly interface

## 📁 Project Structure

```
mindpulse-complete/
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── extensions.py               # Flask extensions initialization
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── database/
│   ├── __init__.py
│   ├── database.py            # SQLAlchemy database setup
│   └── mindpulse.db           # SQLite database file
│
├── model/
│   ├── user.py                # User database model
│   ├── assessment.py          # Assessment database model
│   ├── burnout_model.pkl      # Trained burnout ML model
│   ├── productivity_model.pkl  # Trained productivity ML model
│   ├── distraction_classifier.pkl  # Distraction classification model
│   ├── wellness_model.pkl     # Wellness assessment model
│   ├── scaler.pkl             # Feature scaler for ML models
│   ├── metrics.json           # Model performance metrics
│   ├── dataset/               # Training datasets
│   │   ├── student_data.csv
│   │   └── student_mental_health.csv
│   └── [training scripts]     # Model training files
│
├── routes/
│   ├── __init__.py
│   └── auth.py                # Authentication and main routes
│
├── templates/
│   ├── {{ url_for('index') }}             # Landing page
│   ├── {{ url_for('auth.register') }}          # Registration page
│   ├── {{ url_for('auth.login') }}             # Login page
│   ├── {{ url_for('auth.dashboard') }}         # User dashboard
│   ├── {{ url_for('auth.assessment') }}        # Assessment form
│   ├── {{ url_for('auth.history') }}           # Assessment history
│   ├── {{ url_for('auth.report') }}            # Assessment report
│   ├── {{ url_for('auth.profile') }}           # User profile
│   └── base.html              # Base template (if available)
│
├── assets/
│   ├── css/
│   │   └── style.css          # Custom styles
│   └── js/
│       └── main.js            # Frontend JavaScript
│
└── static/                    # Static files (if any)
```

## 🛠 Tech Stack

### Backend
- **Flask** - Web framework
- **Flask-SQLAlchemy** - ORM for database
- **Flask-Login** - User authentication
- **Flask-Bcrypt** - Password hashing
- **SQLite** - Database

### Machine Learning
- **scikit-learn** - ML algorithms
- **pandas** - Data processing
- **numpy** - Numerical computing
- **joblib** - Model serialization

### Frontend
- **Bootstrap 5** - CSS framework
- **HTML5/CSS3** - Markup and styling
- **JavaScript** - Interactive features
- **Chart.js** - Data visualization (if used)

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone/Extract the Project
```bash
cd mindpulse-complete
```

### Step 2: Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Initialize Database
```bash
python
>>> from app import app, db
>>> with app.app_context():
>>>     db.create_all()
>>> exit()
```

Or simply run the app (database will be created automatically):
```bash
python app.py
```

## ⚙️ Configuration

Edit `config.py` to customize settings:

```python
class Config:
    # Flask secret key for session management
    SECRET_KEY = "your-secret-key-here"
    
    # Database URI
    SQLALCHEMY_DATABASE_URI = "sqlite:///mindpulse.db"
    
    # Disable modification tracking
    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

**For production**, use a strong SECRET_KEY and consider using environment variables:

```python
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///mindpulse.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

## 🚀 Running the Application

### Development Mode
```bash
python app.py
```

The application will be available at: `http://localhost:5000`

### Production Mode
```bash
# Install production server
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📖 Usage

### User Registration
1. Navigate to the application homepage
2. Click "Register"
3. Fill in your details:
   - Full Name
   - Email
   - Password (min. 6 characters)
   - Confirm Password
4. Click "Register"
5. Log in with your credentials

### Submitting an Assessment
1. Log in to your account
2. Click "Assessment" in the navigation
3. Answer the screening questions:
   - **PHQ-9**: Depression screening (0-27 points)
   - **GAD-7**: Anxiety screening (0-21 points)
4. Submit the assessment
5. View your risk level and recommendations

### Viewing Dashboard
- **Dashboard**: Overview of all assessments and mental health metrics
- **History**: View all past assessments
- **Report**: Detailed analysis and recommendations
- **Profile**: User account information

### Risk Level Interpretation
- **Low Risk - Healthy**: PHQ-9 < 10 AND GAD-7 < 5
- **Mild Risk**: PHQ-9 10-14 OR GAD-7 5-9
- **Moderate Risk**: PHQ-9 15-19 OR GAD-7 10-14
- **High Risk - Seek Professional Help**: PHQ-9 ≥ 20 OR GAD-7 ≥ 15

## 🔌 API Endpoints

### Authentication Routes
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/register` | Registration page |
| POST | `/register` | Submit registration |
| GET | `/login` | Login page |
| POST | `/login` | Submit login |
| GET | `/logout` | Logout user |

### Dashboard Routes
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/dashboard` | User dashboard |
| GET | `/assessment` | Assessment form |
| POST | `/assessment` | Submit assessment |
| GET | `/profile` | User profile |
| GET | `/history` | Assessment history |
| GET | `/report` | Assessment report |

### API Routes
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/assessment-data` | Get assessment data (JSON) |

## 🤖 ML Models

### Trained Models Included
1. **burnout_model.pkl** - Predicts burnout risk
2. **productivity_model.pkl** - Predicts productivity score
3. **distraction_classifier.pkl** - Classifies distraction level
4. **wellness_model.pkl** - Assesses wellness score
5. **scaler.pkl** - Feature scaling for model inputs

### Model Features
- Trained on student mental health datasets
- Includes feature scaling and normalization
- Performance metrics saved in `metrics.json`

### Retrain Models
The project includes training scripts in the `model/` directory:
- `train_model.py` - Train productivity model
- `train_burnout.py` - Train burnout detection
- `train_distraction.py` - Train distraction classifier
- `train_wellnessmodel.py` - Train wellness model

To retrain:
```bash
cd model
python train_model.py
```

## 🗄️ Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    fullname VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Assessments Table
```sql
CREATE TABLE assessments (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    phq9_score INTEGER NOT NULL,
    gad7_score INTEGER NOT NULL,
    risk_level VARCHAR(50) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

## 🔍 Troubleshooting

### Issue: ModuleNotFoundError
**Solution**: Ensure all dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: Database locked error
**Solution**: Delete the database and reinitialize
```bash
rm mindpulse.db
python app.py
```

### Issue: Port 5000 already in use
**Solution**: Change the port in `app.py`
```python
app.run(debug=True, port=5001)
```

### Issue: ML models not loading
**Solution**: Ensure model files are in the `model/` directory
```bash
ls -la model/*.pkl
```

### Issue: Blank templates or CSS not loading
**Solution**: Verify the `templates/` and `assets/` directories exist and files are present

## 📝 Default Test Credentials
After first run, you can test with:
- Email: `test@example.com`
- Password: `test123`

(Create an account through the registration page first)

## 🔐 Security Recommendations

1. **Change SECRET_KEY in production**
   ```python
   SECRET_KEY = "generate-a-random-string"
   ```

2. **Use environment variables**
   ```bash
   export SECRET_KEY="your-secret-key"
   export DATABASE_URL="your-database-url"
   ```

3. **Enable HTTPS** in production

4. **Set secure cookies**
   ```python
   SESSION_COOKIE_SECURE = True
   SESSION_COOKIE_HTTPONLY = True
   ```

5. **Regular backups** of your database

## 📄 License
[Specify your license here]

## 👥 Contributing
[Contribution guidelines here]

## 📧 Support
For issues or questions, please contact [support email]

## 🙏 Acknowledgments
- Built with Flask and scikit-learn
- Bootstrap 5 for responsive design
- Dataset from student mental health research

---

**Version**: 1.0.0  
**Last Updated**: June 2024  
**Status**: Production Ready ✅
