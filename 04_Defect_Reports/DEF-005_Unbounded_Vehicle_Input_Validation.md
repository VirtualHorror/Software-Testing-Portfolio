# Defect Report: DEF-005
## Title: Lack of Alphanumeric Regex & Length Limits on Vehicle License Plate Input

---

### Metadata
- **Defect ID:** DEF-005
- **Severity:** S3 - Moderate
- **Priority:** P3 - Medium
- **Module:** Input Validation (`BOOK-LIFE`)
- **Reported By:** Aryan Agarwal (`Aryan-3104`)
- **Assigned To:** Mohit Kumar (`MAK-n`)
- **Date Identified:** 05-Nov-2026
- **Status:** Verified / Hotfix Ready
- **Course Outcome:** CO2

---

### Description
In `BookingService._normalize_vehicle_number(vehicle_number)`:
```python
@staticmethod
def _normalize_vehicle_number(vehicle_number):
    return vehicle_number.strip().upper()
```
The application only trims whitespace and converts characters to uppercase. No regex or boundary constraints are imposed.
Testing discovered that:
1. Single-character strings (e.g., `"K"`) are accepted as valid vehicle plates.
2. Arbitrarily long strings (e.g., 5,000 alphanumeric characters) are accepted, bloating the SQLite database and causing UI layout breakages on slot cards.

---

### Proposed Resolution
Validate license plates using standard regex:
```python
import re
PLATE_REGEX = re.compile(r'^[A-Z0-9\-\s]{4,16}$')
if not PLATE_REGEX.match(normalized):
    raise ValueError("Invalid vehicle license plate format")
```
