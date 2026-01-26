import os
import uuid
import base64
import numpy as np
import face_recognition
from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
from flask_pymongo import PyMongo
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "secret_key_123"

# --- PATHS (Matches your folder structure) ---
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
EVENT_PHOTOS_DIR = os.path.join(BASE_DIR, "data", "event_photos")
USER_UPLOADS_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(EVENT_PHOTOS_DIR, exist_ok=True)
os.makedirs(USER_UPLOADS_DIR, exist_ok=True)

# --- DATABASE & AUTH ---
app.config["MONGO_URI"] = "mongodb://localhost:27017/event_photo_db"
mongo = PyMongo(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

class User(UserMixin):
    def __init__(self, user_data):
        self.id = str(user_data['_id'])
        self.username = user_data['username']
        self.role = user_data['role']
        self.encoding = user_data.get('encoding', [])

@login_manager.user_loader
def load_user(user_id):
    from bson.objectid import ObjectId
    u = mongo.db.users.find_one({"_id": ObjectId(user_id)})
    return User(u) if u else None

# --- ROUTES ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = request.form.get('role', 'user')
        file = request.files.get('image')
        webcam_data = request.form.get('webcam_image')

        if mongo.db.users.find_one({"username": username}):
            flash("Error: Username already exists!")
            return redirect(url_for('signup'))

        user_encoding = []
        has_photo = (file and file.filename != '') or (webcam_data and len(webcam_data) > 10)
        
        # ADMIN LOGIC: Photo is optional. USER LOGIC: Photo is mandatory.
        if has_photo:
            filename = f"{username}_{uuid.uuid4().hex}.jpg"
            filepath = os.path.join(USER_UPLOADS_DIR, filename)
            if file and file.filename != '':
                file.save(filepath)
            else:
                data = base64.b64decode(webcam_data.split(",")[1])
                with open(filepath, "wb") as f: f.write(data)
            
            img = face_recognition.load_image_file(filepath)
            encs = face_recognition.face_encodings(img)
            if encs:
                user_encoding = encs[0].tolist()
            elif role == 'user':
                flash("Error: No face detected in photo! Users must provide a clear face photo.")
                return redirect(url_for('signup'))
        elif role == 'user':
            flash("Error: Profile photo is required for Users!")
            return redirect(url_for('signup'))

        mongo.db.users.insert_one({
            "username": username,
            "password": generate_password_hash(password),
            "role": role,
            "encoding": user_encoding
        })
        flash("Success: Account created! Please log in.")
        return redirect(url_for('login'))
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = mongo.db.users.find_one({"username": request.form.get('username')})
        if user and check_password_hash(user['password'], request.form.get('password')):
            login_user(User(user))
            return redirect(url_for('dashboard'))
        flash("Error: Invalid Username or Password")
    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    all_photos = list(mongo.db.event_photos.find())
    matched = []
    # Only try to match faces if user actually has an encoding (Admins might not)
    if current_user.role == 'user' and current_user.encoding:
        u_enc = np.array(current_user.encoding)
        for p in all_photos:
            p_encs = [np.array(e) for e in p.get('encodings', [])]
            if any(face_recognition.compare_faces(p_encs, u_enc, tolerance=0.55)):
                matched.append(p['filename'])
    return render_template('dashboard.html', matched=matched, all_photos=all_photos)

@app.route('/admin/upload', methods=['POST'])
@login_required
def admin_upload():
    if current_user.role != 'admin': return redirect(url_for('dashboard'))
    files = request.files.getlist('event_images')
    for f in files:
        if f:
            fname = f"{uuid.uuid4().hex}_{f.filename}"
            path = os.path.join(EVENT_PHOTOS_DIR, fname)
            f.save(path)
            img = face_recognition.load_image_file(path)
            encs = [e.tolist() for e in face_recognition.face_encodings(img)]
            mongo.db.event_photos.insert_one({"filename": fname, "encodings": encs})
    flash("Success: Photos uploaded and indexed!")
    return redirect(url_for('dashboard'))

@app.route('/event_photos/<filename>')
def serve_photo(filename):
    return send_from_directory(EVENT_PHOTOS_DIR, filename)

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))

if __name__ == "__main__":
    app.run(debug=True)