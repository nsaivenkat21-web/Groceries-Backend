from db import db   # use the same db connection

# Get the collection
users = db["users"]

# --- Update ---
update_result = users.update_one(
    {"name": "Sai Venkat"},   # find condition
    {"$set": {"email": "venkat24@example.com"}}  # what to update
)
print("Matched:", update_result.matched_count)
print("Modified:", update_result.modified_count)

# Fetch updated user
updated_user = users.find_one({"name": "Sai Venkat"})
print("Updated User:", updated_user)

# --- Delete ---
delete_result = users.delete_one({"name": "Sai Venkat"})
print("Deleted Count:", delete_result.deleted_count)

# Try to fetch again (should return None)
deleted_user = users.find_one({"name": "Sai Venkat"})
print("After Delete:", deleted_user)
