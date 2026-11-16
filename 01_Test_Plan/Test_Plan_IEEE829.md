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
