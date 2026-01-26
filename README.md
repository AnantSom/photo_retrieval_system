# 📸 Intelligent Event Photo Retrieval System

An AI-powered web application that allows attendees to instantly retrieve photos of themselves from large event galleries using facial recognition.

---

## 🌟 Key Features

- **Dual-Role Access:** Dedicated Admin and User dashboards with session-based authentication.
- **Automated Indexing:** Admin uploads are scanned for faces; biometric encodings are stored in MongoDB for fast matching.
- **Smart Retrieval:** Users automatically see photos containing their face upon login.
- **Interactive UI:** Professional gallery layout with modal previews, mirror-flip webcam capture, and direct download buttons.
- **Privacy-Centric Design:** Images are stored locally; only numerical facial encodings are saved in the database.

---

## 🛠️ Tech Stack

- **Backend:** Flask, Flask-Login, Flask-PyMongo  
- **Database:** MongoDB (NoSQL)  
- **AI / ML:** `face_recognition` (dlib-based), `numpy`  
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)  
- **Security:** `werkzeug` (Bcrypt password hashing)

---

## 🚀 Setup & Installation

### 1. Prerequisites

- **Python 3.8+**
- **MongoDB** (Ensure the service is running on `localhost:27017`)
- **C++ Build Tools** (Required for installing `face_recognition`)

---

### 2. Environment Setup

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME

# Create and activate a virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Activate (Linux / macOS)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
---

## ▶️ 3. Running the Application

```bash
# Navigate to the app directory
cd app

# Run the server
python app.py



📖 Usage Guide

👨‍💼 Admin Flow

Registration: Sign up as an Admin (profile photo optional).

Bulk Upload: Upload event images (.jpg, .png) from the Admin dashboard.

Automated Processing: All detected faces are indexed and stored instantly.

👤 User Flow

Registration: Sign up as a User and upload a clear profile photo (Webcam or File upload).

Instant Gallery: Upon login, your face is compared against the entire event database.

View & Download: Click matched images to preview full-size and download them.



## 📂 Project Structure

```text
├── app/
│   ├── templates/          # HTML files (Signup, Login, Dashboard, etc.)
│   └── app.py              # Main Flask application logic
├── data/
│   └── event_photos/       # Storage for event images (Admin uploads)
├── uploads/                # Storage for user profile photos
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation