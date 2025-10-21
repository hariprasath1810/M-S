from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/recommendations?store_id=123&sku_id=abc")
    assert response.status_code == 200
    assert response.json() == [
        {
            "sku_id": "abc",
            "store_id": "123",
            "recommended_price": 10.99,
            "reasoning": "Placeholder reasoning.",
            "confidence": 0.95,
        }
    ]
