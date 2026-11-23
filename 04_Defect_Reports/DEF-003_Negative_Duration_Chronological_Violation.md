# Defect Report: DEF-003
## Title: Checkout Billing Permits Negative Chronological Duration & Clock Drift Errors

---

### Metadata
- **Defect ID:** DEF-003
- **Severity:** S2 - Major
- **Priority:** P2 - High
- **Module:** Dynamic Billing Engine (`BILL-CONF`)
- **Reported By:** Mohit Kumar (`MAK-n`)
- **Assigned To:** Nabhanyu Mayur Bhatmurge (`VirtualHorror`)
- **Date Identified:** 20-Nov-2026
- **Status:** Verified / Hotfix Ready
- **Course Outcome:** CO2

---

### Description
In `BookingService._build_checkout_bill()`, the checkout duration is computed by subtracting `checkin_time` from `checkout_time`:
```python
checkin = datetime.fromisoformat(booking.checkin_time)
checkout = exit_time or datetime.utcnow()
duration_hours = max((checkout - checkin).total_seconds() / 3600, 0)
```
If an administrative API call or client payload specifies an exit time that is chronologically earlier than check-in time (e.g., due to system clock drift, server NTP synchronization anomalies, or client tampering), `(checkout - checkin)` evaluates to a negative number.
While `max(..., 0)` clamps the duration to 0, the system accepts this chronologically impossible transaction without raising an error or logging a security warning, charging the user the minimum fee of ₹25.00 for a negative-time session.

---

### Expected Result
If `checkout < checkin`, the service must reject the transaction with a `ValueError("Checkout timestamp cannot precede check-in timestamp")` and return HTTP 400 Bad Request.

### Proposed Resolution
Add strict chronological assertion before billing arithmetic:
```python
if checkout < checkin:
    raise ValueError("Chronological violation: checkout time precedes checkin time")
```
