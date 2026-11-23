# Project Conclusion, Retrospectives & Course Outcome Attainment
## Course: ISE734 Software Testing | Project: ParkSmart ITS

---

## 1. Project Retrospective & Synthesis

The Software Testing Portfolio for **ParkSmart (Smart Parking System)** represents an exhaustive, rigorous, and academically grounded testing lifecycle. Over the course of the semester, our team designed, automated, executed, and documented test suites covering every critical layer of the application.

### Key Accomplishments:
1. **100% Requirements Traceability:** All 13 core functional requirements from the Product Requirements Document (PRD) were mapped to designed test cases and verified.
2. **Comprehensive Black-Box & White-Box Testing:** Formulated and executed Boundary Value Analysis, Robustness, Worst-case, Equivalence Class Testing (Weak/Strong/Robust), Cause-Effect Decision Tables, Finite State Transitions, Basis Path Testing (DD-paths), and Dataflow Def-Use associations.
3. **High-Efficacy Defect Discovery:** Discovered 8 authentic, critical-to-moderate defects in the codebase, including a persistent vehicle lockout bug (**DEF-001**), a 5.5-hour timezone calculation discrepancy (**DEF-002**), and a concurrency double-booking race condition (**DEF-004**).
4. **Automated Testing & Mutation Analysis:** Implemented 29 automated Pytest and Selenium UI end-to-end test cases achieving 100% pass rates, accompanied by fault-based Mutation Testing achieving an **83.33% Mutation Score**.

---

## 2. Individual Contributor Retrospectives

### Nabhanyu Mayur Bhatmurge (USN: 1MS23IS073 | GitHub: `VirtualHorror`) - *Test Lead*
> *"Leading this portfolio allowed me to bridge the gap between academic software testing theory and modern software quality engineering. Designing the IEEE 829 Master Test Plan and implementing the automated boundary testing suite demonstrated how boundary defects—such as immediate zero-duration checkouts and hold window boundaries—can subtly impact revenue and user trust. Investigating the concurrency race condition (DEF-004) highlighted the imperative need for database transaction isolation in urban transit software."*

### Aryan Agarwal (USN: 1MS23IS020 | GitHub: `Aryan-3104`) - *Black-Box Test Engineer*
> *"Working on Boundary Value Analysis and Decision Table-Based Testing deepened my appreciation for combinatorial testing. Formulating rules for slot allocation and checkout rate calculations revealed edge cases that standard happy-path tests routinely overlook. Identifying the lack of input bounds on vehicle plates (DEF-005) and unclamped pagination limits (DEF-008) reinforced how vital input sanitation is for system stability."*

### Jai Vardhan Sharma (USN: 1MS23IS047 | GitHub: `JaiviVS`) - *Integration & System Test Engineer*
> *"My primary focus was on Equivalence Class Testing and Selenium UI automation. Partitioning inputs into Weak/Strong Normal and Robust classes allowed us to test systematic fault injections without unnecessary test explosion. Automated end-to-end UI tests in headless Chrome verified that visual slot grid filters and admin command controls function seamlessly under real browser DOM conditions."*

### Mohit Kumar (USN: 1MS23IS069 | GitHub: `MAK-n`) - *White-Box & Defect Lead*
> *"Applying McCabe’s Cyclomatic Complexity ($V(G) = 4$) and constructing Decision-to-Decision (DD) paths for `BookingService.check_in()` was an exceptional learning experience. Implementing the Mutation Testing engine proved that a passing test suite is only as effective as its ability to detect mutant faults. Uncovering the permanent vehicle lockout bug (DEF-001) demonstrated the immense practical value of systematic software testing."*

---

## 3. Course Outcomes (CO) Attainment Evidence

| Course Outcome | Description | Demonstrated Attainment Evidence |
| :---: | :--- | :--- |
| **CO1** | Understand fundamental software testing concepts and test metrics | Formulated Master Test Plan, Traceability Matrix, Defect Density ($4.32/\text{KLOC}$), and Defect Removal Efficiency ($100\%$). |
| **CO2** | Apply Boundary Value Analysis, Equivalence Class Testing, and Decision Tables | Designed 26 BVA test cases, 8 Equivalence Partitions (Weak/Strong/Robust), and 3 formal Decision Tables covering booking, check-in, and billing. |
| **CO3** | Apply path testing and dataflow testing techniques | Constructed DD-paths, computed Cyclomatic Complexity ($V(G) = 4$), verified 100% basis path coverage, and traced Def-Use dataflow chains. |
| **CO4** | Describe life cycle-based and integration testing techniques | Executed REST API integration tests across all endpoints, verified 4-state FSM with 0/1-switch coverage, and identified concurrency defects. |
| **CO5** | Apply OO integration testing, exploratory testing, and test automation | Developed Pytest test suites, Selenium headless UI automation, and evaluated 6 synthetic mutants achieving 83.33% Mutation Score. |

---

## 4. Future Roadmap & Recommendations

1. **Database Concurrency Hardening:** Upgrade SQLite to PostgreSQL with row-level locks (`SELECT FOR UPDATE`) to eliminate double-booking race conditions in multi-tenant environments.
2. **Cryptographic Token Verification:** Upgrade Base64 QR payloads to HMAC-SHA256 or JWT tokens signed with private server keys.
3. **CI/CD Pipeline Integration:** Integrate the Pytest and Selenium automation suites into a GitHub Actions continuous integration pipeline to enforce automated regression testing on every pull request.
