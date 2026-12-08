# 🚀 MindPulse Installation Guide

## Quick Start (All Platforms)

### Option 1: Automated Script (Recommended)

#### For macOS/Linux:
```bash
chmod +x run.sh
./run.sh
```

#### For Windows:
```bash
run.bat
```

The script will automatically:
- ✅ Check Python installation
- ✅ Create virtual environment
- ✅ Install dependencies
- ✅ Start the application

---

## Manual Installation Steps

### Step 1: Prerequisites
- **Python 3.8+** - [Download](https://www.python.org/downloads/)
- **pip** - Usually comes with Python
- **Git** (optional) - For cloning repository

### Step 2: Extract Project
```bash
unzip mindpulse-complete.zip
cd mindpulse-complete
```

### Step 3: Create Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- Flask (Web Framework)
- Flask-SQLAlchemy (Database ORM)
- Flask-Login (User Authentication)
- Flask-Bcrypt (Password Hashing)
- scikit-learn (Machine Learning)
- pandas (Data Processing)
- numpy (Numerical Computing)

### Step 5: Run Application
```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
* Press CTRL+C to quit
```

### Step 6: Access Application
Open your web browser and navigate to:
```
http://localhost:5000
```

---

## Troubleshooting

### ❌ Python Not Found

**Error:** `'python' is not recognized as an internal or external command`

**Solution:**
1. Install Python from [python.org](https://www.python.org/downloads/)
2. Make sure to check "Add Python to PATH" during installation
3. Restart your terminal/command prompt

### ❌ pip install fails

**Error:** `ModuleNotFoundError` or `No module named 'X'`

**Solution:**
```bash
# Upgrade pip
python -m pip install --upgrade pip

# Reinstall requirements
pip install -r requirements.txt
```

### ❌ Port 5000 Already in Use

**Error:** `Address already in use`

**Solution:** Edit `app.py` and change the port:
```python
if __name__ == "__main__":
    app.run(debug=True, port=5001)  # Change 5000 to 5001
```

### ❌ Database Error

**Error:** `database is locked` or similar

**Solution:**
```bash
# Delete the database
rm mindpulse.db

# Restart the application
python app.py
```

### ❌ Virtual Environment Issues

**Solution:**
```bash
# Deactivate current environment
deactivate

# Remove old environment
rm -rf venv  # or rmdir venv on Windows

# Create new environment
python -m venv venv

# Activate and reinstall
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

---

## Post-Installation

### 1. Create Your Account
- Go to http://localhost:5000
- Click "Register"
- Fill in your details
- Click "Register" button

### 2. Login
- Use the credentials you just created
- You'll be redirected to your dashboard

### 3. Take an Assessment
- Click "Assessment"
- Answer the screening questions
- Submit to see your results

---

## System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| Python | 3.8 | 3.10+ |
| RAM | 512 MB | 2 GB |
| Disk Space | 500 MB | 1 GB |
| OS | Windows/Mac/Linux | Windows/Mac/Linux |

---

## Installing Python (If Needed)

### Windows
1. Visit [python.org](https://www.python.org/downloads/windows/)
2. Download Python 3.10 or higher
3. Run the installer
4. ✅ **IMPORTANT:** Check "Add Python to PATH"
5. Click "Install Now"

### macOS
```bash
# Using Homebrew
brew install python3
```

### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

### Linux (Fedora/CentOS)
```bash
sudo dnf install python3 python3-pip
```

---

## Verify Installation

### Check Python
```bash
python --version
# or
python3 --version
```

### Check pip
```bash
pip --version
```

### Test Flask
```bash
python -c "import flask; print(flask.__version__)"
```

---

## First Run Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed (`pip list` shows packages)
- [ ] Application starts without errors
- [ ] Can access http://localhost:5000
- [ ] Can register and login
- [ ] Can submit assessment

---

## Running in Production

### With Gunicorn (Recommended)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### With Apache/Nginx
[See README.md for deployment instructions]

---

## Need Help?

1. Check the **README.md** for detailed documentation
2. Review **SETUP.md** for quick reference
3. Check troubleshooting section above
4. Verify all files are extracted properly
5. Ensure Python version is 3.8+

---

**Version:** 1.0.0  
**Last Updated:** June 2024  
**Status:** ✅ Ready to Deploy

---

**Happy using MindPulse! 🧠💚**
