# MUST Engineering (Fall 2026) — Interactive Final Exam Question Banks

A self-contained, zero-backend web hub containing **3 interactive Final Exam Question Banks** (**255 total verified problems**) for Misr University for Science and Technology (MUST) — 1st Year Engineering, Fall 2026.

---

## Quick Access — Live Interactive Question Banks

| # | Question Bank | Live Link (GitHub Pages) | Format & Count | Difficulty (30 / 50 / 20) |
| :-: | :--- | :--- | :--- | :--- |
| **0** | **Main Hub (All 3 QBs)** | [Launch Hub](https://kareemalaa233.github.io/must-engineering-fall2026-qbs/) | Landing page for all 3 banks | 255 total problems |
| **1** | **Physics I (PHY 101) — Final QB** | [Open Physics I (100 MCQs)](https://kareemalaa233.github.io/must-engineering-fall2026-qbs/qbs/physics-i-final-100.html) | **100 MCQs** (25 each A–D) | 30 Direct • 50 Medium • 20 Hard |
| **2** | **Physics I — Doppler Effect Essay QB** | [Open Doppler Essays (25 Qs)](https://kareemalaa233.github.io/must-engineering-fall2026-qbs/qbs/physics-i-doppler-25.html) | **25 AI-Corrected Essays** | 7 Direct • 13 Medium • 5 Hard |
| **3** | **Calculus I (MATH 101) — Final QB** | [Open Calculus I (130 Mixed)](https://kareemalaa233.github.io/must-engineering-fall2026-qbs/qbs/calculus-i-final-130.html) | **130 Mixed** (78 MCQ + 52 Essays) | 39 Direct • 65 Medium • 26 Hard |

---

## Direct File Access (HTML • JSON Data • Build Scripts)

| Question Bank | Standalone HTML | Verified JSON Data | Python Generator & Builder Scripts |
| :--- | :--- | :--- | :--- |
| **Physics I — Final (100)** | [`qbs/physics-i-final-100.html`](qbs/physics-i-final-100.html) | [`data/physics_i_final_100.json`](data/physics_i_final_100.json) | [`gen_ch1.py`](scripts/physics_i/gen_ch1.py)–[`gen_ch6.py`](scripts/physics_i/gen_ch6.py) • [`build_qb_app.py`](scripts/physics_i/build_qb_app.py) |
| **Physics I — Doppler (25)** | [`qbs/physics-i-doppler-25.html`](qbs/physics-i-doppler-25.html) | [`data/physics_i_doppler_25.json`](data/physics_i_doppler_25.json) | [`gen_doppler_25.py`](scripts/physics_i/gen_doppler_25.py) • [`build_doppler_essay_app.py`](scripts/physics_i/build_doppler_essay_app.py) |
| **Calculus I — Final (130)** | [`qbs/calculus-i-final-130.html`](qbs/calculus-i-final-130.html) | [`data/calculus_i_final_130.json`](data/calculus_i_final_130.json) | [`calc_u1_u2.py`](scripts/calculus_i/calc_u1_u2.py) • [`calc_u3_u4.py`](scripts/calculus_i/calc_u3_u4.py) • [`calc_u5_assemble.py`](scripts/calculus_i/calc_u5_assemble.py) • [`build_calc1_app.py`](scripts/calculus_i/build_calc1_app.py) |

> **Offline Use:** Download or clone this repo and double-click [`index.html`](index.html) in any browser—no server or internet required.

---

## Scope & Question Breakdown

- **Physics I (PHY 101) — Final QB (`100 MCQs`)**:
  Chapters 1–6 (`Ch 1: 16`, `Ch 2: 16`, `Ch 3: 17`, `Ch 4: 18`, `Ch 5: 17`, `Ch 6: 16`) covering Dimensions, Elasticity, Hydrostatics, SHM, Waves, and Sound Waves—strictly quantitative problems & ratios with omitted syllabus topics excluded. Balanced keys: `A: 25, B: 25, C: 25, D: 25`.
- **Physics I — Doppler Effect Essay QB (`25 AI Essays`)**:
  Strictly Doppler Effect only (excludes Sound Barrier/Mach & Ultrasound), covering moving sources/observers, air temperature, wavelength shifts, underwater sonar, echoes, beats, 2D angles, and wind—each with expected values, unit conversion, tolerances, `formulaHints` regex groups, and misconception `traps`.
- **Calculus I (MATH 101) — Final QB (`130 Mixed`)**:
  Units 1–5 (`U1: 24`, `U2: 26`, `U3: 20`, `U4: 30`, `U5: 30`) covering Sets, Inequalities, Functions, Limits, Asymptotes, Continuity, Differentiability, Chain/Implicit/Parametric/Inverse/Inverse-Trig Rules, Higher-Order/Leibniz, L'Hôpital, Taylor & Maclaurin, MVT/Rolle, Monotony, Extrema & Concavity. Deterministic seeded shuffle interleaves units and formats (`78 MCQ` balanced `A: 20, B: 20, C: 19, D: 19` + `52 Essays`).

---

## How These 3 QBs Were Built

1. **Structured Python Question Generation**:
   - Each bank is authored with Python generator scripts (`make_q`, `mcq`, `essay` helpers) that enforce schema validity, unique options (`assert len(set(opts)) == 4`), zero duplicate stems, and numeric accuracy computed directly in Python (e.g., `math.sqrt`, unit factors).
   - For Calculus I, `calc_u5_assemble.py` merges Units 1–5, verifies exact type/difficulty quotas, uses `random.Random(20261219)` to balance MCQ answer positions evenly across A–D, and interleaves questions across units and formats into a realistic final exam order.
2. **Self-Contained HTML Compilation**:
   - The builder scripts (`build_qb_app.py`, `build_doppler_essay_app.py`, `build_calc1_app.py`) read the assembled JSON and embed it directly into a single standalone HTML file inside a `<script>` tag (safely escaping `</script>` as `<\/script>`).
   - *Note:* `scripts/physics_i/build_qb_app.py` in the archive retains the earlier 170-question template (`all_170.json`), while the shipped `data/physics_i_final_100.json` and `qbs/physics-i-final-100.html` contain the final 100-question syllabus-trimmed bank with Zen Mode and offline math fallback.
3. **Unified Constantized Quiz Player UI**:
   - Shared slate/indigo responsive layout (Tailwind CSS v3.4.17) with Practice Mode vs. timed Exam Simulation, live progress stats, multi-criteria filtering, navigator grid, flagging, hints, step-by-step solutions, formula sheets, analytics, and JSON **Share / Export**.
   - **Zen Mode** (`setZenMode`): Hides header, sidebar, filters, and banners (`Esc` or button to exit).
   - **Persistent Client-Side State**: Separate `localStorage` keys per bank:
     - `phy101_final_100_qb_v1`
     - `phy101_doppler_25_essay_qb_v1`
     - `math101_calc1_final_130_qb_v1`
4. **Resilient Math Rendering**:
   - KaTeX v0.16.11 auto-render paired with a built-in zero-dependency offline fallback (`latexToHtml` / `formatMathHtml` / `renderMath`) in all 3 HTML apps.
5. **Two-Tier AI-Corrected Essay Engine** (Doppler 25 & Calculus I 130):
   - **Smart Rubric Engine (`evaluateWithSmartRubric`, Default, Instant)**: Parses equivalent units (`convertToTargetUnit`), fractions, and `±2%` rounding tolerance; scores out of **10 points** and checks pre-computed misconception `traps`.
   - **Optional Live Gemini 2.5 Flash Grader (`evaluateWithGeminiLive`) + 1-Click Chat Export**: Session-only API key in **AI Grader**, or copy any essay prompt for Gemini Chat.

---

## Repository Structure

```text
├── index.html                        # Main landing hub linking all 3 QBs
├── .nojekyll                         # Disables Jekyll processing on GitHub Pages
├── qbs/
│   ├── physics-i-final-100.html      # Physics I 100-Q Final QB
│   ├── physics-i-doppler-25.html     # Doppler Effect 25-Q Essay QB
│   └── calculus-i-final-130.html     # Calculus I 130-Q Final QB
├── data/
│   ├── physics_i_final_100.json      # Verified JSON question bank
│   ├── physics_i_doppler_25.json     # Verified JSON question bank
│   └── calculus_i_final_130.json     # Verified JSON question bank
└── scripts/
    ├── physics_i/                    # Python generators & HTML builders
    └── calculus_i/                   # Python generators & HTML builders
```
