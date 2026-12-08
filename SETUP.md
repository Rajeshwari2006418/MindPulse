# MindPulse - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### 1. Extract and Navigate
```bash
unzip mindpulse-complete.zip
cd mindpulse-complete
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Application
```bash
python app.py
```

### 5. Access Application
Open your browser and go to: **http://localhost:5000**

---

## 📝 First Steps

1. **Register a New Account**
   - Click "Register" on the homepage
   - Fill in your details
   - Submit the form

2. **Log In**
   - Use your registered email and password
   - You'll be redirected to the dashboard

3. **Complete an Assessment**
   - Click "Assessment" in the navigation
   - Answer the mental health questions (PHQ-9 & GAD-7)
   - Submit to see your risk level

4. **View Results**
   - Go to Dashboard to see your scores
   - Check History for past assessments
   - View Report for detailed analysis

---

## 🛠️ Project Structure

- **app.py** - Main application file
- **config.py** - Configuration settings
- **routes/auth.py** - User routes and logic
- **templates/** - HTML pages
- **model/** - ML models and datasets
- **database/** - Database setup
- **requirements.txt** - Dependencies

---

## ⚙️ Troubleshooting

**Port Already in Use?**
```bash
# Edit app.py and change port
app.run(debug=True, port=5001)
```

**Install Dependencies Issue?**
```bash
# Upgrade pip first
pip install --upgrade pip
pip install -r requirements.txt
```

**Database Error?**
```bash
# Delete database and restart
rm mindpulse.db
python app.py
```

---

## 📚 Learn More
See **README.md** for detailed documentation.

---

## 🎯 Features Overview

✅ User Authentication  
✅ Mental Health Assessments  
✅ Risk Level Analysis  
✅ Assessment History  
✅ ML-Powered Insights  
✅ Responsive Design  

---

**Happy using MindPulse! 🧠💚**
