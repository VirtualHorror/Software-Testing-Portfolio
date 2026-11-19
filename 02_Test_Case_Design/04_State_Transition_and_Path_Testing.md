# State Transition, DD-Path & Cyclomatic Complexity Testing
## Course Reference: ISE734 Unit III & Unit IV (Paul C. Jorgensen / Aditya P. Mathur)

---

## 1. Finite State Machine (FSM) & State Transition Testing

ParkSmart parking slots exhibit dynamic lifecycle behaviors governed by a 4-state Finite State Machine:
$$\mathcal{S} = \{\text{AVAILABLE}, \; \text{RESERVED}, \; \text{OCCUPIED}, \; \text{UNAVAILABLE}\}$$

```mermaid
stateDiagram-v2
    [*] --> AVAILABLE: System Boot / Seed
    AVAILABLE --> RESERVED: Event E1 (Advance Booking)
    AVAILABLE --> OCCUPIED: Event E2 (Walk-in Instant Check-in)
    AVAILABLE --> UNAVAILABLE: Event E3 (Admin Maintenance Outage)
    
    RESERVED --> OCCUPIED: Event E4 (Gate QR Check-in)
    RESERVED --> AVAILABLE: Event E5 (Driver Cancel / Scheduler Expiry)
    
    OCCUPIED --> AVAILABLE: Event E6 (Payment Settlement & Checkout)
    
    UNAVAILABLE --> AVAILABLE: Event E7 (Admin Restores Slot)
    RESERVED --> AVAILABLE: Event E8 (Admin Force Release)
    OCCUPIED --> AVAILABLE: Event E9 (Admin Force Release)
```

### State Transition Matrix (0-Switch Coverage)

| Current State | Event $E_1$ (Book) | Event $E_4$ (Check-in) | Event $E_6$ (Checkout) | Event $E_5$ (Cancel/Expire) | Event $E_8/E_9$ (Force Release) | Invalid Event Attempt |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **AVAILABLE** | $\to$ `RESERVED` | Error (No res) | Error (Not in) | Error (No book) | No-op (`AVAILABLE`) | $E_4$ $\to$ 400 Bad Request |
| **RESERVED** | Error (Slot busy) | $\to$ `OCCUPIED` | Error (Not in) | $\to$ `AVAILABLE` | $\to$ `AVAILABLE` | $E_1$ $\to$ 400 Double book |
| **OCCUPIED** | Error (Slot busy) | Error (Already in)| $\to$ `AVAILABLE` | Error (In use) | $\to$ `AVAILABLE` | $E_1$ $\to$ 400 Double book |
| **UNAVAILABLE**| Error (Disabled) | Error (Disabled) | Error (Disabled) | Error (Disabled) | $\to$ `AVAILABLE` | $E_1$ $\to$ 400 Disabled |

### 1-Switch Coverage Test Sequences
1. $S_1 \to S_2 \to S_3$: `AVAILABLE` $\xrightarrow{E_1}$ `RESERVED` $\xrightarrow{E_4}$ `OCCUPIED` (Standard advance reservation and arrival)
2. $S_2 \to S_3 \to S_1$: `RESERVED` $\xrightarrow{E_4}$ `OCCUPIED` $\xrightarrow{E_6}$ `AVAILABLE` (Check-in, stay, and checkout)
3. $S_1 \to S_2 \to S_1$: `AVAILABLE` $\xrightarrow{E_1}$ `RESERVED` $\xrightarrow{E_5}$ `AVAILABLE` (Advance booking followed by cancellation or 15m timeout)
4. $S_1 \to S_4 \to S_1$: `AVAILABLE` $\xrightarrow{E_3}$ `UNAVAILABLE` $\xrightarrow{E_7}$ `AVAILABLE` (Admin maintenance cycle)

---

## 2. White-Box Path Testing: DD-Paths & Cyclomatic Complexity
