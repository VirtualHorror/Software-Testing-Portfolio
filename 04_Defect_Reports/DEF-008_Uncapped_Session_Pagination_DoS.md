# Defect Report: DEF-008
## Title: Uncapped Pagination Limit Parameter in Admin Session Log Causes Memory Spikes

---

### Metadata
- **Defect ID:** DEF-008
- **Severity:** S4 - Minor
- **Priority:** P4 - Low
- **Module:** Admin Command Center (`ADMIN-CTRL`)
- **Reported By:** Aryan Agarwal (`Aryan-3104`)
- **Assigned To:** Mohit Kumar (`MAK-n`)
- **Date Identified:** 15-Nov-2026
- **Status:** Verified / Hotfix Ready
- **Course Outcome:** CO4

---

### Description
In `its_app/backend/app/routes/admin.py`, the `get_sessions` endpoint accepts query parameter `limit`:
```python
limit = request.args.get("limit", 50, type=int)
```
Unlike the `get_bookings` endpoint which enforces `limit = max(1, min(limit, 500))`, `get_sessions` passes `limit` directly to the SQL query without clamping. Submitting `limit=1000000` causes SQLite to load unbounded rows into memory, risking denial-of-service on the server.

---

### Proposed Resolution
Clamp `limit` to an upper boundary of 500 records:
```python
limit = max(1, min(limit or 50, 500))
```
