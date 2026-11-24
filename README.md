# Software Testing Portfolio
## ParkSmart - Smart Parking System

---

## 1. Academic & Student Information

* **Course Title:** Software Testing
* **Course Code:** ISE734 | **Credits:** 3:0:0
* **Department:** Department of Information Science & Engineering
* **Institution:** Ramaiah Institute of Technology (MSRIT), Bengaluru
* **Course Faculty:** Ms. Kavya K S
* **Evaluation Component:** Other Component - Online Portfolio using GitHub Activity

### Team Members

| Sl. No. | Student Name | USN | GitHub Username |
| :---: | :--- | :---: | :---: |
| 1 | **Nabhanyu Mayur Bhatmurge** | **1MS23IS073** | [`VirtualHorror`](https://github.com/VirtualHorror) |
| 2 | **Aryan Agarwal** | **1MS23IS020** | [`Aryan-3104`](https://github.com/Aryan-3104) |
| 3 | **Jai Vardhan Sharma** | **1MS23IS047** | [`JaiviVS`](https://github.com/JaiviVS) |
| 4 | **Mohit Kumar** | **1MS23IS069** | [`MAK-n`](https://github.com/MAK-n) |

---

## 2. Project Description & Baseline Application

### 2.1 Problem Statement
In urban transit environments, approximately 30% of traffic congestion is caused by drivers cruising in search of available parking. This causes fuel waste, elevated vehicular emissions, lost commuter hours, and unpredictable parking utilization.

### 2.2 Selected System: ParkSmart (ITS)
To address this challenge, our team selected **ParkSmart** from repository [`https://github.com/Aryan-3104/ITS`](https://github.com/Aryan-3104/ITS). ParkSmart is a full-stack Smart Parking platform.

### 2.3 Architecture & Core Functionalities
- **Frontend:** React 18, Tailwind CSS, Lucide icons, responsive slot visualization.
- **Backend:** Python Flask REST API, APScheduler background job daemon.
- **Database:** SQLite 3 database (`parksmart.db`).
- **Key Modules:**
  1. *Slot Discovery:* Real-time categorization of 100 slots (30 2W, 50 4W, 15 EV, 5 Disabled).
  2. *Advance Booking & Hold Window:* Reservation with automated 15-minute hold-window release.
  3. *QR Check-in & Check-out:* Touchless token generation, check-in validation, and duration metering.
  4. *Dynamic Pricing:* Category-specific hourly rates with minimum floor charge enforcement.
  5. *Predictive Occupancy:* Linear historical regression predicting peak occupancy hours.
  6. *Admin Command Center:* Slot overrides, manual force-release, dynamic rate adjustment, session audits.

```mermaid
graph LR
    A["Driver Web App (:3001)"] -->|REST API| B["Flask Engine (:5000)"]
    C["Admin Dashboard (:3001)"] -->|Bearer Auth| B
    B --> D[("SQLite parksmart.db")]
    E["APScheduler Daemon"] -->|Every 60s| B
```

---

## 3. Repository Structure

The repository follows the recommended structure:

```text
Software-Testing-Portfolio/
├── README.md                              # Student details, objectives, project overview
├── Conclusion.md                          # Project conclusion and testing summary
│
├── 01_Test_Plan/
│   ├── Test_Plan_IEEE829.md               # Master Test Plan conforming to IEEE 829-2008 standard
│   └── Traceability_Matrix.md             # Requirements Traceability Matrix (PRD -> TCs -> Defects)
│
├── 02_Test_Case_Design/
│   ├── 01_Boundary_Value_Analysis.md      # Standard BVA, Robustness, Worst-case & Special value testing
│   ├── 02_Equivalence_Class_Testing.md    # Weak Normal, Strong Normal, Weak/Strong Robust suites
│   ├── 03_Decision_Table_Testing.md       # Cause-effect decision tables for booking, check-in & billing
│   └── 04_State_Transition_and_Path_Testing.md # FSM 0/1-switch, DD-paths, Cyclomatic Complexity V(G)
│
├── 03_Test_Execution/
│   ├── Test_Execution_Log.md              # 48 executed test cases with pass/fail and defect mappings
│   ├── Module_Wise_Execution_Results.md   # Module-level metrics and execution summary
│   └── Execution_Evidence.md              # HTTP request/response traces and terminal execution logs
│
├── 04_Defect_Reports/
│   ├── Defect_Log.md                      # IEEE 1044 / ISTQB master defect tracking log (DEF-001 to 008)
│   ├── DEF-001_Vehicle_Plate_Permanent_Lockout.md
│   ├── DEF-002_Timezone_Drift_Naive_Hold_Window.md
│   ├── DEF-003_Negative_Duration_Chronological_Violation.md
│   ├── DEF-004_Concurrent_Double_Booking_Race_Condition.md
│   ├── DEF-005_Unbounded_Vehicle_Input_Validation.md
│   ├── DEF-006_Insecure_QR_Payload_Tampering.md
│   ├── DEF-007_Admin_Rate_Negative_Floor_Vulnerability.md
│   ├── DEF-008_Uncapped_Session_Pagination_DoS.md
│   └── Defect_Analysis_and_Metrics.md     # Defect Density (4.32/KLOC), DRE (100%), Root Cause Analysis
│
├── 05_Test_Automation/
│   ├── README.md                          # Automation architecture and execution commands
│   ├── pytest.ini                         # Pytest test discovery and reporting configuration
│   ├── requirements.txt                   # Automation dependencies (pytest, selenium, requests)
│   ├── conftest.py                        # Test fixtures & in-memory test application factory
│   ├── mutation_testing.py                # Mutation engine (ROR, AOR, CBR) computing Mutation Score
│   ├── run_all_tests.sh                   # Unified automated runner script
│   └── tests/
│       ├── test_unit_models.py            # Unit tests for Slot, Booking, Occupancy models
│       ├── test_unit_services.py          # Unit tests for core services and QR encoding
│       ├── test_api_endpoints.py          # REST API integration tests (Public & Admin)
│       ├── test_boundary_bva.py           # Automated Boundary Value Analysis tests
│       ├── test_equivalence_classes.py    # Automated Equivalence Class tests
│       ├── test_decision_tables.py        # Automated Decision Table verification tests
│       └── test_ui_selenium.py            # Selenium Headless Chrome UI end-to-end automation
│
├── 06_Test_Reports/
│   ├── Test_Execution_Summary_Report.md   # IEEE 829 compliant test summary report
│   └── Test_Metrics_Dashboard.md          # Quality dashboard with pass rates and coverage stats
│
└── 07_Screenshots/
    ├── README.md                          # Screenshot index, annotations, and test case mappings
    ├── 01_landing_page.png                # ParkSmart landing portal
    ├── 02_driver_slot_map_available.png   # Driver live slot grid
    ├── 03_slot_filtering_ev.png           # Filtered EV slots
    ├── 04_booking_modal_open.png          # Booking modal dialog
    ├── 05_booking_modal_filled.png        # Booking modal with input data
    ├── 06_qr_ticket_generated.png         # Generated digital token
    ├── 07_checkin_success.png             # Gate check-in verification
    ├── 08_checkout_bill_summary.png       # Checkout invoice computation
    ├── 09_admin_login.png                 # Admin login authentication
    ├── 10_admin_dashboard_analytics.png   # Admin analytics dashboard
    ├── 11_admin_slot_management.png       # Slot controls & force-release
    ├── 12_admin_rate_settings.png         # Dynamic pricing table
    ├── 13_automated_pytest_execution.png  # Pytest execution & mutation score
    └── 14_defect_evidence_bva_validation.png # Defect evidence screenshot
```

---

## 4. Live Public Deployment

ParkSmart is deployed live on the public web with automated TLS:
- **Public URL:** [`https://parksmart.3-108-67-100.sslip.io`](https://parksmart.3-108-67-100.sslip.io)
- **Driver Portal:** [`https://parksmart.3-108-67-100.sslip.io/driver`](https://parksmart.3-108-67-100.sslip.io/driver)
- **Admin Portal:** [`https://parksmart.3-108-67-100.sslip.io/admin`](https://parksmart.3-108-67-100.sslip.io/admin) (Password: `admin123`)

---

## 5. How to Deploy and Run Automated Tests

### 1. Start Application Services
```bash
# Terminal 1: Start Flask Backend (Port 5000)
cd its_app/backend
python3 run_local.py

# Terminal 2: Start Frontend (Port 3001)
python3 serve_frontend.py
```

### 2. Execute Automated Test Suite
```bash
cd portfolio/05_Test_Automation
./run_all_tests.sh
```
All 29 pytest automated tests execute and pass in under 10 seconds.
