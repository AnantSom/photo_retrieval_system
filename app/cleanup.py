import os
import shutil
from pymongo import MongoClient

# 1. Connect to MongoDB and wipe the collections
client = MongoClient("mongodb://localhost:27017/")
db = client.event_photo_db

db.users.delete_many({})
db.event_photos.delete_many({})
print("✅ MongoDB collections 'users' and 'event_photos' cleared.")

# 2. Define folders to clear (adjust paths to match your project)
# Since cleanup.py is in 'app/', we go up one level to find the folders
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
folders_to_clear = [
    os.path.join(BASE_DIR, "uploads"),
    os.path.join(BASE_DIR, "data", "event_photos")
]

for folder in folders_to_clear:
    if os.path.exists(folder):
        for filename in os.listdir(folder):
            file_path = os.path.join(folder, filename)
            try:
                if os.path.isfile(file_path):
                    os.unlink(file_path)
                    print(f"🗑️ Deleted file: {filename}")
            except Exception as e:
                print(f"❌ Error deleting {filename}: {e}")

print("✅ Physical photo folders cleared.")