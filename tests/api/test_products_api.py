import requests

BASE_URL = "https://fakestoreapi.com"


def test_get_all_products():
    response = requests.get(f"{BASE_URL}/products", timeout=10)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert {"id", "title", "price", "category"}.issubset(data[0].keys())


def test_get_single_product():
    response = requests.get(f"{BASE_URL}/products/1", timeout=10)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert isinstance(data["price"], (int, float))


def test_get_nonexistent_product():
    response = requests.get(f"{BASE_URL}/products/999999", timeout=10)
    assert response.status_code == 200
    # FakeStoreAPI returns empty body / None for unknown IDs
    assert response.text == "" or response.json() is None


def test_create_product_contract():
    payload = {
        "title": "ShopGuard Test Product",
        "price": 29.99,
        "description": "Automated API contract test item",
        "category": "electronics",
    }
    response = requests.post(f"{BASE_URL}/products", json=payload, timeout=10)
    assert response.status_code in (200, 201)
    data = response.json()
    assert "id" in data
    assert data["title"] == payload["title"]