# MUST Engineering Hub

An evolving, zero-backend interactive study platform for **Misr University for Science and Technology (MUST) — Engineering**, organized into subject blocks.

> **Live Platform Hub:** [https://kareemalaa233.github.io/must-engineering-hub/](https://kareemalaa233.github.io/must-engineering-hub/)

---

## Subjects & Live Resources

### MATH 101 — Calculus I ([Open Subject](https://kareemalaa233.github.io/must-engineering-hub/#math101))

| Resource | Live Link | Term | Format & Count |
| :--- | :--- | :---: | :--- |
| **Calculus I — Final QB** | [Open Calculus I (130 Mixed)](https://kareemalaa233.github.io/must-engineering-hub/qbs/calculus-i-final-130.html) | Fall 2026 | **130 Mixed** (78 MCQ + 52 AI Essays) |

### PHY 101 — Physics I ([Open Subject](https://kareemalaa233.github.io/must-engineering-hub/#phy101))

| Resource | Live Link | Term | Format & Count |
| :--- | :--- | :---: | :--- |
| **Physics I — Final QB** | [Open Physics I (100 MCQs)](https://kareemalaa233.github.io/must-engineering-hub/qbs/physics-i-final-100.html) | Fall 2026 | **100 MCQs** (25 each A–D) |
| **Doppler Effect Essay QB** | [Open Doppler Essays (25 Qs)](https://kareemalaa233.github.io/must-engineering-hub/qbs/physics-i-doppler-25.html) | Fall 2026 | **25 AI-Corrected Essays** |

### GE 104 — Engineering Mechanics (Statics) ([Open Subject](https://kareemalaa233.github.io/must-engineering-hub/#ge104))

| Resource | Live Link | Term | Format & Count |
| :--- | :--- | :---: | :--- |
| **Statics — Foundational MCQ QB** | [Open Statics (100 MCQs)](https://kareemalaa233.github.io/must-engineering-hub/qbs/statics-mcq-100.html) | Fall 2026 | **100 MCQs** (All Lec 7 & 12 + 29 concepts, 25 each A–D) |

---

## Unified Minimal Quiz Player

All 4 question banks share one minimal, light-header interactive quiz player:
- Clean translucent light header (`Zen Mode`, `Formula Sheet`, optional `AI Grader`, `Analytics`, `Share / Export`) — no Exam Sim or heavy dark header bar.
- Distraction-free **Zen Mode** (`Esc` to exit).
- **KaTeX v0.16.11** auto-render with built-in zero-dependency offline fallback.
- Client-side `localStorage` persistence + JSON Snapshot Copy/Import & Download.
- **Essay QBs** include the unit-aware 10-point **Smart Rubric Engine** plus optional session-only **Gemini 2.5 Flash** live grading and 1-click Copy for Gemini Chat.
- **Statics MCQ QB** includes full **A/B/C/D per-option rationale** explaining why the correct choice is right and why each of the other 3 options is wrong.

---

## Repository Structure

```text
├── index.html                        # Subject-block launcher (#math101, #phy101, #ge104)
├── .nojekyll                         # Disables Jekyll processing on GitHub Pages
├── qbs/
│   ├── calculus-i-final-130.html     # MATH 101 — Calculus I (130 Qs)
│   ├── physics-i-final-100.html      # PHY 101 — Physics I (100 Qs)
│   ├── physics-i-doppler-25.html     # PHY 101 — Doppler Effect Essays (25 Qs)
│   └── statics-mcq-100.html          # GE 104 — Statics MCQs (100 Qs)
├── data/
│   ├── calculus_i_final_130.json
│   ├── physics_i_final_100.json
│   ├── physics_i_doppler_25.json
│   └── statics_mcq_100.json
└── scripts/
    ├── calculus_i/                   # Python generators & HTML builder
    └── physics_i/                    # Python generators & HTML builders
```
