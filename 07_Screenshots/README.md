# Test Execution & Application Evidence Screenshots

This directory contains authentic screenshots captured during testing of the deployed **ParkSmart** application (Frontend: `http://127.0.0.1:3001` | Backend: `http://127.0.0.1:5000`).

---

## 1. Screenshot Index & Test Case Mappings

| Filename | Caption / Description | Mapped Test Case ID | Mapped Requirement |
| :--- | :--- | :---: | :---: |
| **`01_landing_page.png`** | ParkSmart landing portal with urban command center branding and navigation | TC-UI-01, TC-EX-032 | Overall UX |
| **`02_driver_slot_map_available.png`** | Driver live slot grid rendering all 100 configured parking bays | TC-EX-001, TC-EX-033 | FR-01, FR-02 |
| **`03_slot_filtering_ev.png`** | Real-time category filtering showing only 15 Electric Vehicle (EV) slots | TC-EX-004, TC-EX-034 | FR-01, FR-02 |
| **`04_booking_modal_open.png`** | Advance booking dialog popup displaying slot selection and rate preview | TC-EX-006, TC-DT-01 | FR-03 |
| **`05_booking_modal_filled.png`** | Booking modal populated with test data (driver name, vehicle plate, category) | TC-EX-006, TC-BVA-23 | FR-03 |
| **`06_qr_ticket_generated.png`** | Digital token generation displaying base64 QR payload and booking confirmation | TC-EX-006, TC-ECT-05 | FR-08 |
| **`07_checkin_success.png`** | Gate check-in verification interface with token entry and confirmation | TC-EX-014, TC-STT-04 | FR-09 |
| **`08_checkout_bill_summary.png`** | Checkout invoice computation displaying metered duration, rate, and fee | TC-EX-017, TC-DT-05 | FR-10 |
| **`09_admin_login.png`** | Admin command center login prompt with Bearer authentication challenge | TC-EX-023, TC-ECT-06 | FR-11 |
| **`10_admin_dashboard_analytics.png`** | Admin dashboard displaying occupancy rate, today's revenue, and active sessions | TC-EX-026, TC-INT-03 | FR-13 |
| **`11_admin_slot_management.png`** | Admin slot management table with status controls and manual force-release | TC-EX-027, TC-INT-02 | FR-12 |
| **`12_admin_rate_settings.png`** | Admin billing tab displaying dynamic pricing rules and minimum charge floors | TC-EX-028, TC-INT-02 | FR-10, FR-12 |
| **`13_automated_pytest_execution.png`** | Terminal screenshot of automated Pytest suite (29/29 passed) and mutation report | TC-EX-037 to TC-EX-048 | Automation |
| **`14_defect_evidence_bva_validation.png`** | Defect reproduction evidence capturing slot reservation conflict | TC-EX-021, DEF-004 | Defects |
