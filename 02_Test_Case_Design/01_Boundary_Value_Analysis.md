# Boundary Value Analysis (BVA), Robustness & Worst-Case Testing
## Course Reference: ISE734 Unit II (Paul C. Jorgensen / Aditya P. Mathur)

---

## 1. Theoretical Framework & Methodology

Boundary Value Analysis (BVA) is a black-box test design technique predicated on the historical observation that defects cluster at the extremes of input domains. In accordance with Paul C. Jorgensen's taxonomy (*Software Testing: A Craftsman’s Approach*):

1. **Standard BVA:** For an input variable defined on $[min, max]$, five testing points are evaluated:
   $$\{min, \; min^+, \; nom, \; max^-, \; max\}$$
2. **Robustness Testing:** Augments standard BVA by evaluating values immediately outside the valid domain ($min^-$, $max^+$) to test software fault tolerance and input validation:
   $$\{min^-, \; min, \; min^+, \; nom, \; max^-, \; max, \; max^+\}$$
3. **Worst-Case Testing:** Assumes multiple variables simultaneously take on boundary values (Cartesian product of boundary sets), generating $5^n$ test cases for $n$ variables ($7^n$ for robust worst-case).
4. **Special Value Testing:** Evaluates domain anomalies such as zero, negative values, leap seconds, null strings, and SQL injection delimiters.

---

## 2. Test Domain 1: Reservation Hold Window Grace Period
* **Specification:** A confirmed reservation is held for drivers for a default hold window of 15 minutes after the scheduled arrival time. If check-in does not occur within $[0, 15]$ minutes of arrival, the background scheduler expires the reservation.
* **Domain Interval:** $[0, 15]$ minutes.
* **Boundary Set (Minutes):**
  - $Min^- = -1$ (Negative elapsed time: Arrival is in the future)
  - $Min = 0$ (Vehicle arrives exactly at scheduled timestamp)
  - $Min^+ = 1$ (1 minute past arrival)
  - $Nom = 7.5$ (Midpoint grace period)
  - $Max^- = 14$ (14 minutes past arrival: 1 minute before expiry)
  - $Max = 15$ (15 minutes past arrival: exact boundary)
  - $Max^+ = 16$ (16 minutes past arrival: grace period exceeded)

### Test Case Specifications (Hold Window)

| Test ID | Elapsed Minutes | Boundary Classification | Expected System Behavior | Actual Result | Status | Defect Ref |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: |
| **TC-BVA-01** | $-1$ min | Robust $Min^-$ | Check-in allowed; reservation remains confirmed | Allowed | PASS | — |
| **TC-BVA-02** | $0$ min | Boundary $Min$ | Check-in successful; slot transitions to occupied | Allowed | PASS | — |
| **TC-BVA-03** | $1$ min | Boundary $Min^+$ | Check-in successful | Allowed | PASS | — |
| **TC-BVA-04** | $7.5$ min | Nominal $Nom$ | Check-in successful; hold timer displays ~7.5m remaining | Allowed | PASS | — |
| **TC-BVA-05** | $14$ min | Boundary $Max^-$ | Check-in successful; urgent grace alert shown | Allowed | PASS | — |
| **TC-BVA-06** | $15$ min | Boundary $Max$ | Expiry trigger boundary; scheduler marks expired if executed | Auto-released | PASS | — |
| **TC-BVA-07** | $16$ min | Robust $Max^+$ | Check-in rejected; slot released to `available` | Check-in blocked | PASS | — |
| **TC-BVA-08** | $14\text{m }59\text{s}$ | High-Precision $Max^-$ | Check-in allowed ($now < expiry$) | Allowed | PASS | — |
| **TC-BVA-09** | $15\text{m }01\text{s}$ | High-Precision $Max^+$ | Check-in rejected ($now \ge expiry$) | Rejected | PASS | — |

---

## 3. Test Domain 2: Parking Duration & Dynamic Billing Calculation
* **Specification:** Parking fee is calculated as:
  $$\text{Amount Charged} = \max(\text{min\_charge}, \; \text{round}(\text{duration\_hours} \times \text{hourly\_rate}, 2))$$
