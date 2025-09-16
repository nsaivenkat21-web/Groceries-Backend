import requests

BASE_URL = "http://127.0.0.1:5000"

# Step 1: Add a product
new_product = {
    "name": "Carrot",
    "price": 20,
    "category": "Vegetables"
}
response = requests.post(f"{BASE_URL}/add_product", json=new_product)
print("POST /add_product:", response.status_code, response.json())

# Capture the inserted product ID
product_id = None
if response.status_code == 201:
    product_id = response.json()["product"]["_id"]

# Step 2: Get all products
response = requests.get(f"{BASE_URL}/products")
print("GET /products:", response.status_code, response.json())

# Step 3: Update the product (only if added successfully)
if product_id:
    update_data = {"price": 25}
    response = requests.put(f"{BASE_URL}/update_product/{product_id}", json=update_data)
    print("PUT /update_product:", response.status_code, response.json())

# Step 4: Delete the product (only if added successfully)
if product_id:
    response = requests.delete(f"{BASE_URL}/delete_product/{product_id}")
    print("DELETE /delete_product:", response.status_code, response.json())
