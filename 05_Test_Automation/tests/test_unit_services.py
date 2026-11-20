import pytest
from app.services.slot_service import SlotService
from app.services.rate_service import RateService
from app.services.booking_service import generate_qr_payload, decode_qr_payload
from app.config import SlotCategory, SlotStatus

def test_slot_service_queries():
    total = SlotService.get_total_slots()
    assert total == 100
    
    slots_2w = SlotService.get_slots_filtered(category="2W")
    assert len(slots_2w) == 30
    
    slots_4w = SlotService.get_slots_filtered(category="4W")
    assert len(slots_4w) == 50
    
    slots_ev = SlotService.get_slots_filtered(category="EV")
    assert len(slots_ev) == 15
    
    slots_disabled = SlotService.get_slots_filtered(category="Disabled")
    assert len(slots_disabled) == 5

def test_qr_payload_generation_and_decoding():
    booking_id = "test-uuid-9876"
    vehicle_num = "KA-01-AB-1234"
    
    payload = generate_qr_payload(booking_id, vehicle_num)
    assert isinstance(payload, str)
    assert len(payload) > 0
    
    decoded = decode_qr_payload(payload)
    assert decoded["booking_id"] == booking_id
    assert decoded["vehicle_number"] == vehicle_num

def test_rate_service():
    rates = RateService.get_rate_settings()
    assert len(rates) >= 3
    
    tw_rate = RateService.get_rate_settings("2W")
    assert tw_rate is not None
    assert "hourly_rate" in tw_rate
    assert "min_charge" in tw_rate