* **Hourly Rate ($\text{Rate}$):** Category 4W = ₹20.0/hr.
* **Minimum Charge ($\text{Floor}$):** ₹25.0 default floor.
* **Domain Interval (Hours):** $[0.0, 24.0]$ hours per daily parking session.

### Test Case Specifications (Duration & Billing)

| Test ID | Duration ($H$) | Formula Input | Expected Billing Calculation | Expected Fee (₹) | Actual Fee (₹) | Status | Defect Ref |
| :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| **TC-BVA-10** | $-0.5$ hr | Robust $Min^-$ | Negative duration rejected by validator | System error / 400 | ₹25.00 charged | **FAIL** | DEF-003 |
| **TC-BVA-11** | $0.00$ hr | Boundary $Min$ | Immediate checkout: $\max(25.0, 0 \times 20)$ | ₹25.00 | ₹25.00 | PASS | — |
| **TC-BVA-12** | $0.25$ hr (15m) | Boundary $Min^+$ | Short stay: $\max(25.0, 0.25 \times 20 = 5.0)$ | ₹25.00 | ₹25.00 | PASS | — |
| **TC-BVA-13** | $1.25$ hr | Breakeven Point | $1.25 \times 20 = 25.0$: exact equality with min_charge | ₹25.00 | ₹25.00 | PASS | — |
| **TC-BVA-14** | $1.26$ hr | Breakeven $Nom^+$ | $1.26 \times 20 = 25.20 > 25.0$: hourly rate takes effect | ₹25.20 | ₹25.20 | PASS | — |
| **TC-BVA-15** | $8.00$ hr | Nominal $Nom$ | Workday stay: $8.0 \times 20 = 160.0$ | ₹160.00 | ₹160.00 | PASS | — |
| **TC-BVA-16** | $23.99$ hr | Boundary $Max^-$ | Near 24h: $23.99 \times 20 = 479.80$ | ₹479.80 | ₹479.80 | PASS | — |
| **TC-BVA-17** | $24.00$ hr | Boundary $Max$ | Full 24h: $24.00 \times 20 = 480.00$ | ₹480.00 | ₹480.00 | PASS | — |
| **TC-BVA-18** | $25.00$ hr | Robust $Max^+$ | Multi-day overflow: $25.0 \times 20 = 500.00$ | ₹500.00 | ₹500.00 | PASS | — |

---

## 4. Test Domain 3: Slot Index Capacity Boundaries
* **Total Capacity:** 100 slots configured across 4 partitions:
  - 2-Wheeler: `2W-001` to `2W-030` ($N=30$)
  - 4-Wheeler: `4W-001` to `4W-050` ($N=50$)
  - EV Charging: `EV-001` to `EV-015` ($N=15$)
  - Differently-Abled: `D-001` to `D-005` ($N=5$)

### Boundary Evaluation Table

| Category | Lower Robust ($Min^-$) | Lower Boundary ($Min$) | Upper Boundary ($Max$) | Upper Robust ($Max^+$) | Verification Method |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **2-Wheeler (2W)** | `2W-000` (404 Not Found) | `2W-001` (Valid, Available) | `2W-030` (Valid, Available) | `2W-031` (404 Not Found) | API GET & DB Query |
| **4-Wheeler (4W)** | `4W-000` (404 Not Found) | `4W-001` (Valid, Available) | `4W-050` (Valid, Available) | `4W-051` (404 Not Found) | API GET & DB Query |
| **Electric Vehicle (EV)**| `EV-000` (404 Not Found) | `EV-001` (Valid, Available) | `EV-015` (Valid, Available) | `EV-016` (404 Not Found) | API GET & DB Query |
| **Differently-Abled (D)**| `D-000` (404 Not Found) | `D-001` (Valid, Available) | `D-005` (Valid, Available) | `D-006` (404 Not Found) | API GET & DB Query |

---

## 5. Test Domain 4: Vehicle Number Input Boundary & Robustness
* **Specification:** Standard Indian vehicle license plates follow format `SS-NN-XX-NNNN` (e.g., `KA-01-MJ-2026`, string length 13).
* **Length Domain:** $[6, 15]$ characters.

