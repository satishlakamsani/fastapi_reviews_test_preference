import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_create_and_read_preference(client: AsyncClient):
    response = await client.post("/preferences/", json={"customer_id": 1, "preference": "save"})
    assert response.status_code == 201
    data = response.json()
    assert data["customer_id"] == 1
    assert data["preference"] == "save"
    pref_id = data["id"]

    response = await client.get(f"/preferences/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == pref_id
    assert data["preference"] == "save"

@pytest.mark.asyncio
async def test_update_preference(client: AsyncClient):
    await client.post("/preferences/", json={"customer_id": 2, "preference": "dontsave"})

    response = await client.put("/preferences/2", json={"customer_id": 2, "preference": "rtbf"})
    assert response.status_code == 200
    data = response.json()
    assert data["preference"] == "rtbf"

@pytest.mark.asyncio
async def test_delete_preference(client: AsyncClient):
    await client.post("/preferences/", json={"customer_id": 3, "preference": "save"})

    response = await client.delete("/preferences/3")
    assert response.status_code == 204

    response = await client.get("/preferences/3")
    assert response.status_code == 404
