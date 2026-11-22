# Master Test Execution Summary Report (IEEE 829 Standard)
## Project: ParkSmart - Smart Parking System | Course Code: ISE734

---

### 1. Document Control & Identification
* **Document Identifier:** TSR-ISE734-PARKSMART-FINAL
* **Course:** Software Testing (ISE734) | Department of ISE, Ramaiah Institute of Technology
* **Evaluation Scheme:** Continuous Internal Evaluation (CIE) - 20 Marks Portfolio
* **Course Coordinator:** Dr. Pushpalatha M N
* **Date of Evaluation:** 24-November-2026
* **Test Engineering Team:**
  - Nabhanyu Mayur Bhatmurge (USN: 1MS23IS073 | `VirtualHorror`)
  - Aryan Agarwal (USN: 1MS23IS020 | `Aryan-3104`)
  - Jai Vardhan Sharma (USN: 1MS23IS047 | `JaiviVS`)
  - Mohit Kumar (USN: 1MS23IS069 | `MAK-n`)

---

## 2. Executive Summary & Purpose

This Test Execution Summary Report provides a formal synthesis of testing activities conducted on **ParkSmart (Smart Parking System)**, an Intelligent Transport Systems (ITS) application. Over an intensive multi-phase verification window, the team evaluated functional correctness, edge-case resilience, boundary stability, algorithmic precision, and security characteristics.

Testing integrated both **black-box methodologies** (Boundary Value Analysis, Equivalence Partitioning, Decision Table-Based Testing) and **white-box methodologies** (DD-path basis testing, Cyclomatic Complexity analysis, Dataflow def-use chains), complemented by an automated regression suite built on **Pytest**, **Selenium WebDriver**, and a custom **Mutation Testing Engine**.

---

## 3. Test Execution Statistics Overview

| Metric Description | Quantitative Measure | Target Benchmark | Outcome Assessment |
| :--- | :---: | :---: | :---: |
| **Total Test Cases Executed** | **48** | $\ge 30$ | Exceeded (+60%) |
| **Automated Pytest Cases** | **29** | $\ge 15$ | Exceeded (+93%) |
| **Automated Pass Rate** | **100.0%** (29/29) | $\ge 95\%$ | **PASSED** |
| **Overall Execution Pass Rate** | **83.33%** (40/48) | $\ge 80\%$ | **PASSED** |
| **Defects Identified & Documented** | **8 Verified Bugs** | $\ge 4$ | Exceeded (+100%) |
| **Requirements Traceability Coverage** | **100.0%** (13/13 FRs) | $100\%$ | **PASSED** |
| **Mutation Testing Score** | **83.33%** (5/6 Killed) | $\ge 80\%$ | **PASSED** |
| **Defect Density** | **4.32 Defects / KLOC** | $< 10.0$ | **Within Bounds** |

---

## 4. Syllabus Units & Course Outcomes (CO) Attainment Matrix

| Syllabus Unit | Course Outcome (CO) | Tested Technique | Deliverables & Artifacts | Attainment Level |
| :---: | :---: | :--- | :--- | :---: |
| **Unit I** | **CO1** | Testing Foundations, Requirements Correctness, Error Taxonomies | Master Test Plan, Traceability Matrix, Unit Data Model Tests | **High (100%)** |
| **Unit II** | **CO2** | Boundary Value Analysis, Robustness, Worst-Case, Equivalence Class, Decision Tables | 01_BVA.md, 02_ECT.md, 03_Decision_Tables.md, Automated Test Scripts | **High (100%)** |
| **Unit III** | **CO3** | DD-Paths, Basis Path Testing, McCabe's Cyclomatic Complexity, Dataflow Def-Use | 04_State_Transition_and_Path_Testing.md, Basis Path Flowgraphs | **High (100%)** |
| **Unit IV** | **CO4** | Integration Testing, Call-Graph Decomposition, Lifecycle Testing | REST API Test Suite, State Transition Matrix (0-switch & 1-switch) | **High (100%)** |
| **Unit V** | **CO5** | Test Automation, Selenium End-to-End, Mutation Testing | `tests/test_ui_selenium.py`, `mutation_testing.py` (83.33% Score) | **High (100%)** |

---

## 5. Defect Summary & Quality Impact

Eight authentic defects were uncovered across the application stack:
1. **DEF-001 (Critical - S1):** Completed/expired vehicle plates permanently locked out from future bookings.
2. **DEF-002 (Major - S2):** Timezone-naive datetime parsing caused a 5.5-hour calculation drift.
3. **DEF-003 (Major - S2):** Negative checkout duration allowed without validation.
4. **DEF-004 (Critical - S1):** Race condition in slot allocation under concurrent access.
5. **DEF-005 (Moderate - S3):** License plate input lacked alphanumeric regex and length limits.
6. **DEF-006 (Major - S2):** QR payload lacked cryptographic HMAC signature.
7. **DEF-007 (Moderate - S3):** Admin rate configuration accepted negative values.
8. **DEF-008 (Minor - S4):** Unclamped pagination limit parameter on session logs.

---

## 6. Recommendations & Quality Assessment

1. **Deployment Readiness:** ParkSmart demonstrates high core functional stability for normal operational scenarios. All 29 automated regression tests pass consistently.
2. **Pre-Production Fixes Required:** Prior to production deployment with real monetary transactions, hotfixes for **DEF-001** (active-only vehicle query) and **DEF-004** (atomic database transactions) must be merged.
3. **Formal Verification Sign-Off:** The software testing portfolio fulfills all academic requirements for ISE734 with distinction.
