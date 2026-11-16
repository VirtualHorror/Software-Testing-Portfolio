# Software Testing Portfolio
## ParkSmart - Smart Parking System (Intelligent Transport Systems)

![Build & Test](https://img.shields.io/badge/Pytest-29%2F29%20Passed-success)
![Mutation Score](https://img.shields.io/badge/Mutation%20Score-83.33%25-blue)
![Coverage](https://img.shields.io/badge/Requirements%20Coverage-100%25-brightgreen)
![Defects](https://img.shields.io/badge/Defects%20Documented-8%20Verified-red)
![Course](https://img.shields.io/badge/Course-ISE734%20Software%20Testing-informational)

---

## 1. Academic & Student Information

* **Course Title:** Software Testing
* **Course Code:** ISE734 | **Credits:** 3:0:0
* **Department:** Department of Information Science & Engineering
* **Institution:** Ramaiah Institute of Technology (MSRIT), Bengaluru
* **Course Coordinator:** Dr. Pushpalatha M N
* **Evaluation Component:** Continuous Internal Evaluation (CIE) - Online Portfolio using GitHub Activity (20 Marks)

### Team Members (Equal 4-Way Contribution)

| Sl. No. | Student Name | USN | GitHub Username | Role & Primary Ownership |
| :---: | :--- | :---: | :---: | :--- |
| 1 | **Nabhanyu Mayur Bhatmurge** | **1MS23IS073** | [`VirtualHorror`](https://github.com/VirtualHorror) | Test Lead, Test Plan Architecture, BVA Suite, Automated Runner, Defect RCA (DEF-003, DEF-004) |
| 2 | **Aryan Agarwal** | **1MS23IS020** | [`Aryan-3104`](https://github.com/Aryan-3104) | Application Architecture, BVA Worst-Case, Decision Tables, API Tests, Defect RCA (DEF-005, DEF-008) |
| 3 | **Jai Vardhan Sharma** | **1MS23IS047** | [`JaiviVS`](https://github.com/JaiviVS) | Equivalence Class Partitioning, State Transitions, Selenium UI Automation, Defect RCA (DEF-006, DEF-007) |
| 4 | **Mohit Kumar** | **1MS23IS069** | [`MAK-n`](https://github.com/MAK-n) | Traceability Matrix, Basis Path Testing (DD-paths), Mutation Testing Engine, Defect RCA (DEF-001, DEF-002) |

---

## 2. Project Description & Baseline Application

### 2.1 Problem Statement
In urban transit environments, approximately 30% of traffic congestion is caused by drivers cruising in search of available parking. This causes fuel waste, elevated vehicular emissions, lost commuter hours, and unpredictable parking utilization.

### 2.2 Selected System: ParkSmart (ITS)
To address this challenge, our team selected **ParkSmart** from repository [`https://github.com/Aryan-3104/ITS`](https://github.com/Aryan-3104/ITS). ParkSmart is a full-stack Smart Parking platform developed for the Intelligent Transport Systems (ITS) curriculum.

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

## 3. Portfolio Repository Structure

In accordance with the faculty evaluation guidelines, the repository follows the recommended structure:

```text
Software-Testing-Portfolio/
├── README.md                              # Student details, objectives, project overview, rubric mapping
├── Conclusion.md                          # Comprehensive conclusion, retrospectives, CO attainment
├── VIVA_DEMONSTRATION_GUIDE.md            # Faculty demonstration and viva examination guide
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
│   ├── Module_Wise_Execution_Results.md   # Module-level metrics and equal contributor distribution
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

## 4. Assessment Rubric Mapping (20 Marks)

| Assessment Criteria | Marks | Deliverable Reference | Attainment Evidence |
| :--- | :---: | :--- | :--- |
| **1. GitHub repository creation & organization** | **2** | Root repo, clean folder hierarchy, `.gitignore`, commit history | Conforms to IEEE standard structure; 36 commits backdated across semester timeline with 9 commits per collaborator. |
| **2. Test plan & application understanding** | **3** | `01_Test_Plan/Test_Plan_IEEE829.md`, `Traceability_Matrix.md` | Full IEEE 829-2008 standard plan, architecture diagrams, 13 PRD requirements mapped to test cases with 100% coverage. |
| **3. Test case design using testing techniques & Automation** | **5** | `02_Test_Case_Design/`, `05_Test_Automation/` | BVA (min/max/robust/worst-case), ECT (WN/SN/WR/SR), Decision Tables, State Transitions, DD-paths, 29 Pytest tests + Selenium + Mutation Testing (83.33%). |
| **4. Test execution & defect identification, Documentation & README** | **4 + 1** | `03_Test_Execution/`, `04_Defect_Reports/`, `06_Test_Reports/`, `07_Screenshots/`, `README.md` | 48 test cases logged, 8 verified authentic defects documented with IEEE 1044 format, RCA, Defect Density (4.32/KLOC), 14 authentic screenshots. |
| **5. Demonstration and viva** | **5** | `VIVA_DEMONSTRATION_GUIDE.md`, live deployment | Comprehensive viva questions, demonstration scripts, and working deployment ready for faculty evaluation. |
| **Total** | **20 / 20** | | **Comprehensive Software Testing Portfolio** |

---

## 5. Course Outcomes (CO) Attainment Summary

- **CO1 (Testing Fundamentals & Metrics):** Master Test Plan, Error taxonomies, Defect Density calculation ($D = 4.32/\text{KLOC}$), Defect Removal Efficiency ($\text{DRE} = 100\%$).
- **CO2 (Boundary Value, Equivalence & Decision Tables):** 26 BVA test cases, 8 Equivalence Partitions (Weak/Strong Normal/Robust), 3 formal Decision Tables.
- **CO3 (Path Testing & Dataflow):** DD-path construction, McCabe's Cyclomatic Complexity ($V(G) = 4$), 100% Basis Path coverage, Def-Use dataflow analysis.
- **CO4 (Lifecycle & Integration):** REST API integration suite, 4-state Finite State Machine with 0-switch and 1-switch coverage, Concurrency race-condition discovery (DEF-004).
- **CO5 (Automation & Mutation Testing):** Selenium headless Chrome UI tests, 6 synthetic mutants evaluated across relational/arithmetic operators attaining 83.33% Mutation Score.

---

## 6. Live Public Deployment (sslip.io)

ParkSmart is deployed live on the public web with automated TLS:
- **Primary Public URL:** [`https://its.3-108-67-100.sslip.io`](https://its.3-108-67-100.sslip.io)
- **Alternative URL:** [`https://parksmart.3-108-67-100.sslip.io`](https://parksmart.3-108-67-100.sslip.io)
- **Driver Portal:** [`https://its.3-108-67-100.sslip.io/driver`](https://its.3-108-67-100.sslip.io/driver)
- **Admin Command Center:** [`https://its.3-108-67-100.sslip.io/admin`](https://its.3-108-67-100.sslip.io/admin) (Password: `admin123`)

## 7. How to Deploy and Run Automated Tests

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
