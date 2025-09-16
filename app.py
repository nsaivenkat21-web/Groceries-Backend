from flask import Flask, request, jsonify
from pymongo import MongoClient
from bson import ObjectId

app = Flask(__name__)

# MongoDB connection
uri = "mongodb+srv://nsaivenkat21_db_user:Venkat24@clusters.9fmjqtq.mongodb.net/?retryWrites=true&w=majority&appName=ClusterS"
client = MongoClient(uri)
db = client["nv_groceries"]
products_collection = db["products"]

# Home route
@app.route('/')
def home():
    return "Welcome to NV Groceries API!"

# Get all products
@app.route('/products', methods=['GET'])
def get_products():
    products = list(products_collection.find())
    for product in products:
        product["_id"] = str(product["_id"])  # convert ObjectId to string
    return jsonify(products), 200

# Add a product
@app.route('/add_product', methods=['POST'])
def add_product():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    # Prevent duplicate product names
    existing = products_collection.find_one({"name": data["name"]})
    if existing:
        return jsonify({"error": "Product already exists!"}), 400

    result = products_collection.insert_one(data)
    data["_id"] = str(result.inserted_id)
    return jsonify({
        "message": "Product added successfully!",
        "product": data
    }), 201

# Update a product by ID
@app.route('/update_product/<product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    result = products_collection.update_one(
        {"_id": ObjectId(product_id)},
        {"$set": data}
    )

    if result.matched_count == 0:
        return jsonify({"error": "Product not found"}), 404

    return jsonify({"message": "Product updated successfully!"}), 200

# Delete a product by ID
@app.route('/delete_product/<product_id>', methods=['DELETE'])
def delete_product(product_id):
    result = products_collection.delete_one({"_id": ObjectId(product_id)})

    if result.deleted_count == 0:
        return jsonify({"error": "Product not found"}), 404

    return jsonify({"message": "Product deleted successfully!"}), 200


if __name__ == '__main__':
    app.run(debug=True)
