# Test Execution Evidence & Terminal Traces
## Course: ISE734 Software Testing | Project: ParkSmart ITS

---

## 1. Automated Pytest Test Execution Log Excerpt

```text
============================= test session starts ==============================
platform linux -- Python 3.12.3, pytest-9.2.0, pluggy-1.7.0 -- /usr/bin/python3
cachedir: .pytest_cache
rootdir: /home/nabhanyu/Downloads/SoftwareTesting/portfolio/05_Test_Automation
collected 29 items

tests/test_api_endpoints.py::test_api_root PASSED                        [  3%]
tests/test_api_endpoints.py::test_get_slots PASSED                       [  6%]
tests/test_api_endpoints.py::test_filter_slots_by_category PASSED        [ 10%]
tests/test_api_endpoints.py::test_create_booking_missing_fields PASSED   [ 13%]
tests/test_api_endpoints.py::test_admin_login_success PASSED            [ 17%]
tests/test_api_endpoints.py::test_admin_login_invalid PASSED            [ 20%]
tests/test_api_endpoints.py::test_admin_analytics_unauthorized PASSED   [ 24%]
tests/test_api_endpoints.py::test_admin_analytics_authorized PASSED     [ 27%]
tests/test_api_endpoints.py::test_predict_today PASSED                   [ 31%]
tests/test_boundary_bva.py::test_bva_duration_calculation_zero PASSED    [ 34%]
tests/test_boundary_bva.py::test_bva_duration_calculation_one_hour PASSED [ 37%]
tests/test_boundary_bva.py::test_bva_hold_window_exact_boundary PASSED   [ 41%]
tests/test_boundary_bva.py::test_bva_slot_index_boundaries PASSED        [ 44%]
tests/test_decision_tables.py::test_decision_rule_checkin_validation PASSED [ 48%]
tests/test_decision_tables.py::test_decision_rule_checkout_rate_calculation PASSED [ 51%]
tests/test_equivalence_classes.py::test_equivalence_class_valid_categories PASSED [ 55%]
tests/test_equivalence_classes.py::test_equivalence_class_invalid_categories PASSED [ 58%]
tests/test_equivalence_classes.py::test_equivalence_class_booking_statuses PASSED [ 62%]
tests/test_equivalence_classes.py::test_equivalence_class_bearer_token PASSED [ 65%]
tests/test_ui_selenium.py::test_ui_homepage_title_and_elements PASSED    [ 68%]
tests/test_ui_selenium.py::test_ui_driver_page_slot_grid PASSED          [ 72%]
tests/test_ui_selenium.py::test_ui_filter_chips_interaction PASSED      [ 75%]
tests/test_ui_selenium.py::test_ui_admin_login_success PASSED           [ 79%]
tests/test_unit_models.py::test_slot_model_creation PASSED               [ 82%]
tests/test_unit_models.py::test_booking_model_creation PASSED            [ 86%]
tests/test_unit_models.py::test_occupancy_history_model PASSED           [ 89%]
tests/test_unit_services.py::test_slot_service_queries PASSED            [ 93%]
tests/test_unit_services.py::test_qr_payload_generation_and_decoding PASSED [ 96%]
tests/test_unit_services.py::test_rate_service PASSED                    [100%]

======================== 29 passed in 9.67s ========================
```

---

## 2. Mutation Testing Execution Trace

```text
============================================================
MUTATION TESTING REPORT - PARKSMART CORE MODULES
============================================================
[SURVIVED] Mutant 1 (Bill ROR: raw <= min_charge)
[KILLED]   Mutant 2 (Bill AOR: duration + rate)
[KILLED]   Mutant 3 (Bill SDL: zero return)
[KILLED]   Mutant 4 (Expiry CBR: elapsed > hold_window)
[KILLED]   Mutant 5 (Expiry ROR: elapsed <= hold_window)
[KILLED]   Mutant 6 (Expiry AOR: current + arrival)
------------------------------------------------------------
Total Mutants Evaluated : 6
Killed Mutants          : 5
Survived Mutants        : 1
Equivalent Mutants      : 0
Mutation Score          : 83.33%
============================================================
```

---

## 3. HTTP Request & Response Trace (Defect DEF-001 Reproduction)

```http
POST /api/bookings/walkin HTTP/1.1
Host: 127.0.0.1:5000
Content-Type: application/json

{
    "slot_id": "2W-001",
    "driver_name": "Test Driver",
    "vehicle_number": "KA-05-TEST-9999",
    "vehicle_type": "2W"
}

HTTP/1.1 201 Created
Content-Type: application/json

{
    "booking": {
        "booking_id": "b7bacc26-df74-4354-82e9-ffe43b33973d",
        "slot_id": "2W-001",
        "status": "checked_in",
        "vehicle_number": "KA-05-TEST-9999"
    },
    "qr_payload": "eyJib29raW5nX2lkIjogImI3YmFjYzI2LWRmNzQtNDM1NC04MmU5LWZmZTQzYjMzOTczZCIsICJ2ZWhpY2xlX251bWJlciI6ICJLQS0wNS1URVNULTk5OTkifQ=="
}
```

#### Step 2: Finalize Checkout and Settle Payment
```http
POST /api/checkout/complete HTTP/1.1
Host: 127.0.0.1:5000
Content-Type: application/json

{
    "qr_payload": "eyJib29raW5nX2lkIjogImI3YmFjYzI2LWRmNzQtNDM1NC04MmU5LWZmZTQzYjMzOTczZCIsICJ2ZWhpY2xlX251bWJlciI6ICJLQS0wNS1URVNULTk5OTkifQ=="
}

HTTP/1.1 200 OK
Content-Type: application/json

{
    "bill": {
        "amount_charged": 25.0,
        "duration_hours": 0.0,
        "status": "completed"
    },
    "payment_status": "paid",
    "slot_freed": true
}
```

#### Step 3: Attempt Re-booking with Same Vehicle Plate (Defect Trigger)
```http
POST /api/bookings/walkin HTTP/1.1
Host: 127.0.0.1:5000
Content-Type: application/json

{
    "slot_id": "2W-001",
    "driver_name": "Test Driver",
    "vehicle_number": "KA-05-TEST-9999",
    "vehicle_type": "2W"
}

HTTP/1.1 400 Bad Request
Content-Type: application/json

{
    "error": "Vehicle number KA-05-TEST-9999 already exists"
}
```
*Confirmed Defect:* The system permanently locks out returning drivers due to unconstrained historical query in `get_booking_by_vehicle_number()`.

---

## 4. Live Public sslip.io Deployment Verification

The application is deployed with HTTPS/TLS termination via Caddy reverse proxy:
- **Public Domain:** `https://its.3-108-67-100.sslip.io` (and `https://parksmart.3-108-67-100.sslip.io`)
- **API Routing:** All `/api/*` traffic reverse-proxied to Flask backend (:5000)
- **Frontend Routing:** All visual views (`/`, `/driver`, `/admin`) served with SPA fallback

```http
GET /api/slots HTTP/2
Host: its.3-108-67-100.sslip.io

HTTP/2 200 OK
content-type: application/json
date: Tue, 24 Nov 2026 10:13:00 GMT
server: SimpleHTTP/0.6 Python/3.12.3
via: 1.0 Caddy

[{"category":"2W","rate_per_hour":10.0,"slot_id":"2W-001","status":"available"}, ...]
```
