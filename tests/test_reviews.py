import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_create_and_read_reviews(client: AsyncClient):
    review_payload = {
        "customer_id": 1,
        "review": "Great service",
        "liked": True,
        "rating": 5
    }
    response = await client.post("/reviews/", json=review_payload)
    assert response.status_code == 201
    data = response.json()
    assert data["customer_id"] == 1
    assert data["liked"] is True
    review_id = data["id"]

    response = await client.get(f"/reviews/1")
    assert response.status_code == 200
    reviews = response.json()
    assert any(r["id"] == review_id for r in reviews)

@pytest.mark.asyncio
async def test_update_review(client: AsyncClient):
    response = await client.post("/reviews/", json={"customer_id": 2, "review": "Okay", "liked": False, "rating": 2})
    data = response.json()
    review_id = data["id"]

    update_payload = {"customer_id": 2, "review": "Good now", "liked": True, "rating": 4}
    response = await client.put(f"/reviews/{review_id}", json=update_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["review"] == "Good now"
    assert data["liked"] is True

@pytest.mark.asyncio
async def test_delete_review(client: AsyncClient):
    response = await client.post("/reviews/", json={"customer_id": 3, "review": "Bad", "liked": False, "rating": 1})
    data = response.json()
    review_id = data["id"]

    response = await client.delete(f"/reviews/{review_id}")
    assert response.status_code == 204

    response = await client.get(f"/reviews/3")
    reviews = response.json()
    assert all(r["id"] != review_id for r in reviews)
