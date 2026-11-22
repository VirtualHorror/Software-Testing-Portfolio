# Test Automation Suite - ParkSmart (ITS)

This directory contains the automated test engineering suite developed for the **ParkSmart - Smart Parking System** under Course Code **ISE734: Software Testing**.

---

## 1. Automation Scope & Framework Architecture

The test automation suite is implemented in **Python** using industry-standard testing frameworks and tools:
- **Pytest**: Core test runner, test execution orchestration, parameterization, and fixtures.
- **Flask Test Client**: Sub-millisecond in-memory REST API integration and status code verification.
- **Selenium WebDriver (Headless Chrome)**: End-to-end browser automation validating user interactions, DOM manipulation, responsive layouts, and visual flows.
- **Mutation Testing Engine**: Custom fault-injection engine implementing Relational Operator Replacement (ROR), Arithmetic Operator Replacement (AOR), and Conditional Boundary Replacement (CBR).

---

## 2. Directory Structure

```text
05_Test_Automation/
├── README.md                          # Automation architecture & run instructions
├── pytest.ini                         # Pytest configuration and flags
├── requirements.txt                   # Automation dependencies
├── conftest.py                        # Shared test fixtures & Flask test app factory
├── mutation_testing.py                # Mutation testing suite & Mutation Score calculator
├── run_all_tests.sh                   # Unified test execution script
└── tests/
    ├── test_unit_models.py            # Unit tests for Slot, Booking, OccupancyHistory models
    ├── test_unit_services.py          # Unit tests for SlotService, BookingService, RateService
    ├── test_api_endpoints.py          # REST API integration tests (Public & Admin endpoints)
    ├── test_boundary_bva.py           # Automated Boundary Value Analysis tests
    ├── test_equivalence_classes.py    # Automated Equivalence Class Partitioning tests
    ├── test_decision_tables.py        # Automated Decision Table verification tests
    └── test_ui_selenium.py            # Selenium Headless Chrome UI end-to-end automation
```

---

## 3. Test Categories & Syllabus Mapping

| Test File | Test Count | Course Outcome (CO) | Syllabus Unit | Testing Technique |
| :--- | :---: | :---: | :---: | :--- |
| `test_unit_models.py` | 3 | CO1 | Unit I | Static / Unit Verification |
| `test_unit_services.py` | 3 | CO1, CO4 | Unit I, IV | Service Logic / Decomposition |
| `test_api_endpoints.py` | 9 | CO1, CO4 | Unit I, IV | REST API Integration Testing |
| `test_boundary_bva.py` | 4 | CO2 | Unit II | Boundary Value Analysis (BVA) & Robustness |
| `test_equivalence_classes.py` | 4 | CO2 | Unit II | Equivalence Class Testing (Weak/Strong/Robust) |
| `test_decision_tables.py` | 2 | CO2 | Unit II | Decision Table-Based Testing |
| `test_ui_selenium.py` | 4 | CO5 | Unit V | End-to-End Automated UI Testing |
| `mutation_testing.py` | 6 Mutants | CO5 | Unit V | Mutation Testing (Fault-based Testing) |
| **Total** | **29 Tests + 6 Mutants** | **CO1 - CO5** | **Units I - V** | **Comprehensive Hybrid Suite** |

---

## 4. Execution Instructions

### Prerequisites
- Python 3.10+
- Google Chrome browser (`/usr/bin/google-chrome`)
- Application running on local host:
  - Backend: `http://127.0.0.1:5000`
  - Frontend: `http://127.0.0.1:3001` (or Public: `https://parksmart.3-108-67-100.sslip.io`)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Execute Pytest Automation Suite
```bash
pytest tests -v
```

### Step 3: Execute Mutation Testing Suite
```bash
python3 mutation_testing.py
```

### Step 4: Run Unified Runner
```bash
./run_all_tests.sh
```

---

## 5. Automation Results Summary

- **Total Pytest Test Cases:** 29
- **Passed:** 29 (100%)
- **Failed:** 0 (0%)
- **Execution Time:** ~9.67 seconds
- **Mutation Testing Score:** 83.33% (5 of 6 mutants killed, 1 survived)
