from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_pymongo import PyMongo
from flask_bcrypt import Bcrypt
from datetime import datetime
import pickle
import re

app = Flask(__name__)
app.secret_key = "truthengine_secure_key_2026" # Permanent key for sessions

# 1. DATABASE & SECURITY CONFIGURATION
app.config["MONGO_URI"] = "mongodb://localhost:27017/TruthEngineDB"
mongo = PyMongo(app)
bcrypt = Bcrypt(app)

# 2. CORE MODEL LOADING
try:
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
    with open("vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)
    print("🚀 Neural Engine & MongoDB Online")
except Exception as e:
    print(f"⚠️ Init Error: {e}")

def forensic_clean(text):
    text = str(text).lower()
    text = re.sub(r'^.*?reuters\s*-\s*', '', text) # Removes dataset bias
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'[^\w\s]', '', text)
    return text.strip()

# --- AUTHENTICATION ROUTES ---

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        
        if mongo.db.users.find_one({"email": email}):
            return render_template("signup.html", error="User already exists!")

        hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
        mongo.db.users.insert_one({
            "email": email, 
            "password": hashed_pw,
            "joined": datetime.now()
        })
        return redirect(url_for('login'))
    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        
        user = mongo.db.users.find_one({"email": email})
        if user and bcrypt.check_password_hash(user['password'], password):
            session['user_email'] = user['email']
            return redirect(url_for('home'))
        else:
            # Prevents the white screen by re-rendering the login page with an error
            error = "Invalid Credentials. Please sign up if you are new."
            
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('login'))

# --- MAIN APP ROUTE ---

@app.route("/", methods=["GET", "POST"])
def home():
    if 'user_email' not in session:
        return redirect(url_for('login'))

    # Fetch history for the logged-in user only
    history = list(mongo.db.history.find({"user": session['user_email']}).sort("timestamp", -1).limit(5))

    if request.method == "POST":
        raw_text = request.form.get("news_text", "").strip()
        
        if not raw_text or len(raw_text.split()) < 3:
            return render_template("index.html", error="Insufficient text.", history=history)

        cleaned = forensic_clean(raw_text)
        vec_input = vectorizer.transform([cleaned])
        probs = model.predict_proba(vec_input)[0]
        prediction = model.predict(vec_input)[0]
        confidence = round(max(probs) * 100, 2)
        
        result_label = "VERIFIED REAL" if prediction == 1 else "POTENTIAL MISINFORMATION"
        theme = "real-theme" if prediction == 1 else "fake-theme"

        # Save result to MongoDB
        mongo.db.history.insert_one({
            "user": session['user_email'],
            "snippet": raw_text[:75] + "...",
            "result": result_label,
            "confidence": confidence,
            "timestamp": datetime.now()
        })
        
        history = list(mongo.db.history.find({"user": session['user_email']}).sort("timestamp", -1).limit(5))

        return render_template("index.html", result=result_label, confidence=confidence, history=history, css_class=theme)

    return render_template("index.html", history=history)

if __name__ == "__main__":
    app.run(debug=True)