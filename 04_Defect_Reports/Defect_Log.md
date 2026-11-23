# Master Defect Tracking Log (IEEE 1044 / ISTQB Standard)
## Project: ParkSmart Smart Parking System (Course: ISE734)

---

## 1. Defect Summary Classification

- **Severity Levels:**
  - **S1 - Critical:** Complete system halt, security compromise, data loss, or blocking business flow without workaround.
  - **S2 - Major:** Severe functional malfunction or core algorithmic discrepancy affecting critical user paths.
  - **S3 - Moderate:** Non-critical functional anomaly, validation omission, or boundary handling flaw with available workaround.
  - **S4 - Minor:** Cosmetic, layout, pagination edge-case, or minor behavioral flaw.

- **Priority Levels:**
  - **P1 - Immediate:** Must be resolved prior to release.
  - **P2 - High:** Requires expedited fix in current sprint.
  - **P3 - Medium:** Normal remediation backlog.
  - **P4 - Low:** Cosmetic or future refactoring candidate.

---

## 2. Master Defect Log Table

| Defect ID | Defect Title | Module | Severity | Priority | Reported By | Assigned To | Status | Discovered Date |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **DEF-001** | Vehicle plate permanently locked out after completed or expired session | `BOOK-LIFE` | **S1 - Critical** | **P1** | MAK-n | Aryan-3104 | Verified / Hotfix Ready | 18-Nov-2026 |
| **DEF-002** | Timezone naive discrepancy causes 5.5-hour drift in hold window & cancellation | `SCHED-REL` | **S2 - Major** | **P1** | VirtualHorror | JaiviVS | Verified / Hotfix Ready | 19-Nov-2026 |
| **DEF-003** | Checkout billing permits negative chronological duration and clock drift errors | `BILL-CONF` | **S2 - Major** | **P2** | MAK-n | VirtualHorror | Verified / Hotfix Ready | 20-Nov-2026 |
| **DEF-004** | Race condition enables concurrent double-booking of identical available slot | `BOOK-LIFE` | **S1 - Critical** | **P1** | VirtualHorror | Aryan-3104 | Verified / Hotfix Ready | 21-Nov-2026 |
| **DEF-005** | Lack of alphanumeric regex and length limits on vehicle license plate input | `BOOK-LIFE` | **S3 - Moderate** | **P3** | Aryan-3104 | MAK-n | Verified / Hotfix Ready | 21-Nov-2026 |
| **DEF-006** | Digital QR token lacks cryptographic signature, allowing payload forgery | `GATE-QR` | **S2 - Major** | **P2** | JaiviVS | VirtualHorror | Verified / Hotfix Ready | 22-Nov-2026 |
| **DEF-007** | Admin rate configuration accepts negative hourly rates and negative min charges | `ADMIN-CTRL` | **S3 - Moderate** | **P3** | JaiviVS | Aryan-3104 | Verified / Hotfix Ready | 22-Nov-2026 |
| **DEF-008** | Uncapped pagination limit parameter in admin session log causes memory spikes | `ADMIN-CTRL` | **S4 - Minor** | **P4** | Aryan-3104 | MAK-n | Verified / Hotfix Ready | 23-Nov-2026 |
