# 📸 Intelligent Event Photo Retrieval System

An AI-powered web application that helps event attendees retrieve photos containing their face from an event gallery using facial recognition.

## Features

- **Dual-role access:** Separate Admin and User dashboards with session-based authentication.
- **Automated indexing:** Admin uploads are scanned for faces; biometric encodings are stored in MongoDB for matching.
- **Photo retrieval:** Users can view photos matched to their profile.
- **Interactive gallery:** Modal previews, webcam capture, and download controls.
- **Image and encoding storage:** The existing project documentation describes images as stored locally and numerical facial encodings as stored in the database.

## Tech stack

- **Backend:** Flask, Flask-Login, Flask-PyMongo
- **Database:** MongoDB
- **AI / ML:** `face_recognition` (dlib-based), NumPy
- **Frontend:** HTML, CSS, JavaScript
- **Password hashing:** Werkzeug

## Setup and installation

### Prerequisites

- Python 3.8 or later
- MongoDB running locally at `localhost:27017` (the connection address currently used by the application)
- C++ build tools required by the `face_recognition` dependency

### 1. Clone the repository

```bash
git clone https://github.com/AnantSom/photo_retrieval_system.git
cd photo_retrieval_system
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the application

The Flask application entry point is in the `app/` directory:

```bash
cd app
python app.py
```

## Usage overview

### Admin

1. Register or sign in with an Admin account.
2. Upload event images through the Admin dashboard.
3. Allow the application to process and index the uploaded images.

### User

1. Register or sign in with a User account.
2. Provide a profile photo using the webcam or file upload flow.
3. View, preview, and download the matched event photos.

## Repository structure

```text
.
├── app/
│   ├── templates/
│   ├── app.py
│   └── cleanup.py
├── requirements.txt
├── reset_db.py
└── README.md
```

## Privacy note

This project processes face data to match users with event photos. Before using it with real attendees, obtain appropriate consent, restrict access to uploaded images and stored biometric data, and define a clear retention and deletion process. The README does not constitute a security or privacy audit of the implementation.
