# Daily Reflection Tree

A deterministic end-of-day reflection tool. No LLM at runtime — all intelligence is encoded in the tree structure.

## What It Does

Walks an employee through a structured conversation at the end of their workday. Three psychological axes, 9 questions with fixed choices, 8 possible reflection summaries. Same answers always produce the same path.

**Axis 1 — Locus:** Did you operate as a victim or a victor today?
**Axis 2 — Orientation:** Did you give or expect today?
**Axis 3 — Radius:** Did you think about just yourself, or something wider?

---

## How to Run the Agent

**Requirements:** Python 3.6+, no external packages.

```bash
python agent/agent.py
```

That's it. The agent loads `tree/reflection-tree.json` automatically.

---

## How to Read the Tree (Without Running Code)

The tree is in `tree/reflection-tree.json`. Every possible conversation path can be traced by hand:

1. Start at node `"id": "START"` and follow `"next"` to move to the next node.
2. At `"type": "question"` nodes — the employee picks one of the `"options"`. The chosen option is stored and the corresponding `"signals"` entry is tallied.
3. At `"type": "decision"` nodes — evaluate `"routing"` rules top-to-bottom:
   - `"A1_OPEN.answer=Productive|Mixed"` → check if the stored answer for node `A1_OPEN` is one of those values
   - `"axis1.dominant=internal"` → check which pole has the higher signal tally for axis1
   - `"default"` → always matches (catch-all)
4. At `"type": "reflection"` or `"bridge"` nodes — follow `"next"` after display.
5. At `"type": "summary"` — placeholders `{A1_OPEN.answer}`, `{axis1.dominant}`, and `{summary_note}` are filled with accumulated state. The `summary_note` is looked up from `"summary_variants"` using the key `axis1_dominant|axis2_dominant|axis3_dominant`.

### Example: Tracing the "Frustrating / External / Self" path

```
START → A1_OPEN (pick "Frustrating") → A1_D1
A1_D1: A1_OPEN.answer=Frustrating → A1_Q_LOW
A1_Q_LOW: pick "Feel stuck" → signal: axis1:external → A1_D3
A1_D3: axis1.dominant=external → A1_R_EXT
A1_R_EXT → BRIDGE_1_2 → A2_OPEN
A2_OPEN: pick "effort not credited" → signal: axis2:entitlement → A2_D1
A2_D1: axis2.dominant=entitlement → A2_Q_ENTIT
A2_Q_ENTIT: pick "stayed quiet" → signal: axis2:entitlement → A2_D3
A2_D3: axis2.dominant=entitlement → A2_R_ENTIT
A2_R_ENTIT → BRIDGE_2_3 → A3_OPEN
A3_OPEN: pick "mainly me" → signal: axis3:self → A3_D1
A3_D1: axis3.dominant=self → A3_Q_SELF
A3_Q_SELF: pick "heads-down" → signal: axis3:self → A3_D2
A3_D2: axis3.dominant=self → A3_R_SELF
A3_R_SELF → BRIDGE_3_SUM → SUMMARY → END
Summary variant: "external|entitlement|self"
```

---

## Project Structure

```
DailyReflectionTree/
├── tree/
│   ├── reflection-tree.json       Part A: complete tree (30 nodes, 8 summary variants)
│   └── tree-diagram.md            Part A: Mermaid flowchart (renders on GitHub)
├── agent/
│   └── agent.py                   Part B: CLI agent (~110 lines, no dependencies)
├── transcripts/
│   ├── persona-1-transcript.md    Frustrated / Entitled / Self path
│   └── persona-2-transcript.md    Productive / Contributing / Altro path
├── write-up.md                    Design rationale and psychological grounding
├── PRD.md                         Product requirements
├── PLAN.md                        Implementation plan
└── README.md                      This file
```

---

## Node Count (Part A Requirements)

| Requirement | Minimum | This Tree |
|-------------|---------|-----------|
| Total nodes | 25+ | 30 |
| Question nodes | 8+ | 9 |
| Decision nodes | 4+ | 9 |
| Reflection nodes | 4+ | 6 |
| Bridge nodes | 2+ | 3 |
| Summary node | 1 | 1 |
| Axes covered | 3 | 3 |
| Options per question | 3-5 | 4 |
| Summary variants | 1+ | 8 |

---

## Psychological Frameworks

| Framework | Author | Used In |
|-----------|--------|---------|
| Locus of Control | Rotter (1954) | Axis 1 — internal vs external attribution |
| Growth Mindset | Dweck (2006) | Axis 1 — fixed vs adaptive framing |
| Psychological Entitlement | Campbell et al. (2004) | Axis 2 — entitlement detection |
| Organizational Citizenship Behavior | Organ (1988) | Axis 2 — discretionary effort |
| Self-Transcendence | Maslow (1969) | Axis 3 — self to altrocentric |
| Perspective-Taking | Batson (2011) | Axis 3 — radius of concern |
