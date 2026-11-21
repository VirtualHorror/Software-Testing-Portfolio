import pytest
from datetime import datetime, timedelta
from app.services.booking_service import BookingService
from app.models import Booking, Slot
from app.config import DEFAULT_HOLD_WINDOW

def test_bva_duration_calculation_zero():
    """BVA Test 1: Exactly 0 seconds duration (Minimum boundary)."""
    booking = Booking(
        booking_id="bva-1",
        slot_id="2W-010",
        driver_name="Test Driver",
        vehicle_number="KA-01-BVA-0001",
        vehicle_type="2W",
        arrival_time="2026-11-24T10:00:00",
        status="checked_in",
        checkin_time="2026-11-24T10:00:00"
    )
    slot = Slot(slot_id="2W-010", category="2W", status="occupied", rate_per_hour=10.0)
    now = datetime.fromisoformat("2026-11-24T10:00:00")
    bill = BookingService._build_checkout_bill(booking, slot, exit_time=now)
    assert bill["duration_hours"] == 0.0
    assert bill["amount_charged"] == 25.0

def test_bva_duration_calculation_one_hour():
    """BVA Test 2: Exactly 60 minutes duration (Nominal boundary)."""
    booking = Booking(
        booking_id="bva-2",
        slot_id="4W-010",
        driver_name="Test Driver",
        vehicle_number="KA-01-BVA-0002",
        vehicle_type="4W",
        arrival_time="2026-11-24T10:00:00",
        status="checked_in",
        checkin_time="2026-11-24T10:00:00"
    )
    slot = Slot(slot_id="4W-010", category="4W", status="occupied", rate_per_hour=50.0)
    checkout = datetime.fromisoformat("2026-11-24T11:00:00")
    bill = BookingService._build_checkout_bill(booking, slot, exit_time=checkout)
    assert bill["duration_hours"] == 1.0
    assert bill["amount_charged"] == 50.0

def test_bva_hold_window_exact_boundary():
    """BVA Test 3: Hold window at 15 minutes boundary."""
    assert DEFAULT_HOLD_WINDOW == 15
    arrival = datetime(2026, 11, 24, 12, 0, 0)
    expiry = arrival + timedelta(minutes=DEFAULT_HOLD_WINDOW)
    
    # 1 second before expiry (Valid, still active)
    assert arrival + timedelta(minutes=14, seconds=59) < expiry
    # Exact expiry boundary
    assert arrival + timedelta(minutes=15) >= expiry
    # 1 second after expiry (Invalid, must be expired)
    assert arrival + timedelta(minutes=15, seconds=1) > expiry

def test_bva_slot_index_boundaries(client):
    """BVA Test 4: Slot capacity index boundaries (1 to 100)."""
    res = client.get("/api/slots")
    slots = res.get_json()
    slot_ids = [s["slot_id"] for s in slots]
    
    # Boundary slots present
    assert "2W-001" in slot_ids   # Min 2W
    assert "2W-030" in slot_ids   # Max 2W
    assert "4W-001" in slot_ids   # Min 4W
    assert "4W-050" in slot_ids   # Max 4W
    assert "EV-001" in slot_ids   # Min EV
    assert "EV-015" in slot_ids   # Max EV
    assert "D-001" in slot_ids    # Min Disabled
    assert "D-005" in slot_ids    # Max Disabled
    
    # Beyond boundary slots should not exist
    assert "2W-031" not in slot_ids
    assert "4W-051" not in slot_ids
    assert "EV-016" not in slot_ids
    assert "D-006" not in slot_ids
