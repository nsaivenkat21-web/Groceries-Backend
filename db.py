from pymongo import MongoClient

# Replace with your actual MongoDB connection string
MONGO_URI = "mongodb+srv://nsaivenkat21_db_user:Venkat24@clusters.9fmjqtq.mongodb.net/?retryWrites=true&w=majority&appName=ClusterS"

client = MongoClient(MONGO_URI)
db = client["ecommerce_db"]   # database name
