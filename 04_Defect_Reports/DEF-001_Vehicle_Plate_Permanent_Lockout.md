# Defect Report: DEF-001
## Title: Vehicle Plate Permanently Locked Out After Completed or Expired Session

---

### Metadata
- **Defect ID:** DEF-001
- **Severity:** S1 - Critical
- **Priority:** P1 - Immediate
- **Module:** Booking & Reservation Service (`BOOK-LIFE`)
- **Reported By:** Mohit Kumar (`MAK-n`)
- **Assigned To:** Aryan Agarwal (`Aryan-3104`)
- **Date Identified:** 18-Oct-2026
- **Status:** Verified / Hotfix Ready
- **Course Outcome:** CO2, CO4

---

### Description
In `BookingService.create_booking()` and `BookingService.create_walkin_booking()`, the system executes an active vehicle check via `BookingService.get_booking_by_vehicle_number(vehicle_number)` prior to confirming any new reservation.
The underlying SQL query in `get_booking_by_vehicle_number` retrieves any record matching the plate:
```sql
SELECT ... FROM bookings WHERE UPPER(vehicle_number) = ?
```
Crucially, this query **fails to filter by active booking status** (`status IN ('confirmed', 'checked_in')`). As a consequence, once a vehicle parks at least once in the system—even if it successfully checks out, settles payment, and frees the slot (status `completed`), or gets cancelled/expired—the driver is permanently banned from ever booking another parking slot in ParkSmart.

---

### Steps to Reproduce
1. Dispatch POST `/api/bookings/walkin` with plate `KA-05-TEST-9999` on slot `2W-001`. (Response: 201 Created).
2. Dispatch POST `/api/checkout/complete` using the generated QR payload to finalize the session. (Response: 200 OK, `slot_freed: true`, `status: completed`).
3. Attempt to book slot `2W-001` (or any available slot) again with plate `KA-05-TEST-9999`.

### Expected Result
The system checks if the vehicle currently occupies a slot. Since the previous booking is `completed`, the system successfully confirms the new reservation with HTTP 201 Created.

### Actual Result
HTTP 400 Bad Request:
```json
{
    "error": "Vehicle number KA-05-TEST-9999 already exists"
}
```

---

### Root Cause Analysis (RCA)
In `its_app/backend/app/services/booking_service.py` (line 49):
```python
@staticmethod
def get_booking_by_vehicle_number(vehicle_number):
    normalized = BookingService._normalize_vehicle_number(vehicle_number)
    row = execute_query(
        """SELECT booking_id, slot_id, driver_name, vehicle_number, vehicle_type,
                  arrival_time, status, checkin_time, checkout_time, amount_charged
           FROM bookings WHERE UPPER(vehicle_number) = ?""",
        [normalized],
        fetch_one=True
    )
    return Booking.from_row(row) if row else None
```

### Proposed Resolution
Constrain the query to active sessions only:
```python
WHERE UPPER(vehicle_number) = ? AND status IN ('confirmed', 'checked_in')
```
