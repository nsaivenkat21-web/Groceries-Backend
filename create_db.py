from pymongo import MongoClient

uri = uri = "mongodb+srv://nsaivenkat21_db_user:Venkat24@clusters.9fmjqtq.mongodb.net/?retryWrites=true&w=majority&appName=ClusterS"

client = MongoClient(uri)

# Create (or switch to) database
db = client["nv_groceries"]

# Create collections
users = db["users"]
stores = db["stores"]
items = db["items"]
orders = db["orders"]

# Insert a sample user
users.insert_one({"name": "Sai Venkat", "email": "sai@example.com"})

print("Database and collections created successfully!")
