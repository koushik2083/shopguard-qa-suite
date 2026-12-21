import requests

BASE_URL = "https://dummyjson.com"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ShopGuardQA/1.0)"}


def test_get_all_products():
    response = requests.get(f"{BASE_URL}/products", headers=HEADERS, timeout=10)
    assert response.status_code == 200
    data = response.json()
    assert "products" in data
    assert isinstance(data["products"], list)
    assert len(data["products"]) > 0
    assert {"id", "title", "price", "category"}.issubset(data["products"][0].keys())


def test_get_single_product():
    response = requests.get(f"{BASE_URL}/products/1", headers=HEADERS, timeout=10)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert isinstance(data["price"], (int, float))


def test_get_nonexistent_product():
    response = requests.get(f"{BASE_URL}/products/999999", headers=HEADERS, timeout=10)
    assert response.status_code == 404


def test_create_product_contract():
    payload = {
        "title": "ShopGuard Test Product",
        "price": 29.99,
        "description": "Automated API contract test item",
        "category": "electronics",
    }
    response = requests.post(
        f"{BASE_URL}/products/add", json=payload, headers=HEADERS, timeout=10
    )
    assert response.status_code in (200, 201)
    data = response.json()
    assert "id" in data
    assert data["title"] == payload["title"]
