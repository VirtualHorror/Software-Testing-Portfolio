# Requirements Traceability Matrix (RTM)
## Project: ParkSmart - Smart Parking System (Course: ISE734)

The Requirements Traceability Matrix (RTM) establishes bidirectional traceability between Product Requirements (PRD), Functional Specifications, Designed Test Cases, Automated Test Scripts, Logged Defects, and Course Outcome (CO) mappings.

---

## 1. Traceability Matrix Table

| Req ID | Requirement Description | Module | Test Case ID | Test Technique | Automated Test Reference | Defect ID | Course Outcome |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **FR-01** | Real-time discovery of 100 parking slots by vehicle category (2W:30, 4W:50, EV:15, Disabled:5) | `SLOT-DISC` | TC-BVA-04, TC-ECT-01, TC-ECT-02 | BVA & Equivalence Partitioning | `test_get_slots`, `test_filter_slots_by_category` | - | CO1, CO2 |
| **FR-02** | Live slot status filtering (`available`, `reserved`, `occupied`, `unavailable`) | `SLOT-DISC` | TC-ECT-03, TC-STT-01 | Equivalence Partitioning & State Transition | `test_slot_service_queries`, `test_ui_filter_chips_interaction` | - | CO1, CO2 |
| **FR-03** | Advance slot reservation requiring driver name, vehicle plate, category, and target arrival | `BOOK-LIFE` | TC-BVA-05, TC-ECT-04, TC-DT-01 | BVA & Decision Table | `test_create_booking_missing_fields` | DEF-004 | CO2, CO4 |
| **FR-04** | Walk-in instant booking for drivers at entry gate | `BOOK-LIFE` | TC-DT-02, TC-STT-02 | Decision Table & State Transition | `test_decision_rule_checkin_validation` | DEF-001 | CO2, CO4 |
| **FR-05** | Reservation hold window enforcement (15 minutes grace period after arrival time) | `SCHED-REL` | TC-BVA-03, TC-DT-03 | Boundary Value Analysis | `test_bva_hold_window_exact_boundary` | DEF-002 | CO2 |
| **FR-06** | Cancellation window policy (prohibiting cancellation within 5 minutes of arrival) | `BOOK-LIFE` | TC-BVA-06, TC-DT-04 | Boundary Value Analysis & Decision Table | `test_api_endpoints.py` | DEF-002 | CO2, CO3 |
| **FR-07** | Automatic expiry and slot release of unclaimed reservations via background scheduler | `SCHED-REL` | TC-STT-03, TC-PATH-02 | State Transition & Basis Path | `test_bva_hold_window_exact_boundary`, `mutation_testing.py` | DEF-002 | CO3, CO4 |
