"""Integration tests for the FastAPI endpoints."""
import pytest
from httpx import AsyncClient
from api.main import app


@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(app=app, base_url="http://test") as client:
        r = await client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_predict_returns_structure():
    payload = {
        "product_id": "prod-001",
        "title": "Floral Summer Dress",
        "description": "Vibrant, elegant, perfect for summer evenings.",
        "marketing_image_url": "https://example.com/img.jpg",
        "review_texts": ["Looks nothing like the photo", "Color was way off"],
        "review_image_urls": [],
        "price": 49.99,
        "avg_rating": 2.9,
        "review_count": 312,
        "category": "summer dresses",
    }
    async with AsyncClient(app=app, base_url="http://test") as client:
        r = await client.post("/predict/", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert "predicted_return_rate" in data
    assert "risk_tier" in data
    assert data["risk_tier"] in ("low", "medium", "high")
