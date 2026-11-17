# Equivalence Class Testing (ECT)
## Course Reference: ISE734 Unit II (Paul C. Jorgensen / Aditya P. Mathur)

---

## 1. Principles of Equivalence Partitioning

Equivalence Partitioning divides the input and output domain of a software component into disjoint subsets (equivalence classes) such that an execution of a single test case representative of a class provides an inductive guarantee of the behavior of all other elements in that class:

1. **Valid Equivalence Classes (VEC):** Sets of valid inputs representing expected operational conditions.
2. **Invalid Equivalence Classes (IEC):** Sets of invalid inputs representing erroneous, boundary-violating, or unexpected conditions.

### Test Generation Strategies:
- **Weak Normal (WN):** Selects one representative from each valid equivalence class for every variable (single fault assumption).
- **Strong Normal (SN):** Evaluates every combination of valid equivalence classes (Cartesian product of all VECs).
- **Weak Robust (WR):** Evaluates one invalid value at a time while holding all other inputs at valid nominal values.
- **Strong Robust (SR):** Evaluates combinations of invalid and valid equivalence classes.

---

## 2. Partitioning Definition & Identification

### Variable 1: Vehicle Category ($V_1$)
- **$VEC_{1.1}$:** Two-Wheeler (`2W`)
- **$VEC_{1.2}$:** Four-Wheeler (`4W`)
- **$VEC_{1.3}$:** Electric Vehicle (`EV`)
- **$VEC_{1.4}$:** Differently-Abled (`Disabled`)
- **$IEC_{1.1}$:** Heavy / Unsupported commercial vehicle (`TRUCK`, `BUS`)
- **$IEC_{1.2}$:** Null / Empty string (`""`, `None`)
- **$IEC_{1.3}$:** Numerical / Symbol noise (`123`, `@#$`)

### Variable 2: Booking Lifecycle Status ($V_2$)
- **$VEC_{2.1}$:** `confirmed` (Advance reservation created, awaiting gate arrival)
- **$VEC_{2.2}$:** `checked_in` (Vehicle parked in designated slot)
- **$VEC_{2.3}$:** `completed` (Checkout finalized, bill settled, slot freed)
- **$VEC_{2.4}$:** `expired` (Hold window elapsed without driver arrival)
- **$VEC_{2.5}$:** `cancelled` (Driver revoked reservation prior to arrival)
- **$IEC_{2.1}$:** Unrecognized status strings (`pending_payment`, `in_progress`, `active`)
- **$IEC_{2.2}$:** Null / Empty status string

### Variable 3: Admin Authorization Bearer Token ($V_3$)
- **$VEC_{3.1}$:** Exact matching token: `Bearer admin123`
- **$IEC_{3.1}$:** Wrong password: `Bearer incorrect_pass`
- **$IEC_{3.2}$:** Missing `Bearer ` scheme prefix: `admin123`
- **$IEC_{3.3}$:** Empty token: `Bearer `
- **$IEC_{3.4}$:** Missing `Authorization` header entirely

### Variable 4: Target Arrival Timestamp ($V_4$)
- **$VEC_{4.1}$:** Current timestamp (Walk-in booking: $now$)
- **$VEC_{4.2}$:** Future timestamp within scheduling window ($now < T_{arrival} \le now + 48\text{h}$)
- **$IEC_{4.1}$:** Past timestamp ($T_{arrival} < now - 15\text{m}$)
- **$IEC_{4.2}$:** Malformed ISO format string (`24-11-2026 10:00`, `not-a-date`)
- **$IEC_{4.3}$:** Far-future overflow ($T_{arrival} > now + 365\text{d}$)

---

## 3. Weak Normal (WN) Test Suite

| Test ID | Category ($V_1$) | Lifecycle Status ($V_2$) | Auth Header ($V_3$) | Arrival Timestamp ($V_4$) | Expected Result | Actual Result | Status |
| :---: | :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| **TC-ECT-WN01** | `2W` ($VEC_{1.1}$) | `confirmed` ($VEC_{2.1}$) | `Bearer admin123` ($VEC_{3.1}$) | $now + 1\text{h}$ ($VEC_{4.2}$) | Booking confirmed, slot `reserved` | 201 Created | PASS |
| **TC-ECT-WN02** | `4W` ($VEC_{1.2}$) | `checked_in` ($VEC_{2.2}$) | `Bearer admin123` ($VEC_{3.1}$) | $now$ ($VEC_{4.1}$) | Walk-in success, slot `occupied` | 201 Created | PASS |
| **TC-ECT-WN03** | `EV` ($VEC_{1.3}$) | `completed` ($VEC_{2.3}$) | `Bearer admin123` ($VEC_{3.1}$) | $now - 2\text{h}$ ($VEC_{4.1}$) | Session closed, slot `available` | 200 OK | PASS |
| **TC-ECT-WN04** | `Disabled` ($VEC_{1.4}$) | `expired` ($VEC_{2.4}$) | `Bearer admin123` ($VEC_{3.1}$) | $now - 30\text{m}$ ($VEC_{4.1}$) | Scheduler marks expired, slot freed | 200 OK | PASS |

