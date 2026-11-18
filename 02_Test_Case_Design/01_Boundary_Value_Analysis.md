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
| **TC-BVA-01** | $-1$ min | Robust $Min^-$ | Check-in allowed; reservation remains confirmed | Allowed | PASS | - |
| **TC-BVA-02** | $0$ min | Boundary $Min$ | Check-in successful; slot transitions to occupied | Allowed | PASS | - |
| **TC-BVA-03** | $1$ min | Boundary $Min^+$ | Check-in successful | Allowed | PASS | - |
| **TC-BVA-04** | $7.5$ min | Nominal $Nom$ | Check-in successful; hold timer displays ~7.5m remaining | Allowed | PASS | - |
| **TC-BVA-05** | $14$ min | Boundary $Max^-$ | Check-in successful; urgent grace alert shown | Allowed | PASS | - |
| **TC-BVA-06** | $15$ min | Boundary $Max$ | Expiry trigger boundary; scheduler marks expired if executed | Auto-released | PASS | - |
| **TC-BVA-07** | $16$ min | Robust $Max^+$ | Check-in rejected; slot released to `available` | Check-in blocked | PASS | - |
| **TC-BVA-08** | $14\text{m }59\text{s}$ | High-Precision $Max^-$ | Check-in allowed ($now < expiry$) | Allowed | PASS | - |
| **TC-BVA-09** | $15\text{m }01\text{s}$ | High-Precision $Max^+$ | Check-in rejected ($now \ge expiry$) | Rejected | PASS | - |

---

## 3. Test Domain 2: Parking Duration & Dynamic Billing Calculation
* **Specification:** Parking fee is calculated as:
  $$\text{Amount Charged} = \max(\text{MinFloorCharge}, \text{round}(\text{DurationHours} \times \text{HourlyRate}, 2))$$
* **Hourly Rate ($\text{Rate}$):** Category 4W = ₹20.0/hr.
