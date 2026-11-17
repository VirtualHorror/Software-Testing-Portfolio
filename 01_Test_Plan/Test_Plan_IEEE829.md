# Master Software Test Plan (IEEE 829-2008 Standard)
## Project: ParkSmart - Smart Parking System

---

### Document Control & Metadata
* **Document Identifier:** STP-ISE734-PARKSMART-01
* **Course:** Software Testing (Course Code: ISE734 | Credits: 3:0:0)
* **Academic Institution:** Department of Information Science & Engineering, Ramaiah Institute of Technology
* **Course Faculty:** Ms. Kavya K S (Assistant Professor)
* **Baseline Application Under Test (AUT):** ParkSmart Smart Parking System (`https://github.com/Aryan-3104/ITS`)
* **Revision:** v1.2 (Final Release)

---

## 1. Introduction & Executive Summary

ParkSmart is an end-to-end Smart Parking platform Urban traffic studies indicate that over 30% of metropolitan congestion is directly attributable to drivers searching for available parking. ParkSmart addresses this challenge through a multi-tiered architecture providing:
- Real-time slot visibility across four vehicle classifications: Two-Wheeler (2W), Four-Wheeler (4W), Electric Vehicle (EV), and Differently-Abled (Disabled).
- Advance reservation mechanisms with an automated 15-minute hold-window auto-release daemon.
- Digital token generation via cryptographically encodable QR payload strings for touchless check-in and check-out.
- Dynamic duration-based rate computation with minimum charge floors.
- Predictive occupancy modeling using linear historical regression and heatmaps.
- Role-based Administrative Command Center for live slot overrides, manual force-release, rate reconfiguration, and audit logging.

This Test Plan defines the comprehensive verification and validation (V&V) strategy aligned with the **ISE734 Software Testing** syllabus, integrating concepts from Paul C. Jorgensen (*Software Testing: A Craftsman’s Approach*) and Aditya P. Mathur (*Foundations of Software Testing*).

---

## 2. System Architecture & Context

```mermaid
graph TD
    subgraph Client Tier
        UI_Driver["Driver Web App (React + Tailwind)"]
        UI_Admin["Admin Command Center (React + Recharts)"]
    end

    subgraph Service & API Tier
        API_GW["Flask REST API Engine (:5000)"]
        AUTH["Bearer Token Auth Guard"]
        SCHED["APScheduler Auto-Release Daemon (60s)"]
    end

    subgraph Core Business Services
        SVC_Slot["Slot Allocation Service"]
        SVC_Book["Booking & Reservation Service"]
        SVC_Rate["Dynamic Rate & Billing Engine"]
        SVC_Pred["Historical Prediction Service"]
        SVC_Analytics["Analytics & Heatmap Service"]
    end

    subgraph Persistence Tier
        DB[("SQLite Database (parksmart.db)")]
    end

    UI_Driver -->|Public API HTTP/JSON| API_GW
    UI_Admin -->|Admin API HTTP + Bearer Token| AUTH
    AUTH --> API_GW
    API_GW --> SVC_Slot
    API_GW --> SVC_Book
    API_GW --> SVC_Rate
    API_GW --> SVC_Pred
    API_GW --> SVC_Analytics
    SCHED -->|Interval Trigger| SVC_Book
    SVC_Slot --> DB
    SVC_Book --> DB
    SVC_Rate --> DB
    SVC_Pred --> DB
    SVC_Analytics --> DB
```

---

## 3. Test Items (Items in Scope)

The following modules of ParkSmart are subject to comprehensive testing:
1. **Module 1: Driver Slot Discovery & Navigation (`SLOT-DISC`)**
   - Live query of all 100 configured parking slots.
   - Category filtering: 30 2-Wheeler (2W), 50 4-Wheeler (4W), 15 EV charging, 5 Disabled slots.
   - Status reflection: `available`, `reserved`, `occupied`, `unavailable`.
2. **Module 2: Advance Reservation & Booking Lifecycle (`BOOK-LIFE`)**
   - Advance reservation with driver credentials, vehicle number, category, and target arrival time.
   - Walk-in immediate reservation.
   - 15-minute hold window countdown and cancellation policy (minimum 5 minutes before arrival).
3. **Module 3: Check-in / Check-out & QR Processing (`GATE-QR`)**
   - QR payload encoding and decoding (`booking_id`, `vehicle_number`).
   - Gate check-in verification transitioning slot status from `reserved` to `occupied`.
   - Gate checkout preview calculating parking duration and applying vehicle-specific minimum thresholds.
   - Checkout completion, simulated payment confirmation, and slot release back to `available`.
4. **Module 4: Background Auto-Release Daemon (`SCHED-REL`)**
   - APScheduler cron daemon executing every 60 seconds.
   - Querying unfulfilled reservations where current time exceeds `arrival_time + DEFAULT_HOLD_WINDOW`.
   - Reverting slot status to `available` and booking status to `expired`.
5. **Module 5: Dynamic Billing & Pricing Configuration (`BILL-CONF`)**
   - Category-specific hourly rates: 2W (₹10/hr), 4W (₹20/hr), EV (₹15/hr), Disabled (₹5/hr).
   - Minimum charge threshold enforcement (₹25.0 default floor).
   - Admin live updates synchronizing across all slots.
6. **Module 6: Admin Analytics & Security Command Center (`ADMIN-CTRL`)**
   - Bearer token authentication (`Bearer admin123`).
   - Occupancy rate calculations, today's revenue, active session counts.
   - Peak hour prediction based on occupancy snapshots.
   - Emergency manual slot force-release and force-assignment.
   - Session log filtering and completed booking pruning.

---

