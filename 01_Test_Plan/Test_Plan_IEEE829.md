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
