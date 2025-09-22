from fastapi.testclient import TestClient
from src.main import api   

client = TestClient(api)

# Test home 
def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Message": "Welcome to the Ticket Booking System"}

# Test POST
def test_create_ticket():
    response = client.post("/ticket", json={
        "id": 1,
        "flight_name": "Biman Bangladesh Airlines",
        "flight_date": "2025-09-22",
        "flight_time": "15:45",
        "destination": "New Delhi"
    })
    assert response.status_code == 200
    assert response.json()["flight_name"] == "Biman Bangladesh Airlines"

# Test GET all
def test_get_tickets():
    response = client.get("/ticket")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0

# Test PUT
def test_update_ticket():
    response = client.put("/ticket/1", json={
        "id": 1,
        "flight_name": "Novo Air",
        "flight_date": "2025-09-23",
        "flight_time": "17:30",
        "destination": "Sylhet"
    })
    assert response.status_code == 200
    assert response.json()["flight_name"] == "Novo Air"

# Test DELETE
def test_delete_ticket():
    response = client.delete("/ticket/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "flight_name": "Novo Air",
        "flight_date": "2025-09-23",
        "flight_time": "17:30",
        "destination": "Sylhet"
    }