## 4. Features Not to be Tested (Out of Scope)
- Physical hardware barrier sensors, ultrasonic loop detectors, and IoT microcontrollers (simulated via software triggers).
- Native iOS/Android mobile operating system binaries (testing is conducted on responsive web interfaces).
- Commercial banking payment gateway integrations (Razorpay / Stripe) - transaction settlement is simulated in-engine.
- Multi-city distributed cluster networking (AUT is deployed in a single-instance containerized environment).

---

## 5. Testing Approach & Methodologies

The project applies a multi-layered testing strategy aligned with the **ISE734 course outcomes**:

### 5.1 Black-Box Testing Techniques (CO2 - Unit II)
1. **Boundary Value Analysis (BVA):**
   - Applied to reservation hold window (boundaries: 0m, 1m, 14m, 15m, 16m).
   - Applied to duration calculation (0.00 hrs, 0.01 hrs, 1.00 hrs, 23.99 hrs, 24.00 hrs).
   - Applied to slot index boundaries (Slot 1 to 100).
   - Minimum and maximum constraints on vehicle alphanumeric plates.
2. **Robustness Testing:**
   - Testing beyond defined boundaries ($Min - 1, Max + 1$): negative durations, slots index 0 and 101, negative pricing.
3. **Worst-Case Testing:**
   - Multi-dimensional combinatorial boundary testing across vehicle category, duration, and hold window.
4. **Equivalence Class Testing (ECT):**
   - Valid Equivalence Classes (VEC) and Invalid Equivalence Classes (IEC).
   - Test suites designed for:
     * Weak Normal (WN)
     * Strong Normal (SN)
     * Weak Robust (WR)
     * Strong Robust (SR)
5. **Decision Table-Based Testing:**
   - Cause-effect matrices covering complex business rules for booking conflict detection, check-in validation, and checkout surcharge computations.

### 5.2 White-Box Testing Techniques (CO3 - Unit III)
1. **Basis Path Testing:**
   - Construction of Decision-to-Decision (DD) paths for `BookingService.check_in()` and `BookingService.expire_old_bookings()`.
   - Calculation of McCabe's Cyclomatic Complexity:
     $$V(G) = E - N + 2P \quad \text{and} \quad V(G) = P + 1$$
   - Derivation of independent basis path test cases guaranteeing 100% statement and branch coverage.
2. **Dataflow Testing:**
   - Definition-Use (Def-Use) association analysis for variables `booking_id`, `slot_status`, and `amount_charged`.
   - Validation of DU-paths and all-uses criteria.

### 5.3 Integration, Lifecycle & TDD Testing (CO4 & CO5 - Units IV & V)
1. **Decomposition & Call-Graph Integration:**
   - Testing interfaces between Flask REST controllers, service logic layer, and SQLite database transactions.
2. **State Transition Testing:**
   - Verifying the 4-state finite state machine (`AVAILABLE`, `RESERVED`, `OCCUPIED`, `UNAVAILABLE`) with 0-switch and 1-switch coverage.
3. **Automated Regression & UI Testing:**
   - End-to-end automation with Pytest and headless Chrome Selenium WebDriver.
4. **Mutation Testing:**
   - Introducing deliberate syntactic mutations (ROR, AOR, CBR) into core billing and auto-release routines to measure test suite fault-detection capability (Mutation Score).

---

## 6. Pass/Fail Criteria

### Item Pass/Fail Criteria
- **Pass:** Expected result exactly matches actual output, HTTP status code conforms to specification, database state is mutated atomically without orphaned records.
- **Fail:** Status code mismatch, arithmetic discrepancy in billing, unhandled 500 internal server error, or state deadlock.
- **Blocked:** Test execution cannot proceed due to an upstream blocking defect.

### Suspension and Resumption Criteria
- **Suspension:** If >25% of test cases fail due to an unrecoverable database corruption or service crash, testing is suspended.
- **Resumption:** Testing resumes upon deployment of a verified hotfix and restoration of the clean baseline database.

---

## 7. Environmental Needs & Test Bed

| Component | Specification | Deployment Location |
| :--- | :--- | :--- |
| **Operating System** | Ubuntu Linux 24.04 LTS (x86_64) | Local Environment |
| **Runtime Engine** | Python 3.12.3 / Node.js v24.22.0 | System Path |
| **Backend Framework** | Flask 3.0.0, Werkzeug 3.1.9, APScheduler 3.10.4 | `http://127.0.0.1:5000` |
| **Frontend Framework** | React 18.2.0, Tailwind CSS, Axios, Lucide | `http://127.0.0.1:3001` / `https://parksmart.3-108-67-100.sslip.io` |
| **Database** | SQLite 3 (`parksmart.db`) | Local Disk File |
| **Automation Tools** | Pytest 9.2.0, Selenium 4.20+, Chrome Headless | Automated Virtual Runner |

---

## 8. Test Schedule & Milestones

| Milestone | Activity Description | Planned Window | Status |
| :---: | :--- | :---: | :---: |
| **M1** | Repository Setup, Application Deployment, and Architecture Mapping | 16-Nov-2026 | Completed |
| **M2** | Test Plan Formulation and Requirements Traceability Matrix | 17-Nov-2026 | Completed |
| **M3** | Black-Box Test Design (BVA, Robustness, Equivalence Partitioning) | 18-Nov-2026 | Completed |
| **M4** | Decision Tables, State Transitions, Basis Path and Cyclomatic Complexity | 19-Nov-2026 | Completed |
| **M5** | Automated Test Framework Development (Pytest, Selenium, Mutation) | 20-Nov - 21-Nov-2026 | Completed |
| **M6** | Test Execution, Defect Logging, Root Cause Analysis and Evidence Capture | 22-Nov - 23-Nov-2026 | Completed |
| **M7** | Test Summary Report, Metrics Dashboard, and Final Demonstration Ready | 24-Nov-2026 | Completed |
