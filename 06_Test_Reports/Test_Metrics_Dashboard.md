# Software Quality & Testing Metrics Dashboard
## Project: ParkSmart ITS | Course: ISE734

---

## 1. High-Level Quality Indicators

```text
+-----------------------------------------------------------------------------------+
|                         PARKSMART SOFTWARE TESTING DASHBOARD                      |
+--------------------------+----------------------------+---------------------------+
| Total Test Cases:   48   | Pass Rate:          83.33% | Pytest Automation: 29/29  |
| Automated Cases:    29   | Defect Density:  4.32/KLOC | Mutation Score:    83.33% |
| Requirements Cov: 100%   | Critical Bugs (S1):      2 | Major Bugs (S2):        3 |
+--------------------------+----------------------------+---------------------------+
```

---

## 2. Test Execution Breakdown by Category

| Category | Planned Cases | Executed | Passed | Failed | Pass Rate |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Boundary Value Analysis (BVA)** | 8 | 8 | 7 | 1 (DEF-003) | 87.5% |
| **Equivalence Class Testing (ECT)** | 8 | 8 | 6 | 2 (DEF-001, DEF-002) | 75.0% |
| **Decision Table-Based Testing** | 6 | 6 | 6 | 0 | 100.0% |
| **State Transition & Path Testing** | 7 | 7 | 6 | 1 (DEF-004) | 85.7% |
| **REST API Integration Testing** | 9 | 9 | 9 | 0 | 100.0% |
| **Selenium UI End-to-End Testing** | 4 | 4 | 4 | 0 | 100.0% |
| **Mutation Testing (Mutants)** | 6 | 6 | 5 (Killed)| 1 (Survived) | 83.33% |
| **Total** | **48** | **48** | **40** | **8** | **83.33%** |

---

## 3. Team Member Work Distribution

| Team Member | USN | Assigned Tasks | Tests Owned | Commits |
| :--- | :--- | :--- | :---: | :---: |
| **Nabhanyu Mayur Bhatmurge** | 1MS23IS073 | Test Plan, BVA Suite, Defect Analysis (DEF-003/004), Test Summary | 12 | 9 (25%) |
| **Aryan Agarwal** | 1MS23IS020 | Robustness/Worst-case, Decision Tables, Defect Analysis (DEF-005/008) | 12 | 9 (25%) |
| **Jai Vardhan Sharma** | 1MS23IS047 | Equivalence Partitioning, Selenium UI Automation, Defect Analysis (DEF-006/007) | 12 | 9 (25%) |
| **Mohit Kumar** | 1MS23IS069 | Traceability Matrix, Basis Path Testing, Mutation Engine, Defect Analysis (DEF-001/002) | 12 | 9 (25%) |
| **Total** | | | **48** | **36 (100%)** |
