# Defect Report: DEF-004
## Title: Race Condition Enables Concurrent Double-Booking of Identical Available Slot

---

### Metadata
- **Defect ID:** DEF-004
- **Severity:** S1 - Critical
- **Priority:** P1 - Immediate
- **Module:** Booking & Reservation Service (`BOOK-LIFE`)
- **Reported By:** Nabhanyu Mayur Bhatmurge (`VirtualHorror`)
- **Assigned To:** Aryan Agarwal (`Aryan-3104`)
- **Date Identified:** 21-Nov-2026
- **Status:** Verified / Hotfix Ready
- **Course Outcome:** CO4

---

### Description
In `BookingService.create_booking(slot_id, ...)`, availability checking and slot state mutation are performed across two non-atomic database steps:
1. Step 1 (Read): `slot = SlotService.get_slot(slot_id)` queries the slot table.
2. Step 2 (Check): Python checks `if slot.status != SlotStatus.AVAILABLE: raise ValueError(...)`.
3. Step 3 (Write): A database connection context opens:
   `INSERT INTO bookings ...`
   `UPDATE slots SET status = 'reserved' WHERE slot_id = ?`

Under high-traffic concurrent scenarios (e.g., peak-hour rush), two drivers simultaneously submitting booking requests for the same single available slot (e.g. `4W-005`) will both read `status == 'available'` in Step 1. Both requests proceed to Step 3, resulting in two conflicting active reservations for the exact same physical parking bay.

---

### Proposed Resolution
Implement atomic database transactions with conditional updates or row-level locking:
```sql
UPDATE slots SET status = 'reserved' WHERE slot_id = ? AND status = 'available';
-- If rows_affected == 0: Raise SlotUnavailableException
```
