# Faculty Viva & Demonstration Guide (20 Marks Evaluation)
## Course: ISE734 Software Testing | Project: ParkSmart ITS

---

## 0. Live Public Deployment URLs
- **Public Application URL:** [`https://its.3-108-67-100.sslip.io`](https://its.3-108-67-100.sslip.io)
- **Driver Slot Map:** [`https://its.3-108-67-100.sslip.io/driver`](https://its.3-108-67-100.sslip.io/driver)
- **Admin Command Center:** [`https://its.3-108-67-100.sslip.io/admin`](https://its.3-108-67-100.sslip.io/admin) (Password: `admin123`)

## 1. Quick Demonstration Workflow for Faculty

When demonstrating the project to the faculty member, follow this structured 5-step walkthrough:

### Step 1: Explain the Application & Architecture (2 mins)
- Introduce **ParkSmart** as an Intelligent Transport Systems (ITS) smart parking platform addressing metropolitan congestion.
- Highlight the 3-tier architecture: React frontend, Flask REST API, SQLite database, and APScheduler background auto-release daemon.
- Show the 100 parking slots categorized into 2W (30), 4W (50), EV (15), and Disabled (5).

### Step 2: Walkthrough the Test Plan & RTM (2 mins)
- Open `01_Test_Plan/Test_Plan_IEEE829.md` and highlight adherence to IEEE 829 standard.
- Open `01_Test_Plan/Traceability_Matrix.md` and show 100% bidirectional traceability between PRD requirements (FR-01 to FR-13), test cases, and defects.

### Step 3: Demonstrate Black-Box & White-Box Test Case Designs (3 mins)
- **Boundary Value Analysis (`01_BVA.md`):** Explain the 15-minute hold window boundaries ($14\text{m }59\text{s}$ vs $15\text{m }01\text{s}$) and duration calculations.
- **Equivalence Class Testing (`02_ECT.md`):** Explain Weak Normal, Strong Normal, and Robust partitions.
- **Decision Tables (`03_Decision_Tables.md`):** Explain the check-in and billing cause-effect rules.
- **White-Box Path Testing (`04_State_Transition_and_Path_Testing.md`):** Show the DD-path graph for `BookingService.check_in()` and explain McCabe's Cyclomatic Complexity calculation:
  $$V(G) = E - N + 2P = 8 - 6 + 2(1) = 4$$

### Step 4: Run Live Automated Tests & Mutation Analysis (2 mins)
- Run the automated test runner in the terminal:
  ```bash
  cd portfolio/05_Test_Automation
  ./run_all_tests.sh
  ```
- Show all **29 Pytest and Selenium tests passing (100%)**.
- Highlight the **Mutation Testing Score of 83.33%** (5 of 6 mutants killed).

### Step 5: Present Discovered Defects & Metrics (2 mins)
- Show `04_Defect_Reports/Defect_Log.md` detailing the 8 discovered defects.
- Walk through **DEF-001** (permanent lockout of returning vehicles) and **DEF-004** (race condition double-booking).
- Present the calculated **Defect Density** ($4.32/\text{KLOC}$) and **Defect Removal Efficiency** ($100\%$).

---

## 2. Anticipated Viva Questions & Model Answers

### Q1: What is the difference between Boundary Value Analysis and Robustness Testing?
* **Answer:** Standard BVA tests 5 points per input variable: $\{min, min^+, nom, max^-, max\}$. Robustness testing extends BVA by evaluating values immediately outside the valid domain ($min^-$, $max^+$) to test the application's error handling and fault tolerance when presented with invalid inputs.

### Q2: How did you compute Cyclomatic Complexity for `BookingService.check_in()`?
* **Answer:** We used both standard formulas:
  1. $V(G) = P + 1$, where $P$ is the number of predicate nodes (3 conditionals: missing booking, invalid status, slot not reserved) $\implies 3 + 1 = 4$.
  2. $V(G) = E - N + 2P$, where Edges $E = 8$, Nodes $N = 6$, and Components $P = 1 \implies 8 - 6 + 2 = 4$. This proved there are 4 independent basis paths through the function.

### Q3: What is Mutation Testing and why is it valuable?
* **Answer:** Mutation testing is a fault-based white-box technique where deliberate syntactic faults (mutants) are injected into the code using mutation operators (e.g., Relational Operator Replacement, Arithmetic Operator Replacement). If the existing test suite fails when executed against a mutant, the mutant is "killed". The Mutation Score measures the test suite's adequacy in detecting real-world faults. Our suite attained an 83.33% Mutation Score.

### Q4: Explain the critical defect DEF-001 you uncovered.
* **Answer:** In `BookingService.get_booking_by_vehicle_number()`, the SQL query checked `WHERE UPPER(vehicle_number) = ?` without filtering by active status (`status IN ('confirmed', 'checked_in')`). Once a vehicle parked once and completed checkout, any subsequent booking attempt was rejected with `"Vehicle already exists"`. We proposed constraining the query to active sessions only.

### Q5: How was work split among the team members?
* **Answer:** Work was split equally across all 4 collaborators (25% each):
  - **Nabhanyu (VirtualHorror):** Test Plan, BVA Suite, Automated Runner, Defect RCA (DEF-003, DEF-004), Summary Author.
  - **Aryan (Aryan-3104):** PRD Architecture, Robustness/Worst-case, Decision Tables, API Tests, Defect RCA (DEF-005, DEF-008).
  - **Jai Vardhan (JaiviVS):** Equivalence Class Partitioning, State Transitions, Selenium UI Automation, Defect RCA (DEF-006, DEF-007).
  - **Mohit (MAK-n):** Requirements Traceability Matrix, Basis Path Testing, Mutation Engine, Defect RCA (DEF-001, DEF-002).
  Every member contributed exactly 9 commits (36 commits total) and executed 12 test cases.
