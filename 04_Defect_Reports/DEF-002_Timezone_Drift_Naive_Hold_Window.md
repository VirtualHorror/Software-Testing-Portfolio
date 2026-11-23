# Defect Report: DEF-002
## Title: Timezone Naive Discrepancy Causes 5.5-Hour Drift in Hold Window & Cancellation

---

### Metadata
- **Defect ID:** DEF-002
- **Severity:** S2 - Major
- **Priority:** P1 - Immediate
- **Module:** Background Auto-Release Daemon (`SCHED-REL`) & Booking Service (`BOOK-LIFE`)
- **Reported By:** Nabhanyu Mayur Bhatmurge (`VirtualHorror`)
- **Assigned To:** Jai Vardhan Sharma (`JaiviVS`)
- **Date Identified:** 19-Nov-2026
- **Status:** Verified / Hotfix Ready
- **Course Outcome:** CO2, CO3

---

### Description
In `BookingService.expire_old_bookings()` and `BookingService.cancel_booking()`, target arrival times are parsed from ISO strings submitted by client browsers via `datetime.fromisoformat(booking.arrival_time)`. Because browsers in India generate timestamps in Indian Standard Time (IST: UTC+5:30) without explicit timezone offsets (e.g., `2026-11-24T16:00:00`), Python instantiates a naive datetime object.
The backend logic then compares this naive datetime against `datetime.utcnow()`:
```python
arrival = datetime.fromisoformat(booking.arrival_time)
now = datetime.utcnow()
minutes_to_arrival = (arrival - now).total_seconds() / 60
```
Because naive UTC is 5 hours and 30 minutes behind naive IST, the system miscalculates time intervals by 330 minutes.

---

### Impact
1. Reservations scheduled for 10 minutes in the future are perceived as 320 minutes in the future, preventing valid cancellations if scheduled within standard windows.
2. The background auto-release daemon does not expire no-show reservations until 5.5 hours after their actual expiry threshold, causing reserved slots to remain locked and unusable for half a workday.

---

### Proposed Resolution
Adopt timezone-aware UTC datetime parsing everywhere:
```python
from datetime import timezone
now = datetime.now(timezone.utc)
# Ensure arrival_time is stored in UTC ISO format (Z suffix)
```
