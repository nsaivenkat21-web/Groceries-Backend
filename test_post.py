import requests

BASE_URL = "http://127.0.0.1:5000"

# ✅ Add product
product_data = {
    "name": "Orange",
    "price": 30,
    "category": "Fruits"
}

response = requests.post(f"{BASE_URL}/add_product", json=product_data)

try:
    print("POST /add_product response:", response.status_code, response.json())
except Exception:
    print("POST /add_product response:", response.status_code, response.text)

# ✅ Get all products
response = requests.get(f"{BASE_URL}/products")

try:
    print("GET /products response:", response.status_code, response.json())
except Exception:
    print("GET /products response:", response.status_code, response.text)
