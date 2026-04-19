# Persona 1 Transcript — The Frustrated / Entitled / Self-Centric Path

**Persona:** Arjun, 28, mid-level analyst. Had a genuinely difficult day — a deadline moved without warning, a colleague took credit for work Arjun did, and a meeting ran over and ate his focused work time. He arrives at this tool tired and slightly resentful.

**Path taken:** `external` locus → `entitlement` orientation → `self` radius

**Nodes visited:** START → A1_OPEN → A1_D1 → A1_Q_LOW → A1_D3 → A1_R_EXT → BRIDGE_1_2 → A2_OPEN → A2_D1 → A2_Q_ENTIT → A2_D3 → A2_R_ENTIT → BRIDGE_2_3 → A3_OPEN → A3_D1 → A3_Q_SELF → A3_D2 → A3_R_SELF → BRIDGE_3_SUM → SUMMARY → END

---

```
  --------------------------------------------------------------------

  Good evening. Take a breath. This won't take long — just a few
  questions to help you make sense of your day. There are no right
  answers here.

  --------------------------------------------------------------------

  [Press Enter to begin]

  Let's start simple. If you had to describe today in one word, what
  would it be?

  1. Productive
  2. Mixed
  3. Tough
  4. Frustrating

  Your choice (1-4): 4

  You described today as 'Frustrating'. When things got difficult,
  what was your first instinct?

  1. Figure out what I could still control
  2. Wait for someone else to step in or the situation to change
  3. Push through alone, even without a clear path
  4. Feel stuck — like there wasn't much I could do

  Your choice (1-4): 4

  Hard days pull attention outward — to what others did or didn't do,
  to what circumstances allowed or blocked. That's a natural response.
  But somewhere in today, you made at least one call. Even a small one.
  That's worth noticing.

  [Press Enter to continue]

  Now let's shift — from how you navigated today, to what you gave.

  Think about one interaction you had today. Which of these feels most
  true?

  1. I helped someone with something that wasn't strictly my responsibility
  2. I felt my effort or contribution wasn't seen or credited
  3. I did something extra without being asked
  4. I felt frustrated that others weren't carrying their share

  Your choice (1-4): 2

  When your effort wasn't seen or credited, how did you respond?

  1. I kept going — the recognition matters less than doing the work
  2. I pulled back a bit — it's hard to extend effort when it goes unseen
  3. I brought it up directly — I think it's worth naming
  4. I stayed quiet but found it hard to let go of

  Your choice (1-4): 4

  Wanting your work to be seen and valued is human. Nothing wrong with
  it. The sharper question: does the meaning of what you did depend on
  someone else acknowledging it — or is some of that meaning already
  present, independent of the credit?

  [Press Enter to continue]

  Now let's zoom out one more step — from what you gave, to who else
  was in the picture today.

  When you think about today's biggest challenge, who comes to mind?

  1. Mainly me — it was my problem to figure out
  2. My team — we were all navigating it together
  3. A specific colleague who had it harder than me today
  4. The people we ultimately serve — the customer or end user

  Your choice (1-4): 1

  Staying focused on your own work has real value. Did anything outside
  your immediate tasks cross your mind today?

  1. Not really — I was heads-down and that served me well
  2. I noticed something with a colleague but didn't pursue it
  3. I found myself thinking about how my work connects to something bigger
  4. I checked in on someone, even though it wasn't my responsibility

  Your choice (1-4): 1

  Focused effort has real value — the world needs people who stay in
  their lane and do it with care. And there's almost always a thread
  connecting your work to someone else's experience, even when it's
  invisible from where you're standing.

  [Press Enter to continue]

  Let's bring it together.

  --------------------------------------------------------------------

  Today you described as 'Frustrating'.

  On agency, you leaned external.
  On contribution, you leaned entitlement.
  On your radius of concern, you leaned self.

  An honest picture of a hard day. That's a real place to be.
  Tomorrow starts fresh.

  --------------------------------------------------------------------

  [Press Enter to finish]

  See you tomorrow.
```

---

## Branching Notes

| Decision Node | Condition Evaluated | Target |
|---------------|--------------------|----|
| A1_D1 | `A1_OPEN.answer = Frustrating` | A1_Q_LOW |
| A1_D3 | `axis1.dominant = external` (1 external signal) | A1_R_EXT |
| A2_D1 | `axis2.dominant = entitlement` (1 entitlement signal) | A2_Q_ENTIT |
| A2_D3 | `axis2.dominant = entitlement` (2 entitlement signals) | A2_R_ENTIT |
| A3_D1 | `axis3.dominant = self` (1 self signal) | A3_Q_SELF |
| A3_D2 | `axis3.dominant = self` (2 self signals) | A3_R_SELF |

**Final signals:** `axis1:external=1`, `axis2:entitlement=2`, `axis3:self=2`

**Summary variant key:** `external|entitlement|self`
