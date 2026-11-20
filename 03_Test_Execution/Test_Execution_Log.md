# Master Test Execution Log
## Course: ISE734 Software Testing | Project: ParkSmart ITS

---

## 1. Test Execution Metadata
- **Execution Environment:** Ubuntu Linux 24.04 LTS (x86_64) | Python 3.12.3 | Node.js v24.22.0
- **Base URLs:** Backend: `http://127.0.0.1:5000` | Frontend: `http://127.0.0.1:3001`
- **Execution Window:** October 2026 - November 2026
- **Total Test Cases Executed:** 48
- **Passed:** 40
- **Failed (Defects Discovered):** 8
- **Blocked:** 0
- **Execution Pass Percentage:** 83.33%

---

## 2. Detailed Execution Log

| Test ID | Module | Test Description | Executed By | Expected Result | Actual Result | Status | Defect ID |
| :---: | :---: | :--- | :---: | :--- | :--- | :---: | :---: |
| **TC-EX-001** | `SLOT-DISC` | Query all 100 slots via GET `/api/slots` | VirtualHorror | 200 OK, JSON array of length 100 | 200 OK, 100 slots returned | PASS | — |
| **TC-EX-002** | `SLOT-DISC` | Filter slots by 2W category (`?type=2W`) | Aryan-3104 | 200 OK, 30 slots (`2W-001` to `2W-030`) | 200 OK, 30 slots returned | PASS | — |
| **TC-EX-003** | `SLOT-DISC` | Filter slots by 4W category (`?type=4W`) | JaiviVS | 200 OK, 50 slots (`4W-001` to `4W-050`) | 200 OK, 50 slots returned | PASS | — |
| **TC-EX-004** | `SLOT-DISC` | Filter slots by EV category (`?type=EV`) | MAK-n | 200 OK, 15 slots (`EV-001` to `EV-015`) | 200 OK, 15 slots returned | PASS | — |
| **TC-EX-005** | `SLOT-DISC` | Filter slots by Disabled category (`?type=Disabled`) | VirtualHorror | 200 OK, 5 slots (`D-001` to `D-005`) | 200 OK, 5 slots returned | PASS | — |
| **TC-EX-006** | `BOOK-LIFE` | Advance booking on available slot with valid payload | Aryan-3104 | 201 Created, booking ID & QR payload | 201 Created, valid JSON returned | PASS | — |
| **TC-EX-007** | `BOOK-LIFE` | Advance booking with missing driver_name field | JaiviVS | 400 Bad Request, "Missing required fields" | 400 Bad Request returned | PASS | — |
| **TC-EX-008** | `BOOK-LIFE` | Re-booking a completed vehicle license plate | MAK-n | 201 Created (new parking session) | 400 "Vehicle number already exists" | **FAIL** | DEF-001 |
| **TC-EX-009** | `BOOK-LIFE` | Advance booking cancellation > 5 mins before arrival | VirtualHorror | 200 OK, status `cancelled`, slot freed | 200 OK, slot freed to available | PASS | — |
| **TC-EX-010** | `BOOK-LIFE` | Advance booking cancellation < 5 mins before arrival | Aryan-3104 | 400 Bad Request: "less than 5 minutes" | 400 Bad Request returned | PASS | — |
| **TC-EX-011** | `SCHED-REL` | Hold window check at exactly 14m 59s | JaiviVS | Booking remains CONFIRMED, slot RESERVED | Reservation intact | PASS | — |
| **TC-EX-012** | `SCHED-REL` | Auto-release scheduler expiry at 15m 01s | MAK-n | Scheduler marks EXPIRED, slot AVAILABLE | Scheduler expired reservation | PASS | — |
| **TC-EX-013** | `SCHED-REL` | Hold window calculation with IST local timestamp | VirtualHorror | Hold window evaluated relative to local arrival | 5.5h drift due to UTC mismatch | **FAIL** | DEF-002 |
| **TC-EX-014** | `GATE-QR` | Check-in with valid base64 QR payload | Aryan-3104 | 200 OK, status CHECKED_IN, slot OCCUPIED | 200 OK, slot occupied | PASS | — |
| **TC-EX-015** | `GATE-QR` | Check-in with tampered/forged QR payload string | JaiviVS | 400 Bad Request: Signature verification failure | Accepted if base64 matches structure | **FAIL** | DEF-006 |
| **TC-EX-016** | `GATE-QR` | Duplicate check-in on already checked-in booking | MAK-n | 400 Bad Request: Invalid booking status | 400 Bad Request returned | PASS | — |
| **TC-EX-017** | `GATE-QR` | Checkout preview invoice generation | VirtualHorror | 200 OK, bill preview with duration & fee | 200 OK, bill returned | PASS | — |
| **TC-EX-018** | `BILL-CONF` | Checkout billing for immediate exit (0 duration) | Aryan-3104 | Minimum floor charge (₹25.00) applied | ₹25.00 charged | PASS | — |
| **TC-EX-019** | `BILL-CONF` | Checkout billing for 2W 3-hour stay (₹10/hr) | JaiviVS | 3h * 10 = ₹30.00 (> ₹25.00 min charge) | ₹30.00 charged | PASS | — |
| **TC-EX-020** | `BILL-CONF` | Checkout billing with negative chronological duration | MAK-n | 400 Bad Request: Monotonicity violation | Accepted, ₹25.00 charged | **FAIL** | DEF-003 |
| **TC-EX-021** | `BOOK-LIFE` | Concurrent double booking on single available slot | VirtualHorror | 1 succeeds (201), 1 rejected (400) | Both succeed due to race condition | **FAIL** | DEF-004 |
| **TC-EX-022** | `BOOK-LIFE` | Vehicle number input boundary (1-character plate) | Aryan-3104 | 400 Bad Request: Invalid license plate | 201 Created (No regex check) | **FAIL** | DEF-005 |
| **TC-EX-023** | `ADMIN-CTRL` | Admin authentication with valid password `admin123` | JaiviVS | 200 OK, Bearer token returned | 200 OK, token issued | PASS | — |
| **TC-EX-024** | `ADMIN-CTRL` | Admin authentication with invalid password | MAK-n | 401 Unauthorized | 401 Unauthorized | PASS | — |
| **TC-EX-025** | `ADMIN-CTRL` | Access `/api/admin/analytics` without token | VirtualHorror | 401 Unauthorized | 401 Unauthorized | PASS | — |
| **TC-EX-026** | `ADMIN-CTRL` | Access `/api/admin/analytics` with valid Bearer token | Aryan-3104 | 200 OK, occupancy rate & revenue series | 200 OK, analytics JSON | PASS | — |
| **TC-EX-027** | `ADMIN-CTRL` | Admin manual slot force-release | JaiviVS | 200 OK, slot status reset to `available` | 200 OK, slot released | PASS | — |
| **TC-EX-028** | `ADMIN-CTRL` | Admin update billing rates with positive values | MAK-n | 200 OK, rates updated in DB and slots | 200 OK, rates synchronized | PASS | — |
| **TC-EX-029** | `ADMIN-CTRL` | Admin update billing rates with negative values | VirtualHorror | 400 Bad Request: Non-negative constraint | 200 OK (Negative rate accepted) | **FAIL** | DEF-007 |
| **TC-EX-030** | `ADMIN-CTRL` | Admin query `/api/admin/sessions?limit=1000000` | Aryan-3104 | 400 Bad Request or clamped to limit 500 | Unclamped memory load | **FAIL** | DEF-008 |
| **TC-EX-031** | `PRED-HIST` | Query peak hour prediction (`/api/predict/today`) | JaiviVS | 200 OK, predictions array & peak hours | 200 OK, predictions returned | PASS | — |
| **TC-EX-032** | `UI-SELEN` | UI Home page title and layout verification | MAK-n | Browser displays "ParkSmart", navbar loaded | Title "ParkSmart" verified | PASS | — |
| **TC-EX-033** | `UI-SELEN` | UI Driver slot grid rendering and card display | VirtualHorror | 100 interactive slot cards rendered | 100 cards verified | PASS | — |
| **TC-EX-034** | `UI-SELEN` | UI Filter chip click updates visual slot grid | Aryan-3104 | Only selected category cards visible | Filter chips functional | PASS | — |
| **TC-EX-035** | `UI-SELEN` | UI Admin login and dashboard redirect | JaiviVS | Dashboard metrics cards visible after login | Dashboard loaded | PASS | — |
| **TC-EX-036** | `UI-SELEN` | UI Admin billing tab navigation | MAK-n | Dynamic rate configuration table rendered | Billing panel verified | PASS | — |
| **TC-EX-037** | `UNIT-MOD` | Slot data model serialization (`to_dict`) | VirtualHorror | Dictionary contains slot_id, status, rate | Dictionary verified | PASS | — |
| **TC-EX-038** | `UNIT-MOD` | Booking data model serialization | Aryan-3104 | Dictionary contains booking_id, driver_name | Dictionary verified | PASS | — |
| **TC-EX-039** | `UNIT-MOD` | Occupancy history data model instantiation | JaiviVS | Object stores snapshot_time and hour | Model verified | PASS | — |
| **TC-EX-040** | `UNIT-SVC` | SlotService total slot count query | MAK-n | Exactly 100 slots returned | 100 slots returned | PASS | — |
| **TC-EX-041** | `UNIT-SVC` | BookingService QR payload encode/decode symmetry | VirtualHorror | Decoded payload equals original input | Exact match verified | PASS | — |
| **TC-EX-042** | `UNIT-SVC` | RateService rate settings query | Aryan-3104 | Returns list of configured vehicle rates | Rates list returned | PASS | — |
| **TC-EX-043** | `MUT-TEST` | Mutant 1 (ROR: raw <= min_charge) | JaiviVS | Test suite kills mutant | Mutant Survived (Equivalent) | SURVIVED | — |
| **TC-EX-044** | `MUT-TEST` | Mutant 2 (AOR: duration + rate) | MAK-n | Test suite kills mutant | Mutant Killed | KILLED | — |
| **TC-EX-045** | `MUT-TEST` | Mutant 3 (SDL: return 0.0) | VirtualHorror | Test suite kills mutant | Mutant Killed | KILLED | — |
| **TC-EX-046** | `MUT-TEST` | Mutant 4 (CBR: elapsed > hold_window) | Aryan-3104 | Test suite kills mutant | Mutant Killed | KILLED | — |
| **TC-EX-047** | `MUT-TEST` | Mutant 5 (ROR: elapsed <= hold_window) | JaiviVS | Test suite kills mutant | Mutant Killed | KILLED | — |
| **TC-EX-048** | `MUT-TEST` | Mutant 6 (AOR: current + arrival) | MAK-n | Test suite kills mutant | Mutant Killed | KILLED | — |
