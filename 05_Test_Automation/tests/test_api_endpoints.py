import pytest
import uuid

def test_api_root(client):
    res = client.get("/")
    assert res.status_code == 200
    assert "ParkSmart API running" in res.get_json()["status"]

def test_get_slots(client):
    res = client.get("/api/slots")
    assert res.status_code == 200
    data = res.get_json()
    assert len(data) == 100

def test_filter_slots_by_category(client):
    res = client.get("/api/slots?type=EV")
    assert res.status_code == 200
    data = res.get_json()
    assert len(data) == 15
    assert all(s["category"] == "EV" for s in data)

def test_create_booking_missing_fields(client):
    res = client.post("/api/bookings", json={"slot_id": "2W-001"})
    assert res.status_code == 400
    assert "Missing required fields" in res.get_json()["error"]

def test_admin_login_success(client):
    res = client.post("/api/admin/login", json={"password": "admin123"})
    assert res.status_code == 200
    assert res.get_json()["success"] is True
    assert "token" in res.get_json()

def test_admin_login_invalid(client):
    res = client.post("/api/admin/login", json={"password": "wrong_password"})
    assert res.status_code == 401
    assert "Invalid password" in res.get_json()["error"]

def test_admin_analytics_unauthorized(client):
    res = client.get("/api/admin/analytics")
    assert res.status_code == 401

def test_admin_analytics_authorized(client, admin_headers):
    res = client.get("/api/admin/analytics", headers=admin_headers)
    assert res.status_code == 200
    data = res.get_json()
    assert "occupancy_rate" in data
    assert "today_revenue" in data
    assert "today_sessions" in data

def test_predict_today(client):
    res = client.get("/api/predict/today")
    assert res.status_code == 200
    data = res.get_json()
    assert "predictions" in data
    assert "peak_hours" in data
