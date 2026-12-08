from flask import Flask, render_template, flash
from config import Config
from database.database import db
from flask_login import LoginManager, current_user
from flask_bcrypt import Bcrypt
from flask import redirect, url_for
from model.user import User
from routes.auth import auth

import joblib

# --------------------------------------------------
# Create Flask App
# --------------------------------------------------
app = Flask(__name__)
app.config.from_object(Config)
bcrypt = Bcrypt(app)
# --------------------------------------------------
# Initialize Extensions
# --------------------------------------------------
db.init_app(app)

bcrypt = Bcrypt(app)
app.bcrypt = bcrypt
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.init_app(app)

# --------------------------------------------------
# User Loader
# --------------------------------------------------
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# --------------------------------------------------
# Register Blueprints
# --------------------------------------------------
app.register_blueprint(auth)


# --------------------------------------------------
# Load Machine Learning Models
# --------------------------------------------------
try:
    productivity_model = joblib.load("model/productivity_model.pkl")
    burnout_model = joblib.load("model/burnout_model.pkl")
    distraction_classifier = joblib.load("model/distraction_classifier.pkl")
    wellness_model = joblib.load("model/wellness_model.pkl")
    scaler = joblib.load("model/scaler.pkl")

    print("ML models loaded successfully.")

except Exception as e:
    print(f"Warning: Could not load ML models: {e}")

    productivity_model = None
    burnout_model = None
    distraction_classifier = None
    wellness_model = None
    scaler = None


# --------------------------------------------------
# Routes
# --------------------------------------------------
@app.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("auth.dashboard"))
    return redirect(url_for("auth.register"))


# --------------------------------------------------
# Create Database
# --------------------------------------------------
with app.app_context():
    db.create_all()


# --------------------------------------------------
# Error Handlers
# --------------------------------------------------
@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_server_error(error):
    flash("An unexpected error occurred.", "danger")
    return render_template("500.html"), 500


# --------------------------------------------------
# Run Application
# --------------------------------------------------
if __name__ == "__main__":
    print("MindPulse application is running...")
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
