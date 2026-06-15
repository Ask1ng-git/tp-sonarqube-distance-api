import pytest

from app import app, distances


@pytest.fixture
def client():
    app.config["TESTING"] = True
    distances.clear()

    with app.test_client() as client:
        yield client


def test_api_root_returns_empty_json(client):
    response = client.get("/api")

    assert response.status_code == 200
    assert response.get_json() == {}


def test_distances_initially_empty(client):
    response = client.get("/api/distances")

    assert response.status_code == 200
    assert response.get_json() == []


def test_api_distance_calculates_distance(client):
    response = client.post(
        "/api/distance",
        json={
            "start_point": "0,0",
            "end_point": "3,4"
        }
    )

    assert response.status_code == 200

    data = response.get_json()
    assert data["result_distance"] == 5.0
    assert data["start_point"] == [0, 0]
    assert data["end_point"] == [3, 4]


def test_html_post_calculates_distance(client):
    response = client.post(
        "/",
        data={
            "apoint": "3,4",
            "bpoint": "0,0"
        }
    )

    assert response.status_code == 200
    assert b"5.0" in response.data
    assert len(distances) == 1

def test_home_page_get(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Distance" in response.data
    assert b"Votre resultat" in response.data