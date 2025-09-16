from pymongo import MongoClient

# Use the same connection string
uri = "mongodb+srv://nsaivenkat21_db_user:Venkat24@clusters.9fmjqtq.mongodb.net/?retryWrites=true&w=majority&appName=ClusterS"
client = MongoClient(uri)

db = client["nv_groceries"]
users = db["users"]

# 1. CREATE (insert a new user)
new_user = {"name": "Test User", "email": "testuser@example.com"}
users.insert_one(new_user)
print("User inserted!")

# 2. READ (find all users)
print("\nAll users in DB:")
for user in users.find():
    print(user)

# 3. UPDATE (change email of Test User)
users.update_one({"name": "Test User"}, {"$set": {"email": "updated@example.com"}})
print("\nUser updated!")

# 4. DELETE (remove Test User)
users.delete_one({"name": "Test User"})
print("\nUser deleted!")
