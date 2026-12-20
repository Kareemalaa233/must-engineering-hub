# MUST Engineering Hub

An evolving, zero-backend interactive study platform for **Misr University for Science and Technology (MUST) — Engineering**, organized by subject.

> **Live Platform Hub:** [https://kareemalaa233.github.io/must-engineering-hub/](https://kareemalaa233.github.io/must-engineering-hub/)

---

## Subjects & Live Resources

### MATH 101 — Calculus I

| Resource | Live Link | Term | Format & Count | Difficulty (30 / 50 / 20) |
| :--- | :--- | :---: | :--- | :--- |
| **Calculus I — Final QB** | [Open Calculus I (130 Mixed)](https://kareemalaa233.github.io/must-engineering-hub/qbs/calculus-i-final-130.html) | Fall 2026 | **130 Mixed** (78 MCQ + 52 Essays) | 39 Direct • 65 Medium • 26 Hard |

### PHY 101 — Physics I

| Resource | Live Link | Term | Format & Count | Difficulty (30 / 50 / 20) |
| :--- | :--- | :---: | :--- | :--- |
| **Physics I — Final QB** | [Open Physics I (100 MCQs)](https://kareemalaa233.github.io/must-engineering-hub/qbs/physics-i-final-100.html) | Fall 2026 | **100 MCQs** (25 each A–D) | 30 Direct • 50 Medium • 20 Hard |
| **Doppler Effect Essay QB** | [Open Doppler Essays (25 Qs)](https://kareemalaa233.github.io/must-engineering-hub/qbs/physics-i-doppler-25.html) | Fall 2026 | **25 AI-Corrected Essays** | 7 Direct • 13 Medium • 5 Hard |

---

## Direct File Access (HTML • JSON Data • Build Scripts)

| Subject | Resource | Standalone HTML | Verified JSON Data | Python Generator & Builder Scripts |
| :--- | :--- | :--- | :--- | :--- |
| **MATH 101** | Calculus I — Final (130) | [`qbs/calculus-i-final-130.html`](qbs/calculus-i-final-130.html) | [`data/calculus_i_final_130.json`](data/calculus_i_final_130.json) | [`calc_u1_u2.py`](scripts/calculus_i/calc_u1_u2.py) • [`calc_u3_u4.py`](scripts/calculus_i/calc_u3_u4.py) • [`calc_u5_assemble.py`](scripts/calculus_i/calc_u5_assemble.py) • [`build_calc1_app.py`](scripts/calculus_i/build_calc1_app.py) |
| **PHY 101** | Physics I — Final (100) | [`qbs/physics-i-final-100.html`](qbs/physics-i-final-100.html) | [`data/physics_i_final_100.json`](data/physics_i_final_100.json) | [`gen_ch1.py`](scripts/physics_i/gen_ch1.py)–[`gen_ch6.py`](scripts/physics_i/gen_ch6.py) • [`build_qb_app.py`](scripts/physics_i/build_qb_app.py) |
| **PHY 101** | Doppler Effect Essays (25) | [`qbs/physics-i-doppler-25.html`](qbs/physics-i-doppler-25.html) | [`data/physics_i_doppler_25.json`](data/physics_i_doppler_25.json) | [`gen_doppler_25.py`](scripts/physics_i/gen_doppler_25.py) • [`build_doppler_essay_app.py`](scripts/physics_i/build_doppler_essay_app.py) |

> **Offline Use:** Download or clone this repo and double-click [`index.html`](index.html) in any browser—no server or internet required.

---

## How the Question Banks Are Built

1. **Structured Python Generation**:
   - Helper constructors (`make_q`, `mcq`, `essay`) compute numerical values in Python and enforce assertions (unique options, valid `correctIndex`, exact total counts, zero duplicate stems).
   - For Calculus I, `calc_u5_assemble.py` uses `random.Random(20261219)` to balance MCQ answer positions across A–D (`20, 20, 19, 19`) and interleave units and formats.
2. **Self-Contained HTML Compilation**:
   - Builder scripts (`build_qb_app.py`, `build_doppler_essay_app.py`, `build_calc1_app.py`) embed the JSON dataset directly into a standalone `<script>` tag (safely escaping `</script>` as `<\/script>`).
   - *Note:* `scripts/physics_i/build_qb_app.py` retains the earlier 170-question template (`all_170.json`), while the shipped `data/physics_i_final_100.json` and `qbs/physics-i-final-100.html` contain the final 100-question syllabus-trimmed bank with Zen Mode and offline math fallback.
3. **Unified Constantized Quiz Player UI**:
   - Tailwind CSS v3.4.17 slate/indigo responsive layout with Practice vs. timed Exam Simulation, live stats, multi-criteria filtering, navigator grid, flagging, hints, solutions, formula sheets, analytics, JSON **Share / Export**, and **Zen Mode** (`setZenMode`, `Esc` to exit).
   - Isolated `localStorage` keys per bank: `math101_calc1_final_130_qb_v1`, `phy101_final_100_qb_v1`, `phy101_doppler_25_essay_qb_v1`.
4. **Resilient Math Rendering**:
   - KaTeX v0.16.11 auto-render with built-in zero-dependency offline fallback (`latexToHtml` / `formatMathHtml` / `renderMath`) in all 3 HTML apps.
5. **Two-Tier AI-Corrected Essay Engine** (Doppler 25 & Calculus I 130):
   - **Smart Rubric Engine (`evaluateWithSmartRubric`)**: Default, instant, zero-setup; handles unit conversion (`convertToTargetUnit`), fractions, `±2%` tolerance, partial credit out of 10, and misconception `traps`.
   - **Optional Live Gemini 2.5 Flash Grader (`evaluateWithGeminiLive`)**: Session-only API key inside **AI Grader**, plus 1-click Copy for Gemini Chat.

---

## Repository Structure

```text
├── index.html                        # Platform launch hub (divided by subject)
├── .nojekyll                         # Disables Jekyll processing on GitHub Pages
├── qbs/
│   ├── calculus-i-final-130.html     # MATH 101 — Calculus I (130 Qs)
│   ├── physics-i-final-100.html      # PHY 101 — Physics I (100 Qs)
│   └── physics-i-doppler-25.html     # PHY 101 — Doppler Effect Essays (25 Qs)
├── data/
│   ├── calculus_i_final_130.json
│   ├── physics_i_final_100.json
│   └── physics_i_doppler_25.json
└── scripts/
    ├── calculus_i/                   # Python generators & HTML builder
    └── physics_i/                    # Python generators & HTML builders
```
