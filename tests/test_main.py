from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)



def test_get_preference():
    # Create first
    client.post("/preferences/", json={"customer_id": 2, "preference": "dontsave"})
    # Now retrieve
    response = client.get("/preferences/2")
    assert response.status_code == 200
    data = response.json()
    assert data["customer_id"] == 2
    assert data["preference"] == "dontsave"

def test_update_preference():
    client.post("/preferences/", json={"customer_id": 3, "preference": "save"})
    response = client.put("/preferences/3", json={"customer_id": 3, "preference": "rtbf"})
    assert response.status_code == 200
    assert response.json()["preference"] == "rtbf"

def test_delete_preference():
    client.post("/preferences/", json={"customer_id": 4, "preference": "save"})
    response = client.delete("/preferences/4")
    assert response.status_code == 204
    # Confirm deletion
    response = client.get("/preferences/4")
    assert response.status_code == 404

def test_create_review():
    response = client.post("/reviews/", json={
        "customer_id": 1,
        "review": "Great!",
        "liked": True,
        "rating": 5
    })
    assert response.status_code == 201
    data = response.json()
    assert data["customer_id"] == 1
    assert data["review"] == "Great!"
    assert data["liked"] is True
    assert data["rating"] == 5

def test_get_reviews():
    client.post("/reviews/", json={"customer_id": 2, "review": "OK", "liked": True, "rating": 3})
    response = client.get("/reviews/2")
    assert response.status_code == 200
    reviews = response.json()
    assert any(r["customer_id"] == 2 for r in reviews)

def test_update_review():
    client.post("/reviews/", json={"customer_id": 3, "review": "Bad", "liked": False, "rating": 1})
    review_id = client.get("/reviews/3").json()[0]["id"]
    response = client.put(f"/reviews/{review_id}", json={
        "customer_id": 3,
        "review": "Good",
        "liked": True,
        "rating": 4
    })
    assert response.status_code == 200
    assert response.json()["review"] == "Good"

def test_delete_review():
    client.post("/reviews/", json={"customer_id": 4, "review": "Test", "liked": True, "rating": 4})
    reviews = client.get("/reviews/4").json()
    review_id = reviews[0]["id"]
    response = client.delete(f"/reviews/{review_id}")
    assert response.status_code == 204
    # Confirm deletion
    response = client.get("/reviews/4")
    assert response.status_code == 200
    assert review_id not in [r["id"] for r in response.json()]
