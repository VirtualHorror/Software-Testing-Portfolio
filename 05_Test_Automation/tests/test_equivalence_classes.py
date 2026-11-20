import pytest
from app.config import SlotCategory, BookingStatus, SlotStatus

def test_equivalence_class_valid_categories():
    """ECT Test 1: Valid Equivalence Class (VEC) for Vehicle Categories."""
    valid_categories = ["2W", "4W", "EV", "Disabled"]
    for cat in valid_categories:
        assert cat in [c.value for c in SlotCategory]

def test_equivalence_class_invalid_categories(client):
    """ECT Test 2: Invalid Equivalence Class (IEC) for Vehicle Categories."""
    res = client.get("/api/slots?type=INVALID_BUS")
    assert res.status_code == 200
    assert len(res.get_json()) == 0

def test_equivalence_class_booking_statuses():
    """ECT Test 3: Valid and Invalid partitions for Booking Statuses."""
    valid_statuses = ["confirmed", "checked_in", "completed", "expired", "cancelled"]
    for s in valid_statuses:
        assert s in [st.value for st in BookingStatus]
        
    invalid_statuses = ["pending_payment", "unknown", "refunded", "active"]
    for inv in invalid_statuses:
        assert inv not in [st.value for st in BookingStatus]

def test_equivalence_class_bearer_token(client):
    """ECT Test 4: Bearer Token partitions (Valid, Missing Bearer prefix, Wrong Token)."""
    # Valid Partition
    res_valid = client.get("/api/admin/rates", headers={"Authorization": "Bearer admin123"})
    assert res_valid.status_code == 200
    
    # Invalid Partition 1: Wrong token
    res_inv1 = client.get("/api/admin/rates", headers={"Authorization": "Bearer badtoken"})
    assert res_inv1.status_code == 401
    
    # Invalid Partition 2: Missing 'Bearer ' prefix
    res_inv2 = client.get("/api/admin/rates", headers={"Authorization": "admin123"})
    assert res_inv2.status_code == 401
    
    # Invalid Partition 3: No authorization header
    res_inv3 = client.get("/api/admin/rates")
    assert res_inv3.status_code == 401
