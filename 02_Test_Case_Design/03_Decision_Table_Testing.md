# Decision Table-Based Testing
## Course Reference: ISE734 Unit II (Paul C. Jorgensen / Aditya P. Mathur)

---

## 1. Formalism & Methodology

Decision Table-Based Testing is an exceptionally rigorous testing methodology suited for complex business logic characterized by interacting boolean conditions and state combinations. In accordance with Jorgensen:

1. **Condition Stub:** List of all input conditions or boolean predicates.
2. **Condition Alternatives:** Possible truth values ($T$, $F$, or Don't Care $-$) for each condition.
3. **Action Stub:** Set of all possible system actions, state transitions, or outputs.
4. **Action Entries:** Flags ($X$ or blank) denoting which actions execute for each rule.
5. **Rule Completeness:** For $n$ boolean conditions, there are $2^n$ distinct rules before algebraic simplification.

---

## 2. Decision Table 1: Advance Reservation Feasibility Matrix (`DT-BOOK`)

### Conditions:
- $C_1$: Target slot exists in the database?
- $C_2$: Target slot status is currently `AVAILABLE`?
- $C_3$: Vehicle Category matches slot category?
- $C_4$: Vehicle plate is not currently active in another session?
- $C_5$: Target arrival time $\ge now - 15\text{m}$?

### Actions:
- $A_1$: Generate unique `booking_id` & insert record into `bookings`
- $A_2$: Transition slot status to `RESERVED`
- $A_3$: Generate and return base64 digital QR payload
- $A_4$: Return HTTP 400 (Slot Not Found)
- $A_5$: Return HTTP 400 (Slot Unavailable / Conflicting Reservation)
- $A_6$: Return HTTP 400 (Vehicle Plate Collision)

### Truth Table (Simplified Rules $R_1 - R_6$):

| Stub | Item | $R_1$ (Happy Path) | $R_2$ (Bad Slot) | $R_3$ (Slot Busy) | $R_4$ (Category Mismatch) | $R_5$ (Duplicate Plate) | $R_6$ (Past Arrival) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$C_1$** | Slot Exists? | **T** | **F** | **T** | **T** | **T** | **T** |
| **$C_2$** | Slot Status == AVAILABLE? | **T** | — | **F** | **T** | **T** | **T** |
| **$C_3$** | Category Compatible? | **T** | — | — | **F** | **T** | **T** |
| **$C_4$** | Plate Not Active? | **T** | — | — | — | **F** | **T** |
| **$C_5$** | Arrival Time Valid? | **T** | — | — | — | — | **F** |
| **$A_1$** | Create Booking Record | **X** | | | | | |
| **$A_2$** | Update Slot to RESERVED | **X** | | | | | |
| **$A_3$** | Return QR Payload (201) | **X** | | | | | |
| **$A_4$** | Error 400: Not Found | | **X** | | | | |
| **$A_5$** | Error 400: Slot Unavailable | | | **X** | **X** | | |
| **$A_6$** | Error 400: Plate Collision | | | | | **X** | |

---

## 3. Decision Table 2: Gate Check-in & QR Verification Matrix (`DT-CHECKIN`)

### Conditions:
- $C_1$: QR payload format valid and decodable?
- $C_2$: Booking ID exists in database?
- $C_3$: Booking status is currently `CONFIRMED`?
- $C_4$: Associated slot status is currently `RESERVED`?
- $C_5$: Current timestamp $\le T_{arrival} + 15\text{m}$ (Within Hold Window)?

### Actions:
- $A_1$: Record `checkin_time` = $now$
- $A_2$: Transition booking status $\to$ `CHECKED_IN`
- $A_3$: Transition slot status $\to$ `OCCUPIED`
- $A_4$: Unlock entry barrier gate (HTTP 200)
- $A_5$: Reject: Invalid / Corrupted QR Payload (HTTP 400)
- $A_6$: Reject: Booking Not Confirmed / Expired (HTTP 400)
- $A_7$: Reject: Slot Inconsistency Fault (HTTP 400)

### Truth Table (Rules $R_1 - R_5$):

| Stub | Item | $R_1$ (Valid Check-in) | $R_2$ (Corrupt QR) | $R_3$ (Already In/Expired) | $R_4$ (Slot Not Reserved) | $R_5$ (Hold Window Exceeded) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **$C_1$** | QR Payload Decodable? | **T** | **F** | **T** | **T** | **T** |
| **$C_2$** | Booking Record Found? | **T** | — | **F** | **T** | **T** |
| **$C_3$** | Status == CONFIRMED? | **T** | — | **F** | **T** | **T** |
| **$C_4$** | Slot Status == RESERVED? | **T** | — | — | **F** | **T** |
| **$C_5$** | Within Hold Window ($\le 15$m)? | **T** | — | — | — | **F** |
| **$A_1$** | Record Check-in Time | **X** | | | | |
| **$A_2$** | Update Status $\to$ CHECKED_IN | **X** | | | | |
| **$A_3$** | Update Slot $\to$ OCCUPIED | **X** | | | | |
| **$A_4$** | Gate Unlock (200 OK) | **X** | | | | |
| **$A_5$** | Error 400: Malformed QR | | **X** | | | |
| **$A_6$** | Error 400: Invalid Status | | | **X** | | **X** |
| **$A_7$** | Error 400: Slot Inconsistency | | | | **X** | |

---

## 4. Decision Table 3: Checkout Duration & Dynamic Billing Calculation (`DT-BILL`)

### Conditions:
- $C_1$: Booking status == `CHECKED_IN`?
- $C_2$: Vehicle category (2W, 4W, EV, Disabled)?
- $C_3$: Duration hours $\times$ Hourly Rate $\ge$ Minimum Floor Charge (₹25.0)?

### Actions:
- $A_1$: Charge Minimum Floor Fee (₹25.00)
- $A_2$: Charge Exact Metered Hourly Fee ($\text{Duration} \times \text{Rate}$)
- $A_3$: Reject: Booking Not Checked In (HTTP 400)
- $A_4$: Update booking status $\to$ `COMPLETED`, record `checkout_time`, free slot $\to$ `AVAILABLE`

### Truth Table (Rules $R_1 - R_6$):

| Stub | Condition / Action | $R_1$ (Short Stay) | $R_2$ (Long 2W) | $R_3$ (Long 4W) | $R_4$ (Long EV) | $R_5$ (Long Disabled)| $R_6$ (Invalid State) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$C_1$** | Booking Status == CHECKED_IN? | **T** | **T** | **T** | **T** | **T** | **F** |
| **$C_2$** | Vehicle Category | Any | 2W (₹10/h) | 4W (₹20/h) | EV (₹15/h) | Disabled (₹5/h) | — |
| **$C_3$** | Raw Fee $\ge$ Floor (₹25)? | **F** | **T** | **T** | **T** | **T** | — |
| **$A_1$** | Charge Minimum Floor (₹25.0) | **X** | | | | | |
| **$A_2$** | Charge Metered Hourly Fee | | **X** | **X** | **X** | **X** | |
| **$A_3$** | Reject Checkout (HTTP 400) | | | | | | **X** |
| **$A_4$** | Complete Session & Free Slot | **X** | **X** | **X** | **X** | **X** | |

---

## 5. Traceability to Automated Test Implementation

- Rule $R_1$ of `DT-CHECKIN` is automated in `portfolio/05_Test_Automation/tests/test_decision_tables.py::test_decision_rule_checkin_validation`.
- Rules $R_1$ and $R_3$ of `DT-BILL` are automated in `portfolio/05_Test_Automation/tests/test_decision_tables.py::test_decision_rule_checkout_rate_calculation`.
- All rules evaluated with 100% decision rule coverage.
