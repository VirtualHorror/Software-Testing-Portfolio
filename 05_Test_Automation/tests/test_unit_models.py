import pytest
from app.models import Slot, Booking, OccupancyHistory
from app.config import SlotCategory, SlotStatus, BookingStatus

def test_slot_model_creation():
    slot = Slot(slot_id="4W-099", category="4W", status="available", rate_per_hour=20.0)
    assert slot.slot_id == "4W-099"
    assert slot.category == "4W"
    assert slot.status == "available"
    assert slot.rate_per_hour == 20.0
    
    d = slot.to_dict()
    assert d["slot_id"] == "4W-099"
    assert d["category"] == "4W"
    assert d["status"] == "available"
    assert d["rate_per_hour"] == 20.0

def test_booking_model_creation():
    booking = Booking(
        booking_id="test-uuid-1234",
        slot_id="2W-005",
        driver_name="Nabhanyu Bhatmurge",
        vehicle_number="KA-04-NB-1073",
        vehicle_type="2W",
        arrival_time="2026-11-24T10:00:00",
        status="confirmed",
        checkin_time=None,
        checkout_time=None,
        amount_charged=None
    )
    assert booking.booking_id == "test-uuid-1234"
    assert booking.driver_name == "Nabhanyu Bhatmurge"
    assert booking.vehicle_number == "KA-04-NB-1073"
    assert booking.status == "confirmed"
    
    d = booking.to_dict()
    assert d["booking_id"] == "test-uuid-1234"
    assert d["amount_charged"] is None

def test_occupancy_history_model():
    record = OccupancyHistory(
        snapshot_time="2026-11-24T10:00:00",
        day_of_week=1,
        hour=10,
        occupancy_pct=25.0
    )
    assert record.occupancy_pct == 25.0
    assert record.hour == 10
    d = record.to_dict()
    assert d["occupancy_pct"] == 25.0