---

## 4. Strong Normal (SN) Test Suite (Exhaustive Combinations)

Representative Cartesian cross-section across Categories and Statuses:

| Test ID | Category ($V_1$) | Target Status ($V_2$) | Operational Scenario | Expected Behavior | Status |
| :---: | :---: | :---: | :--- | :--- | :---: |
| **TC-ECT-SN01** | `2W` | `confirmed` $\to$ `checked_in` | 2-Wheeler driver scans QR at gate | Gate unlocks, slot occupied | PASS |
| **TC-ECT-SN02** | `2W` | `checked_in` $\to$ `completed` | 2-Wheeler driver exits after 2 hrs | Charged ₹25.00 min fee, slot freed | PASS |
| **TC-ECT-SN03** | `4W` | `confirmed` $\to$ `checked_in` | 4-Wheeler driver scans QR at gate | Gate unlocks, slot occupied | PASS |
| **TC-ECT-SN04** | `4W` | `checked_in` $\to$ `completed` | 4-Wheeler driver exits after 3 hrs | Charged ₹60.00, slot freed | PASS |
| **TC-ECT-SN05** | `EV` | `confirmed` $\to$ `checked_in` | EV driver plugs in at charging slot | Gate unlocks, slot occupied | PASS |
| **TC-ECT-SN06** | `EV` | `checked_in` $\to$ `completed` | EV driver exits after 4 hrs | Charged ₹60.00, slot freed | PASS |
| **TC-ECT-SN07** | `Disabled` | `confirmed` $\to$ `checked_in` | Accessible slot check-in | Gate unlocks, slot occupied | PASS |
| **TC-ECT-SN08** | `Disabled` | `checked_in` $\to$ `completed` | Accessible driver exits after 1 hr | Charged ₹25.00 min fee, slot freed | PASS |

---

## 5. Weak Robust (WR) Test Suite (Single Invalid Partition)

| Test ID | Test Target | Input Values | Injected Fault | Expected Result | Actual Result | Status | Defect Ref |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **TC-ECT-WR01** | Vehicle Category | `category="TRUCK"` ($IEC_{1.1}$) | Unsupported vehicle type | 400 Bad Request: Unsupported category | 400 / Filter returns empty | PASS | — |
| **TC-ECT-WR02** | Vehicle Category | `category=""` ($IEC_{1.2}$) | Empty category parameter | 400 Bad Request: Category required | 400 Bad Request | PASS | — |
| **TC-ECT-WR03** | Booking Status | `status="refunded"` ($IEC_{2.1}$) | Non-existent status filter | Query returns empty list `[]` | Returns `[]` | PASS | — |
| **TC-ECT-WR04** | Admin Auth Token | `Authorization="Bearer wrong123"` ($IEC_{3.1}$) | Invalid secret token | 401 Unauthorized: Invalid credentials | 401 Unauthorized | PASS | — |
| **TC-ECT-WR05** | Admin Auth Scheme | `Authorization="admin123"` ($IEC_{3.2}$) | Missing `Bearer` keyword | 401 Unauthorized: Malformed header | 401 Unauthorized | PASS | — |
| **TC-ECT-WR06** | Admin Auth Header | None ($IEC_{3.4}$) | Omitted Authorization header | 401 Unauthorized | 401 Unauthorized | PASS | — |
| **TC-ECT-WR07** | Arrival Timestamp | `arrival_time="yesterday"` ($IEC_{4.2}$) | Non-ISO string format | 400 Bad Request: Invalid timestamp | 500 Unhandled Exception | **FAIL** | DEF-002 |
| **TC-ECT-WR08** | Returning Vehicle | `vehicle_number="KA-05-TEST-9999"` | Re-booking completed vehicle | 201 Created (New reservation) | 400 "Vehicle already exists" | **FAIL** | DEF-001 |

---

## 6. Strong Robust (SR) Test Suite (Multiple Fault Injections)

| Test ID | Category ($V_1$) | Auth Header ($V_3$) | Arrival Timestamp ($V_4$) | Expected Error Handling | Actual Result | Status |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| **TC-ECT-SR01** | `TRUCK` ($IEC_{1.1}$) | `None` ($IEC_{3.4}$) | `"not-a-date"` ($IEC_{4.2}$) | Graceful 401 / 400 rejection; no DB writes | 401 Unauthorized | PASS |
| **TC-ECT-SR02** | `""` ($IEC_{1.2}$) | `"Bearer bad"` ($IEC_{3.1}$) | Past date ($IEC_{4.1}$) | 401 Unauthorized precedes validation | 401 Unauthorized | PASS |
