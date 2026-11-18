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
