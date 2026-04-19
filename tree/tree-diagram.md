# Daily Reflection Tree — Visual Diagram

```mermaid
flowchart TD
    START([START\nstart]):::meta --> A1_OPEN

    subgraph AXIS1["Axis 1 — Locus: Victim vs Victor"]
        A1_OPEN[A1_OPEN\nquestion]:::question --> A1_D1
        A1_D1{A1_D1\ndecision}:::decision
        A1_D1 -->|Productive / Mixed| A1_Q_HIGH
        A1_D1 -->|Tough / Frustrating| A1_Q_LOW
        A1_Q_HIGH[A1_Q_HIGH\nquestion]:::question --> A1_D2
        A1_Q_LOW[A1_Q_LOW\nquestion]:::question --> A1_D3
        A1_D2{A1_D2\ndecision}:::decision
        A1_D3{A1_D3\ndecision}:::decision
        A1_D2 -->|internal| A1_R_INT
        A1_D2 -->|external| A1_R_EXT
        A1_D3 -->|internal| A1_R_INT
        A1_D3 -->|external| A1_R_EXT
        A1_R_INT[A1_R_INT\nreflection]:::reflection
        A1_R_EXT[A1_R_EXT\nreflection]:::reflection
    end

    A1_R_INT --> BRIDGE_1_2
    A1_R_EXT --> BRIDGE_1_2
    BRIDGE_1_2([BRIDGE_1_2\nbridge]):::meta

    subgraph AXIS2["Axis 2 — Orientation: Entitlement vs Contribution"]
        A2_OPEN[A2_OPEN\nquestion]:::question --> A2_D1
        A2_D1{A2_D1\ndecision}:::decision
        A2_D1 -->|contribution| A2_Q_CONTRIB
        A2_D1 -->|entitlement| A2_Q_ENTIT
        A2_Q_CONTRIB[A2_Q_CONTRIB\nquestion]:::question --> A2_D2
        A2_Q_ENTIT[A2_Q_ENTIT\nquestion]:::question --> A2_D3
        A2_D2{A2_D2\ndecision}:::decision
        A2_D3{A2_D3\ndecision}:::decision
        A2_D2 -->|contribution| A2_R_CONTRIB
        A2_D2 -->|entitlement| A2_R_ENTIT
        A2_D3 -->|contribution| A2_R_CONTRIB
        A2_D3 -->|entitlement| A2_R_ENTIT
        A2_R_CONTRIB[A2_R_CONTRIB\nreflection]:::reflection
        A2_R_ENTIT[A2_R_ENTIT\nreflection]:::reflection
    end

    BRIDGE_1_2 --> A2_OPEN
    A2_R_CONTRIB --> BRIDGE_2_3
    A2_R_ENTIT --> BRIDGE_2_3
    BRIDGE_2_3([BRIDGE_2_3\nbridge]):::meta

    subgraph AXIS3["Axis 3 — Radius: Self-Centric vs Altrocentric"]
        A3_OPEN[A3_OPEN\nquestion]:::question --> A3_D1
        A3_D1{A3_D1\ndecision}:::decision
        A3_D1 -->|self| A3_Q_SELF
        A3_D1 -->|altro| A3_Q_ALTRO
        A3_Q_SELF[A3_Q_SELF\nquestion]:::question --> A3_D2
        A3_Q_ALTRO[A3_Q_ALTRO\nquestion]:::question --> A3_D3
        A3_D2{A3_D2\ndecision}:::decision
        A3_D3{A3_D3\ndecision}:::decision
        A3_D2 -->|self| A3_R_SELF
        A3_D2 -->|altro| A3_R_ALTRO
        A3_D3 -->|self| A3_R_SELF
        A3_D3 -->|altro| A3_R_ALTRO
        A3_R_SELF[A3_R_SELF\nreflection]:::reflection
        A3_R_ALTRO[A3_R_ALTRO\nreflection]:::reflection
    end

    BRIDGE_2_3 --> A3_OPEN
    A3_R_SELF --> BRIDGE_3_SUM
    A3_R_ALTRO --> BRIDGE_3_SUM
    BRIDGE_3_SUM([BRIDGE_3_SUM\nbridge]):::meta --> SUMMARY
    SUMMARY([SUMMARY\nsummary]):::meta --> END
    END([END\nend]):::meta

    classDef question fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef decision fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef reflection fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef meta fill:#f3f4f6,stroke:#6b7280,color:#111827
```

---

## Path Legend

| Color | Node Type | Behavior |
|-------|-----------|----------|
| Blue | `question` | Employee picks one of 3–4 options |
| Yellow | `decision` | Internal routing — invisible to employee |
| Green | `reflection` | Employee reads reframe, presses Enter |
| Gray | `start / bridge / summary / end` | Auto-advance or session boundary |

## Possible Conversation Paths

Every session travels exactly one path through each axis:

**Axis 1:** `A1_OPEN` → `A1_D1` → (`A1_Q_HIGH` or `A1_Q_LOW`) → (`A1_D2` or `A1_D3`) → (`A1_R_INT` or `A1_R_EXT`)

**Axis 2:** `A2_OPEN` → `A2_D1` → (`A2_Q_CONTRIB` or `A2_Q_ENTIT`) → (`A2_D2` or `A2_D3`) → (`A2_R_CONTRIB` or `A2_R_ENTIT`)

**Axis 3:** `A3_OPEN` → `A3_D1` → (`A3_Q_SELF` or `A3_Q_ALTRO`) → (`A3_D2` or `A3_D3`) → (`A3_R_SELF` or `A3_R_ALTRO`)

Total distinct full paths: **2 × 2 × 2 = 8 paths**, each yielding a unique `summary_variant`.
