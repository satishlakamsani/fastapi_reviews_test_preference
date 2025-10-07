import pytest
from unittest.mock import AsyncMock, MagicMock
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.fixture
def mock_db_session(mocker):
    # Patch the get_session dependency to return an async mock session
    mock_session = mocker.patch("app.routes.database.get_session")
    mock_session.return_value.__aenter__.return_value = AsyncMock()
    return mock_session.return_value.__aenter__.return_value

def make_mock_result_single(obj):
    mock_result = MagicMock()
    mock_scalars = MagicMock()
    mock_scalars.first.return_value = obj
    mock_result.scalars.return_value = mock_scalars
    return mock_result

def make_mock_result_multiple(objs):
    mock_result = MagicMock()
    mock_scalars = MagicMock()
    mock_scalars.all.return_value = objs
    mock_result.scalars.return_value = mock_scalars
    return mock_result



def test_get_preference_found(mock_db_session):
    # Mock an ORM-like object with required attributes
    pref = MagicMock()
    pref.customer_id = 2
    pref.preference = "dontsave"
    mock_db_session.execute.return_value = make_mock_result_single(pref)

    response = client.get("/preferences/2")
    assert response.status_code == 200
    data = response.json()
    assert data["customer_id"] == 2
    assert data["preference"] == "dontsave"

def test_create_review(mock_db_session):
    mock_db_session.add = AsyncMock()
    mock_db_session.commit = AsyncMock()
    mock_db_session.refresh = AsyncMock()

    response = client.post("/reviews/", json={
        "customer_id": 10,
        "review": "Good",
        "liked": True,
        "rating": 5
    })
    # Test that creating a review returns 201 Created
    assert response.status_code == 201

