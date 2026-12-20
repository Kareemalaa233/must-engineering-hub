# MUST Engineering Hub

An evolving, zero-backend interactive study platform for **Misr University for Science and Technology (MUST) — Engineering**, organized into subject blocks with **Explanation Sources** timelines (in-platform YouTube embed popups) and **Question Banks**.

> **Live Platform Hub:** [https://kareemalaa233.github.io/must-engineering-hub/](https://kareemalaa233.github.io/must-engineering-hub/)

---

## Subjects & Live Resources

Each subject opens to **Explanation Sources** by default (ordered video timeline with formatted durations, `Mark Watched` tracking, Google Drive folder button, and distraction-free YouTube embed popup), with a tab switcher for **Question Banks**.

### MATH 101 — Calculus I
- **Explanation Sources (17 videos • `20 Hours and 20 minutes`):** [Open `#math101`](https://kareemalaa233.github.io/must-engineering-hub/#math101)
- **Question Banks:** [Open `#math101/qbs`](https://kareemalaa233.github.io/must-engineering-hub/#math101/qbs) → [Calculus I — Final QB (130 Mixed)](https://kareemalaa233.github.io/must-engineering-hub/qbs/calculus-i-final-130.html)

### PHY 101 — Physics I
- **Explanation Sources (34 videos • `17 Hours and 32 minutes`):** [Open `#phy101`](https://kareemalaa233.github.io/must-engineering-hub/#phy101)
- **Question Banks:** [Open `#phy101/qbs`](https://kareemalaa233.github.io/must-engineering-hub/#phy101/qbs) → [Physics I — Final QB (100 MCQs)](https://kareemalaa233.github.io/must-engineering-hub/qbs/physics-i-final-100.html) • [Doppler Effect Essays (25 AI Essays)](https://kareemalaa233.github.io/must-engineering-hub/qbs/physics-i-doppler-25.html)

### GE 104 — Engineering Mechanics (Statics)
- **Explanation Sources (13 videos • `15 Hours and 28 minutes`):** [Open `#ge104`](https://kareemalaa233.github.io/must-engineering-hub/#ge104)
- **Question Banks:** [Open `#ge104/qbs`](https://kareemalaa233.github.io/must-engineering-hub/#ge104/qbs) → [Statics — Foundational MCQ QB (100 MCQs)](https://kareemalaa233.github.io/must-engineering-hub/qbs/statics-mcq-100.html)

---

## Key Platform Features
- **Full Browser History & Built-In Navigation:** Home ↔ Subject ↔ Tabs ↔ Quizzes all work seamlessly with both browser Back/Forward buttons and built-in `← Back` buttons inside every subject and quiz player.
- **In-Platform YouTube Embeds:** Videos open inside a distraction-free popup modal (respecting start timestamps like Doppler at `33:54`) with `Mark Watched` tracking saved in `localStorage`.
- **Unified Minimal Quiz Player:** Shared light header across all 4 QBs (`← Back`, `Zen Mode`, `Formula Sheet`, optional `AI Grader`, `Analytics`, `Share / Export`), KaTeX v0.16.11 with offline fallback, and zero Exam Sim clutter.
- **Responsive Design:** Tuned for phones, tablets, and desktop screens.

---

## Repository Structure

```text
├── index.html                        # Subject-block launcher & video timelines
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
