# Defect Report: DEF-006
## Title: Digital QR Token Lacks Cryptographic Signature, Permitting Payload Forgery

---

### Metadata
- **Defect ID:** DEF-006
- **Severity:** S2 - Major
- **Priority:** P2 - High
- **Module:** QR Payload Engine (`GATE-QR`)
- **Reported By:** Jai Vardhan Sharma (`JaiviVS`)
- **Assigned To:** Nabhanyu Mayur Bhatmurge (`VirtualHorror`)
- **Date Identified:** 22-Nov-2026
- **Status:** Verified / Hotfix Ready
- **Course Outcome:** CO1, CO5

---

### Description
In `its_app/backend/app/services/booking_service.py`, QR tokens are generated via simple Base64 serialization:
```python
def generate_qr_payload(booking_id, vehicle_number):
    payload = {"booking_id": booking_id, "vehicle_number": vehicle_number}
    json_str = json.dumps(payload)
    return base64.b64encode(json_str.encode()).decode()
```
Because Base64 is an encoding format rather than encryption or a cryptographic signature, an attacker can decode any QR payload, modify `booking_id` or `vehicle_number`, re-encode it, and successfully present it to the gate scanner.

---

### Proposed Resolution
Sign the QR payload using HMAC-SHA256 with a server-side secret key:
```python
import hmac, hashlib
signature = hmac.new(SECRET_KEY, json_str.encode(), hashlib.sha256).hexdigest()
# Verify signature on checkin/checkout
```
