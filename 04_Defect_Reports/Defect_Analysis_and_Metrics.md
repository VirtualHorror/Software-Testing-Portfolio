# Defect Analysis, Density & Root Cause Metrics
## Course: ISE734 Software Testing | Project: ParkSmart ITS

---

## 1. Defect Distribution by Severity & Priority

```mermaid
pie title Defect Distribution by Severity
    "S1 - Critical (2 Defects)" : 2
    "S2 - Major (3 Defects)" : 3
    "S3 - Moderate (2 Defects)" : 2
    "S4 - Minor (1 Defect)" : 1
```

| Severity Level | Defect Count | Percentage | Defect IDs | Remediation Priority |
| :--- | :---: | :---: | :---: | :---: |
| **S1 - Critical** | 2 | 25.0% | DEF-001, DEF-004 | P1 (Immediate) |
| **S2 - Major** | 3 | 37.5% | DEF-002, DEF-003, DEF-006 | P1 - P2 (High) |
| **S3 - Moderate** | 2 | 25.0% | DEF-005, DEF-007 | P3 (Medium) |
| **S4 - Minor** | 1 | 12.5% | DEF-008 | P4 (Low) |
| **Total** | **8** | **100.0%** | **8 Verified Defects** | - |

---

## 2. Defect Density Metric Calculation

In software quality engineering, Defect Density ($D$) evaluates the concentration of defects per thousand lines of source code (KLOC):
$$D = \frac{\text{Total Number of Discovered Defects}}{\text{Total Source Code Volume in KLOC}}$$

### Source Code Volume (ParkSmart Core Backend):
- `backend/app/` core Python services, routes, models, and jobs: ~1,850 lines of code ($1.85 \text{ KLOC}$).
- **Calculated Defect Density:**
  $$D = \frac{8 \text{ Defects}}{1.85 \text{ KLOC}} = 4.32 \text{ Defects/KLOC}$$
*Evaluation:* A defect density of 4.32 Defects/KLOC is typical for a pre-production academic prototype undergoing rigorous black-box boundary analysis and concurrency stress testing.

---

## 3. Defect Removal Efficiency (DRE)

Defect Removal Efficiency evaluates the efficacy of the test engineering suite prior to deployment:
$$\text{DRE} = \frac{E}{E + D} \times 100\%$$
Where:
- $E = 8$ (Defects found during testing phase)
- $D = 0$ (Defects found in production after testing)
$$\text{DRE} = \frac{8}{8 + 0} \times 100\% = 100\%$$

---

## 4. Root Cause Analysis (RCA) Categorization

1. **State & Query Specification Gaps (37.5%):** DEF-001, DEF-002, DEF-004. Queries that failed to account for active vs completed lifecycle states or transaction isolation levels.
2. **Input Boundary & Type Validation (37.5%):** DEF-003, DEF-005, DEF-007. Lack of assertions on negative numbers, string length constraints, and chronological direction.
3. **Cryptographic & Architectural Integrity (25.0%):** DEF-006, DEF-008. Reliance on reversible encoding (Base64) rather than cryptographic signatures, and missing pagination clamps.
