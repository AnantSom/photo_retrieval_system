# scripts/sync_to_mongo.py
import face_recognition
import os
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client.event_db
EVENT_DIR = "../data/event_photos"

for filename in os.listdir(EVENT_DIR):
    if filename.endswith(('.jpg', '.png', '.jpeg')):
        # Check if already in DB
        if db.event_photos.find_one({"filename": filename}): continue
        
        print(f"Processing {filename}...")
        img = face_recognition.load_image_file(os.path.join(EVENT_DIR, filename))
        encs = [e.tolist() for e in face_recognition.face_encodings(img)]
        db.event_photos.insert_one({"filename": filename, "encodings": encs})