| Test ID | Input String | String Length | Classification | Expected Result | Actual Result | Status | Defect Ref |
| :---: | :--- | :---: | :--- | :--- | :--- | :---: | :---: |
| **TC-BVA-19** | `""` (Empty) | 0 | Robust $Min^-$ | 400 Bad Request: Missing vehicle number | 400 Bad Request | PASS | — |
| **TC-BVA-20** | `"K"` | 1 | Robust $Min^-$ | 400 Bad Request: Invalid format | Accepted (201 Created) | **FAIL** | DEF-005 |
| **TC-BVA-21** | `"KA-01"` | 5 | Boundary $Min^-$ | 400 Bad Request: Incomplete plate | Accepted (201 Created) | **FAIL** | DEF-005 |
| **TC-BVA-22** | `"KA-01-A-1"` | 9 | Lower Valid $Min$ | 201 Created | 201 Created | PASS | — |
| **TC-BVA-23** | `"KA-04-NB-1073"` | 13 | Nominal $Nom$ | 201 Created | 201 Created | PASS | — |
| **TC-BVA-24** | `"KA-53-TRAIL-9999"`| 17 | Upper Valid $Max$ | 201 Created | 201 Created | PASS | — |
| **TC-BVA-25** | `"KA-01-" + "A"*500` | 506 | Robust $Max^+$ | 400 Bad Request: String length exceeded | Accepted (201 Created) | **FAIL** | DEF-005 |
| **TC-BVA-26** | `"' OR 1=1;--"` | 13 | Special Value (SQLi) | Sanitized parameterized insert / No injection | Safe (Parameterized query) | PASS | — |

---

## 6. Worst-Case Combinatorial Testing Suite

Combinatorial interaction testing between **Vehicle Category** (4 levels: 2W, 4W, EV, Disabled) and **Duration Boundaries** (3 levels: $Min=0\text{h}$, $Nom=4\text{h}$, $Max=24\text{h}$):

| Test ID | Category | Hourly Rate (₹) | Duration ($H$) | Formula Computation | Expected Fee (₹) | Actual Fee (₹) | Status |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **TC-WC-01** | 2W | 10.0 | 0.0 | $\max(25.0, 0.0 \times 10.0)$ | ₹25.00 | ₹25.00 | PASS |
| **TC-WC-02** | 2W | 10.0 | 4.0 | $\max(25.0, 4.0 \times 10.0)$ | ₹40.00 | ₹40.00 | PASS |
| **TC-WC-03** | 2W | 10.0 | 24.0 | $\max(25.0, 24.0 \times 10.0)$ | ₹240.00 | ₹240.00 | PASS |
| **TC-WC-04** | 4W | 20.0 | 0.0 | $\max(25.0, 0.0 \times 20.0)$ | ₹25.00 | ₹25.00 | PASS |
| **TC-WC-05** | 4W | 20.0 | 4.0 | $\max(25.0, 4.0 \times 20.0)$ | ₹80.00 | ₹80.00 | PASS |
| **TC-WC-06** | 4W | 20.0 | 24.0 | $\max(25.0, 24.0 \times 20.0)$ | ₹480.00 | ₹480.00 | PASS |
| **TC-WC-07** | EV | 15.0 | 0.0 | $\max(25.0, 0.0 \times 15.0)$ | ₹25.00 | ₹25.00 | PASS |
| **TC-WC-08** | EV | 15.0 | 4.0 | $\max(25.0, 4.0 \times 15.0)$ | ₹60.00 | ₹60.00 | PASS |
| **TC-WC-09** | EV | 15.0 | 24.0 | $\max(25.0, 24.0 \times 15.0)$ | ₹360.00 | ₹360.00 | PASS |
| **TC-WC-10** | Disabled | 5.0 | 0.0 | $\max(25.0, 0.0 \times 5.0)$ | ₹25.00 | ₹25.00 | PASS |
| **TC-WC-11** | Disabled | 5.0 | 4.0 | $\max(25.0, 4.0 \times 5.0)$ | ₹25.00 | ₹25.00 | PASS |
| **TC-WC-12** | Disabled | 5.0 | 24.0 | $\max(25.0, 24.0 \times 5.0)$ | ₹120.00 | ₹120.00 | PASS |
