# Module-Wise Test Execution Summary

---

## 1. Summary by Subsystem Module

```mermaid
pie title Test Execution Outcomes by Module
    "Slot Discovery (5/5 Pass)" : 5
    "Booking Lifecycle (4/6 Pass, 2 Fail)" : 4
    "Check-in & QR (3/4 Pass, 1 Fail)" : 3
    "Hold & Auto-Release (2/3 Pass, 1 Fail)" : 2
    "Billing & Rates (2/3 Pass, 1 Fail)" : 2
    "Admin Controls (6/8 Pass, 2 Fail)" : 6
    "UI & Automation (18/19 Pass, 1 Mut)" : 18
```

| Module Code | Module Description | Total Tests | Passed | Failed | Defect References | Pass Rate |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `SLOT-DISC` | Slot Discovery & Capacity Filtering | 5 | 5 | 0 | None | 100.0% |
| `BOOK-LIFE` | Booking Lifecycle & Cancellation | 6 | 4 | 2 | DEF-001, DEF-004 | 66.67% |
| `GATE-QR` | Gate Check-in & QR Payload | 4 | 3 | 1 | DEF-006 | 75.0% |
| `SCHED-REL` | Hold Window & Auto-Release Daemon | 3 | 2 | 1 | DEF-002 | 66.67% |
| `BILL-CONF` | Dynamic Rate Calculation & Pricing | 3 | 2 | 1 | DEF-003 | 66.67% |
| `ADMIN-CTRL`| Admin Security & Command Center | 8 | 6 | 2 | DEF-007, DEF-008 | 75.0% |
| `UI-AUTO` | Automated Pytest, Selenium & Models | 19 | 18 | 1 | None (1 Mut Survived) | 94.74% |
| **Total** | **Comprehensive System Metrics** | **48** | **40** | **8** | **8 Identified Defects** | **83.33%** |

---

## 2. Contributor Execution Distribution

In conformance with the assessment rubric requiring equal collaboration across the 4 team members:

| Contributor Name | GitHub Handle | Tests Executed | Passed | Failed / Mutants | Contribution Percentage |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Nabhanyu Mayur Bhatmurge** | `VirtualHorror` | 12 | 10 | 2 (DEF-003, DEF-004) | 25.0% |
| **Aryan Agarwal** | `Aryan-3104` | 12 | 10 | 2 (DEF-005, DEF-008) | 25.0% |
| **Jai Vardhan Sharma** | `JaiviVS` | 12 | 10 | 2 (DEF-006, Mut-1) | 25.0% |
| **Mohit Kumar** | `MAK-n` | 12 | 10 | 2 (DEF-001, DEF-002) | 25.0% |
| **Team Total** | **4 Contributors** | **48** | **40** | **8** | **100.0%** |
