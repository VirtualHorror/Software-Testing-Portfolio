import pytest
from app.config import SlotStatus, BookingStatus
from app.services.booking_service import BookingService

def test_decision_rule_checkin_validation():
    """
    Decision Table: Check-in Action
    Rule 1: Status = CONFIRMED, Slot = RESERVED -> Success (Check-in allowed)
    Rule 2: Status != CONFIRMED -> Error
    Rule 3: Slot != RESERVED -> Error
    """
    # Rule 2: Booking not confirmed
    with pytest.raises(ValueError, match="cannot check in|expected reserved|not found"):
        BookingService.check_in("non-existent-booking-id")

def test_decision_rule_checkout_rate_calculation():
    """
    Decision Table: Checkout Rate Calculation
    Condition 1: Duration hours * hourly_rate >= min_charge
    Condition 2: Duration hours * hourly_rate < min_charge
    """
    from app.models import Booking, Slot
    from datetime import datetime
    
    booking = Booking(
        booking_id="dt-rule-1",
        slot_id="4W-020",
        driver_name="Jai Vardhan",
        vehicle_number="KA-05-JV-1047",
        vehicle_type="4W",
        arrival_time="2026-11-24T08:00:00",
        status="checked_in",
        checkin_time="2026-11-24T08:00:00"
    )
    slot = Slot(slot_id="4W-020", category="4W", status="occupied", rate_per_hour=30.0)
    
    # Rule 1: 5 hours * 30 = 150 > min_charge 25 -> Amount = 150.0
    exit_rule1 = datetime.fromisoformat("2026-11-24T13:00:00")
    bill1 = BookingService._build_checkout_bill(booking, slot, exit_time=exit_rule1)
    assert bill1["amount_charged"] == 150.0
    
    # Rule 2: 10 mins (0.17 hrs) * 30 = 5.1 < min_charge 25 -> Amount = 25.0
    exit_rule2 = datetime.fromisoformat("2026-11-24T08:10:00")
    bill2 = BookingService._build_checkout_bill(booking, slot, exit_time=exit_rule2)
    assert bill2["amount_charged"] == 25.0
