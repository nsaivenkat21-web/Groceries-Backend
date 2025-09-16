from pymongo import MongoClient

# Connection string MUST be inside quotes
uri = "mongodb+srv://nsaivenkat21_db_user:Venkat24@clusters.9fmjqtq.mongodb.net/?retryWrites=true&w=majority&appName=ClusterS"

# Connect to MongoDB Atlas
client = MongoClient(uri)

# Select database
db = client["nv_groceries"]

# Create collections
users = db["users"]
products = db["products"]
orders = db["orders"]

# Insert test user
users.insert_one({
    "name": "Sai Venkat",
    "email": "sai@example.com"
})

print("Schema setup done and sample data inserted.")

products = db["products"]

products.insert_many([
    {"name": "Apple", "price": 50, "category": "Fruits"},
    {"name": "Banana", "price": 20, "category": "Fruits"},
    {"name": "Milk", "price": 60, "category": "Dairy"},
    {"name": "Bread", "price": 40, "category": "Bakery"}
])

print("Sample products inserted!")
