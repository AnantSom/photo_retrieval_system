from pymongo import MongoClient

# Connect to your local MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client.event_photo_db

# Delete all users
result_users = db.users.delete_many({})
print(f"Deleted {result_users.deleted_count} users.")

# Optional: Delete all event photos from database as well
# result_photos = db.event_photos.delete_many({})
# print(f"Deleted {result_photos.deleted_count} event photo records.")

print("Database cleared successfully!")