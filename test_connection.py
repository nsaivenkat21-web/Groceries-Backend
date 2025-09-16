from pymongo import MongoClient

# Paste your connection string here
uri = "mongodb+srv://nsaivenkat21_db_user:Venkat24@clusters.9fmjqtq.mongodb.net/?retryWrites=true&w=majority&appName=ClusterS"

# Create a client
client = MongoClient(uri)

# Test connection
try:
    client.admin.command('ping')
    print("✅ Successfully connected to MongoDB!")
except Exception as e:
    print("❌ Connection failed:", e)
