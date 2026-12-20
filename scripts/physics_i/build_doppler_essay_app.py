import json

with open("artifacts/file_generation/ttl=63d/intermediate/qb/doppler_25.json", "r", encoding="utf-8") as f:
    questions = json.load(f)

assert len(questions) == 25, f"Expected 25 questions, got {len(questions)}"

json_payload = json.dumps(questions, ensure_ascii=False).replace("</script>", "<\\/script>")

html_template = r'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Physics I (PHY 101) — 25-Question Doppler Effect Essay QB</title>
  <script src="https://cdn.tailwindcss.com/3.4.17"></script>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" />
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <style>
    body { font-family: 'Inter', system-ui, -apple-system, sans-serif; }
    .katex { font-size: 1.04em; }
    .nav-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(38px, 1fr)); gap: 6px; }
    .sym-btn { transition: all 0.12s ease; }
    .sym-btn:hover { transform: translateY(-1px); }
    @media print {
      .no-print { display: none !important; }
      body { background: white !important; color: black !important; }
    }
  </style>
</head>
<body class="bg-slate-50 text-slate-900 min-h-screen flex flex-col">

  <!-- Top Header (Constantized Quiz Player) -->
  <header class="bg-slate-900 text-white border-b border-slate-800 sticky top-0 z-30 no-print">
    <div class="max-w-7xl mx-auto px-4 py-3 flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-3">
        <div class="w-10 h-10 rounded-xl bg-indigo-500 flex items-center justify-center font-extrabold text-lg shadow-sm">Φ</div>
        <div>
          <h1 class="font-bold text-base sm:text-lg leading-tight">Physics I (PHY 101) — Doppler Effect Essay QB</h1>
          <p class="text-xs text-slate-300">Strictly 25 AI-Corrected Essay Problems • Direct (7) • Medium (13) • Hard (5) • MUST Engineering</p>
        </div>
      </div>

      <div class="flex flex-wrap items-center gap-2">
        <div class="inline-flex rounded-lg bg-slate-800 p-1 text-xs font-semibold">
          <button id="btnModePractice" type="button" class="px-3 py-1.5 rounded-md bg-indigo-500 text-white">Practice Mode</button>
          <button id="btnModeExam" type="button" class="px-3 py-1.5 rounded-md text-slate-300 hover:text-white">Exam Simulation</button>
        </div>
        <button id="btnFormulas" type="button" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-medium text-slate-200 border border-slate-700">Constants &amp; Formulas</button>
        <button id="btnAIGrader" type="button" class="px-3 py-1.5 rounded-lg bg-indigo-900/80 hover:bg-indigo-800 text-xs font-semibold text-indigo-100 border border-indigo-600/60">AI Grader: <span id="aiModeBadge">Smart Rubric</span></button>
        <button id="btnAnalytics" type="button" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-medium text-slate-200 border border-slate-700">Analytics</button>
        <button id="btnShare" type="button" class="px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-xs font-semibold text-white">Share / Export</button>
      </div>
    </div>

    <!-- Exam Timer Bar -->
    <div id="examBar" class="hidden bg-indigo-950 border-t border-indigo-800 px-4 py-2">
      <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-2 text-xs">
        <div class="flex items-center gap-3">
          <span class="px-2 py-0.5 rounded bg-indigo-800 text-indigo-100 font-semibold">ESSAY EXAM SIMULATION</span>
          <span class="text-slate-200">Time Remaining: <strong id="timerDisplay" class="font-mono text-amber-300 text-sm">01:15:00</strong></span>
          <button id="btnToggleTimer" type="button" class="underline text-indigo-300 hover:text-white">Pause</button>
        </div>
        <div class="flex items-center gap-3">
          <span id="examProgressLabel" class="text-slate-200">0 / 25 Drafted</span>
          <button id="btnSubmitExam" type="button" class="px-3 py-1 rounded-md bg-amber-500 hover:bg-amber-400 text-slate-950 font-bold">Submit &amp; AI-Grade All</button>
        </div>
      </div>
    </div>
  </header>

  <!-- Main Workspace -->
  <main class="max-w-7xl w-full mx-auto px-4 py-5 flex-1 grid grid-cols-1 lg:grid-cols-12 gap-5">

    <!-- Left Sidebar: Stats, Filters & Navigator -->
    <aside class="lg:col-span-4 xl:col-span-3 space-y-4 no-print">
      <!-- Live Stats Card -->
      <div class="bg-white rounded-2xl border border-slate-200 p-4 shadow-sm">
        <div class="flex items-center justify-between mb-1.5">
          <span class="text-xs font-semibold uppercase tracking-wider text-slate-500">Overall Progress</span>
          <span id="statCount" class="text-xs font-bold text-indigo-600">0 / 25 Graded</span>
        </div>
        <div class="w-full h-2 bg-slate-100 rounded-full overflow-hidden mb-3">
          <div id="statBar" class="h-full bg-indigo-600 transition-all duration-300" style="width: 0%"></div>
        </div>
        <div class="flex items-center justify-between text-xs bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 mb-3">
          <span class="text-slate-600 font-medium">Total Essay Score</span>
          <span id="statScore" class="font-extrabold text-slate-900">0 / 250 pts</span>
        </div>
        <div class="grid grid-cols-3 gap-2 text-center">
          <div class="bg-emerald-50 rounded-xl p-2">
            <div id="statMastered" class="text-lg font-extrabold text-emerald-700">0</div>
            <div class="text-[11px] text-emerald-600 font-medium">Mastered</div>
          </div>
          <div class="bg-amber-50 rounded-xl p-2">
            <div id="statPartial" class="text-lg font-extrabold text-amber-700">0</div>
            <div class="text-[11px] text-amber-600 font-medium">Partial</div>
          </div>
          <div class="bg-rose-50 rounded-xl p-2">
            <div id="statReview" class="text-lg font-extrabold text-rose-700">0</div>
            <div class="text-[11px] text-rose-600 font-medium">Review</div>
          </div>
        </div>
      </div>

      <!-- Filters Card -->
      <div class="bg-white rounded-2xl border border-slate-200 p-4 shadow-sm space-y-3">
        <div class="flex items-center justify-between">
          <h2 class="text-xs font-bold uppercase tracking-wider text-slate-500">Filters</h2>
          <button id="btnResetFilters" type="button" class="text-xs text-indigo-600 hover:underline font-medium">Reset</button>
        </div>

        <div>
          <label for="searchInput" class="block text-xs font-medium text-slate-600 mb-1">Search (# or Concept)</label>
          <input id="searchInput" type="text" placeholder="e.g. 15, echo, sonar, wind, beat..." class="w-full px-3 py-2 text-sm rounded-xl border border-slate-300 focus:outline-none focus:ring-2 focus:ring-indigo-500" />
        </div>

        <div class="grid grid-cols-2 gap-2">
          <div>
            <label for="diffFilter" class="block text-xs font-medium text-slate-600 mb-1">Difficulty</label>
            <select id="diffFilter" class="w-full px-2.5 py-2 text-xs rounded-xl border border-slate-300 bg-white focus:outline-none focus:ring-2 focus:ring-indigo-500">
              <option value="all">All Levels (25)</option>
              <option value="Direct">Direct (7)</option>
              <option value="Medium">Medium (13)</option>
              <option value="Hard">Hard (5)</option>
            </select>
          </div>
          <div>
            <label for="statusFilter" class="block text-xs font-medium text-slate-600 mb-1">Status</label>
            <select id="statusFilter" class="w-full px-2.5 py-2 text-xs rounded-xl border border-slate-300 bg-white focus:outline-none focus:ring-2 focus:ring-indigo-500">
              <option value="all">All Status</option>
              <option value="ungraded">Ungraded</option>
              <option value="mastered">Mastered (≥8/10)</option>
              <option value="needs_review">Needs Work (&lt;8/10)</option>
              <option value="flagged">Flagged Only</option>
            </select>
          </div>
        </div>
      </div>

      <!-- Question Grid Navigator -->
      <div class="bg-white rounded-2xl border border-slate-200 p-4 shadow-sm">
        <div class="flex items-center justify-between mb-2">
          <h2 class="text-xs font-bold uppercase tracking-wider text-slate-500">Question Navigator</h2>
          <span id="filteredCountLabel" class="text-xs font-semibold text-slate-500">25 shown</span>
        </div>
        <div id="navGrid" class="nav-grid max-h-72 overflow-y-auto pr-1"></div>
        <div class="mt-3 pt-2 border-t border-slate-100 flex flex-wrap gap-x-3 gap-y-1 text-[11px] text-slate-500">
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm bg-emerald-500 inline-block"></span>≥8/10</span>
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm bg-amber-500 inline-block"></span>4–7/10</span>
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm bg-rose-500 inline-block"></span>&lt;4/10</span>
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm bg-indigo-500 inline-block"></span>Drafted</span>
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm ring-2 ring-amber-400 inline-block"></span>Flagged</span>
        </div>
      </div>
    </aside>

    <!-- Main Essay Question Panel -->
    <section class="lg:col-span-8 xl:col-span-9 flex flex-col gap-4">
      <div id="questionCard" class="bg-white rounded-2xl border border-slate-200 p-5 sm:p-7 shadow-sm flex-1 flex flex-col">
        <!-- Empty filter state -->
        <div id="emptyState" class="hidden py-16 text-center">
          <p class="text-slate-500 font-medium mb-3">No essay problems match your current filter.</p>
          <button id="btnClearEmpty" type="button" class="px-4 py-2 rounded-xl bg-indigo-600 text-white text-sm font-semibold hover:bg-indigo-500">Show All 25 Problems</button>
        </div>

        <!-- Active Question Container -->
        <div id="activeQuestionWrap" class="flex-1 flex flex-col">
          <!-- Meta badges -->
          <div class="flex flex-wrap items-center justify-between gap-2 pb-4 border-b border-slate-100">
            <div class="flex flex-wrap items-center gap-2">
              <span id="qNumberBadge" class="px-3 py-1 rounded-full bg-slate-900 text-white text-xs font-bold">Problem 1 / 25</span>
              <span class="px-3 py-1 rounded-full bg-indigo-50 text-indigo-700 text-xs font-semibold">Doppler Effect • Essay</span>
              <span id="qDiffBadge" class="px-2.5 py-1 rounded-full text-xs font-semibold bg-emerald-50 text-emerald-700">Direct</span>
              <span id="qTopicBadge" class="px-2.5 py-1 rounded-full bg-slate-100 text-slate-600 text-xs font-medium">Topic</span>
            </div>
            <button id="btnFlag" type="button" class="px-3 py-1.5 rounded-xl border border-slate-200 text-xs font-semibold text-slate-600 hover:bg-amber-50 hover:border-amber-300 flex items-center gap-1.5">
              <span id="flagIcon">☆</span> <span id="flagText">Flag</span>
            </button>
          </div>

          <!-- Question Text -->
          <div id="qText" class="text-base sm:text-lg font-medium text-slate-900 leading-relaxed my-5"></div>

          <!-- Essay Response Workspace -->
          <div class="bg-slate-50 border border-slate-200 rounded-2xl p-4 mb-5 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2">
              <label for="essayInput" class="text-xs font-bold uppercase tracking-wider text-slate-600">Your Step-by-Step Derivation &amp; Solution</label>
              <div class="flex flex-wrap items-center gap-1" id="symbolBar">
                <button type="button" data-sym="f' = " class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">f'</button>
                <button type="button" data-sym="v_o" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">v_o</button>
                <button type="button" data-sym="v_s" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">v_s</button>
                <button type="button" data-sym="λ" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">λ</button>
                <button type="button" data-sym="Δf = " class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">Δf</button>
                <button type="button" data-sym="±" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">±</button>
                <button type="button" data-sym="√(" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">√</button>
                <button type="button" data-sym="cos(" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">cos</button>
                <button type="button" data-sym="°" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">°</button>
              </div>
            </div>

            <textarea id="essayInput" rows="6" placeholder="Write your physics formula, sign convention reasoning, unit conversions (e.g., km/h → m/s), substitutions, and final answer with units...&#10;&#10;Example:&#10;Since the observer moves toward the stationary source (+v_o, v_s = 0):&#10;f' = f * (v + v_o) / v = 500 * (343 + 36) / 343 = 552.5 Hz" class="w-full p-3.5 text-sm rounded-xl border border-slate-300 bg-white text-slate-900 focus:outline-none focus:ring-2 focus:ring-indigo-500 font-normal leading-relaxed"></textarea>

            <!-- Optional Quick Final-Answer Fields (auto-generated per subpart) -->
            <div id="finalInputsWrap" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5"></div>

            <!-- Action Row -->
            <div class="flex flex-wrap items-center gap-2 pt-1">
              <button id="btnGradeEssay" type="button" class="px-4 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-bold shadow-sm flex items-center gap-2">
                <span id="gradeBtnText">AI-Correct My Essay</span>
              </button>
              <button id="btnCopyForChat" type="button" class="px-3.5 py-2.5 rounded-xl bg-white hover:bg-slate-100 text-slate-700 text-xs font-semibold border border-slate-300">Copy Essay for Gemini Chat</button>
              <button id="btnClearEssay" type="button" class="ml-auto px-3 py-2 rounded-xl text-xs font-semibold text-slate-500 hover:text-rose-600">Clear Answer</button>
            </div>
          </div>

          <!-- AI Evaluation Feedback Panel -->
          <div id="feedbackBox" class="hidden mb-5 rounded-2xl border p-4 sm:p-5 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2">
              <div class="flex items-center gap-2.5">
                <span id="fbScoreBadge" class="px-3 py-1 rounded-full text-xs font-extrabold">10 / 10</span>
                <span id="fbTitle" class="font-bold text-sm text-slate-900">AI Evaluation</span>
              </div>
              <span id="fbEngineTag" class="text-[11px] font-semibold px-2.5 py-0.5 rounded-full bg-white/80 text-slate-600 border border-slate-200">Smart Physics Rubric</span>
            </div>

            <!-- Rubric Breakdown Pills -->
            <div id="fbRubricRow" class="grid grid-cols-1 sm:grid-cols-3 gap-2 text-xs"></div>

            <!-- Detailed Diagnostic Feedback -->
            <div id="fbComments" class="text-sm leading-relaxed space-y-1.5"></div>
          </div>

          <!-- Hint & Solution Controls -->
          <div class="flex flex-wrap items-center gap-2 mt-auto pt-3 border-t border-slate-100">
            <button id="btnHint" type="button" class="px-3.5 py-2 rounded-xl bg-amber-50 hover:bg-amber-100 text-amber-800 text-xs font-semibold border border-amber-200">Show Hint</button>
            <button id="btnSolution" type="button" class="px-3.5 py-2 rounded-xl bg-indigo-50 hover:bg-indigo-100 text-indigo-800 text-xs font-semibold border border-indigo-200">Show Model Solution</button>
            <div class="ml-auto flex items-center gap-2">
              <button id="btnPrev" type="button" class="px-4 py-2 rounded-xl border border-slate-300 hover:bg-slate-100 text-sm font-semibold text-slate-700">← Prev</button>
              <button id="btnNext" type="button" class="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-sm font-semibold text-white">Next →</button>
            </div>
          </div>

          <!-- Hint Box -->
          <div id="hintBox" class="hidden mt-4 p-4 rounded-xl bg-amber-50 border border-amber-200 text-sm text-amber-950">
            <div class="font-bold text-xs uppercase tracking-wider text-amber-700 mb-1">Hint</div>
            <div id="hintText"></div>
          </div>

          <!-- Model Solution Box -->
          <div id="solutionBox" class="hidden mt-4 p-4 rounded-xl bg-slate-900 text-slate-100 text-sm">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-1.5">
              <span class="font-bold text-xs uppercase tracking-wider text-emerald-400">Model Step-by-Step Solution</span>
              <span id="expectedAnsBadge" class="text-xs font-bold px-2.5 py-0.5 rounded bg-emerald-500/20 text-emerald-300"></span>
            </div>
            <div id="solutionText" class="leading-relaxed"></div>
          </div>
        </div>
      </div>

      <!-- Scope Banner -->
      <div class="bg-slate-100 border border-slate-200 rounded-2xl px-4 py-3 text-xs text-slate-600 flex flex-wrap items-center justify-between gap-2 no-print">
        <span><strong>Strict Topic Scope:</strong> Doppler Effect essay problems only (25 problems: 7 Direct, 13 Medium, 5 Hard). Sound Barrier, Mach Waves, and Ultrasound Applications are 100% excluded.</span>
        <button id="btnResetProgress" type="button" class="text-rose-600 hover:underline font-semibold">Reset All Progress</button>
      </div>
    </section>
  </main>

  <!-- Modal: Doppler Constants & Formulas -->
  <div id="modalFormulas" class="hidden fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-2xl w-full max-h-[85vh] overflow-y-auto p-6 shadow-2xl">
      <div class="flex items-center justify-between pb-3 border-b border-slate-200 mb-4">
        <h3 class="font-bold text-lg text-slate-900">Doppler Effect — Constants &amp; Formula Sheet</h3>
        <button id="closeFormulas" type="button" class="text-slate-400 hover:text-slate-700 text-xl font-bold">&times;</button>
      </div>
      <div class="space-y-4 text-sm text-slate-700" id="formulaContent">
        <div class="p-3 rounded-xl bg-slate-50 border border-slate-200">
          <div class="font-bold text-slate-900 mb-1">Wave Speeds &amp; Conversions</div>
          <p>$v_{\text{air}}(20^\circ\text{C}) = 343\text{ m/s}$, $v_{\text{air}}(T_C) = 331\sqrt{1 + \frac{T_C}{273}}\text{ m/s}$, $v_{\text{seawater}} = 1533\text{ m/s}$, $1\text{ m/s} = 3.6\text{ km/h}$</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">General Doppler Equation &amp; Sign Convention</div>
          <p>$f' = f\left(\frac{v \pm v_o}{v \mp v_s}\right)$ — Numerator: $+v_o$ (observer toward source), $-v_o$ (observer away). Denominator: $-v_s$ (source toward observer), $+v_s$ (source away).</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">Wavelength Shift (Moving Source)</div>
          <p>$\lambda_{\text{front}} = \frac{v - v_s}{f}$, $\quad \lambda_{\text{behind}} = \frac{v + v_s}{f}$</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">Two-Observation Speed Deduction</div>
          <p>$v_s = v\left(\frac{f_{\text{app}} - f_{\text{rec}}}{f_{\text{app}} + f_{\text{rec}}}\right)$, $\quad f = \frac{2 f_{\text{app}} f_{\text{rec}}}{f_{\text{app}} + f_{\text{rec}}}$</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">Echo Reflection, Beats, 2D Angle &amp; Wind</div>
          <p><strong>Double-Shift Echo:</strong> Treat reflector as observer ($f_1$), then as moving source ($f_2$). <strong>Stationary wall echo:</strong> $f_{\text{echo}} = f\frac{v + v_s}{v - v_s}$.</p>
          <p class="mt-1"><strong>Beats:</strong> $f_{\text{beat}} = |f_1 - f_2|$. <strong>2D Radial Component:</strong> $v_{s,\text{rad}} = v_s\cos\theta$. <strong>Wind:</strong> $v_{\text{eff}} = v \pm v_{\text{wind}}$ (along wave propagation direction).</p>
        </div>
      </div>
    </div>
  </div>

  <!-- Modal: AI Grader Settings -->
  <div id="modalAI" class="hidden fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-lg w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between pb-3 border-b border-slate-200">
        <h3 class="font-bold text-lg text-slate-900">AI Essay Grader Settings</h3>
        <button id="closeAI" type="button" class="text-slate-400 hover:text-slate-700 text-xl font-bold">&times;</button>
      </div>
      <div class="space-y-3 text-sm text-slate-600">
        <div class="p-3 rounded-xl bg-emerald-50 border border-emerald-200 text-emerald-950">
          <div class="font-bold text-xs uppercase tracking-wider text-emerald-700 mb-1">Active by Default: Smart Physics Rubric Engine</div>
          <p class="text-xs leading-relaxed">Understands unit conversions (kHz↔Hz, km/h↔m/s, cm↔m), ratios, ±2% rounding tolerance, partial credit (Method 3 + Derivation 3 + Result 4 = 10 pts), and diagnoses exact Doppler mistakes (sign flips, swapped v_o/v_s, single-shift echoes).</p>
        </div>
        <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-xs uppercase tracking-wider text-slate-700">Optional: Live Gemini LLM Grading</div>
          <p class="text-xs text-slate-600">Want free-form natural-language LLM grading directly inside the app? Paste a Gemini API key below (kept only in this browser session). Leave blank to use the built-in Smart Physics Rubric Engine.</p>
          <input id="geminiKeyInput" type="password" placeholder="Optional Gemini API Key (AIza...)" class="w-full px-3 py-2 text-xs font-mono rounded-xl border border-slate-300 bg-white focus:outline-none focus:ring-2 focus:ring-indigo-500" />
          <div class="flex items-center gap-2">
            <button id="btnSaveAIKey" type="button" class="px-3.5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold">Enable Live Gemini</button>
            <button id="btnClearAIKey" type="button" class="px-3.5 py-2 rounded-xl bg-slate-200 hover:bg-slate-300 text-slate-800 text-xs font-semibold">Use Smart Rubric</button>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Modal: Analytics Dashboard -->
  <div id="modalAnalytics" class="hidden fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-2xl w-full max-h-[85vh] overflow-y-auto p-6 shadow-2xl">
      <div class="flex items-center justify-between pb-3 border-b border-slate-200 mb-4">
        <h3 class="font-bold text-lg text-slate-900">Essay Mastery &amp; Rubric Analytics</h3>
        <button id="closeAnalytics" type="button" class="text-slate-400 hover:text-slate-700 text-xl font-bold">&times;</button>
      </div>
      <div id="analyticsBody" class="space-y-4"></div>
    </div>
  </div>

  <!-- Modal: Share / Export -->
  <div id="modalShare" class="hidden fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-lg w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between pb-3 border-b border-slate-200">
        <h3 class="font-bold text-lg text-slate-900">Share &amp; Export Essay Bank</h3>
        <button id="closeShare" type="button" class="text-slate-400 hover:text-slate-700 text-xl font-bold">&times;</button>
      </div>
      <p class="text-sm text-slate-600">Copy your essays &amp; grades as a portable JSON snapshot, or export the full 25-question Doppler Effect bank.</p>
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
        <button id="btnCopyProgress" type="button" class="px-4 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold">Copy Progress Code</button>
        <button id="btnDownloadJSON" type="button" class="px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-white text-sm font-semibold">Download 25-Q JSON</button>
      </div>
      <div>
        <label for="importBox" class="block text-xs font-semibold text-slate-600 mb-1">Import Progress Code (paste JSON)</label>
        <textarea id="importBox" rows="3" placeholder='{"essays":{},"grades":{},"flagged":[]}' class="w-full p-2.5 text-xs font-mono rounded-xl border border-slate-300 focus:outline-none focus:ring-2 focus:ring-indigo-500"></textarea>
        <button id="btnImportProgress" type="button" class="mt-2 px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-semibold">Load Progress</button>
      </div>
    </div>
  </div>

  <!-- Toast -->
  <div id="toast" class="hidden fixed bottom-5 right-5 z-50 bg-slate-900 text-white text-xs font-semibold px-4 py-2.5 rounded-xl shadow-lg"></div>

  <script>
    const QUESTIONS = __QUESTIONS_JSON__;
    const TOTAL_Q = QUESTIONS.length;
    const MAX_PTS = TOTAL_Q * 10;
    const STORAGE_KEY = 'phy101_doppler_25_essay_qb_v1';

    const state = {
      mode: 'practice',
      examSubmitted: false,
      timerSeconds: 75 * 60,
      timerRunning: false,
      timerInterval: null,
      essays: {},      // { [id]: string }
      finalVals: {},   // { [id]: { [idx]: string } }
      grades: {},      // { [id]: { score, methodPts, stepPts, resultPts, status, engine, comments: [], partResults: [] } }
      flagged: new Set(),
      filters: { diff: 'all', status: 'all', search: '' },
      currentIndexInFiltered: 0,
      showHint: false,
      showSolution: false,
      geminiApiKey: ''
    };

    function loadState() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (!raw) return;
        const parsed = JSON.parse(raw);
        if (parsed.essays && typeof parsed.essays === 'object') state.essays = parsed.essays;
        if (parsed.finalVals && typeof parsed.finalVals === 'object') state.finalVals = parsed.finalVals;
        if (parsed.grades && typeof parsed.grades === 'object') state.grades = parsed.grades;
        if (Array.isArray(parsed.flagged)) state.flagged = new Set(parsed.flagged);
      } catch (e) {}
    }

    function saveState() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify({
          essays: state.essays,
          finalVals: state.finalVals,
          grades: state.grades,
          flagged: Array.from(state.flagged)
        }));
      } catch (e) {}
    }

    function showToast(msg) {
      const el = document.getElementById('toast');
      el.textContent = msg;
      el.classList.remove('hidden');
      clearTimeout(el._t);
      el._t = setTimeout(() => el.classList.add('hidden'), 2800);
    }

    function copyTextSafe(text, successMsg) {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(() => showToast(successMsg)).catch(() => fallbackCopy(text, successMsg));
      } else {
        fallbackCopy(text, successMsg);
      }
    }

    function fallbackCopy(text, successMsg) {
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); showToast(successMsg); } catch (e) { showToast('Copy failed — select manually.'); }
      document.body.removeChild(ta);
    }

    // Offline LaTeX-to-HTML fallback (prevents raw $...$ when CDN KaTeX is offline)
    function latexToHtml(expr) {
      let s = expr
        .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
        .replace(/\\left\(/g, '(').replace(/\\right\)/g, ')')
        .replace(/\\left\[/g, '[').replace(/\\right\]/g, ']')
        .replace(/\\text\{([^}]*)\}/g, '$1')
        .replace(/\\frac\{([^{}]+)\}\{([^{}]+)\}/g, '<span class="inline-flex flex-col items-center align-middle mx-0.5 leading-tight text-[0.88em]"><span class="border-b border-current px-1">$1</span><span class="px-1">$2</span></span>')
        .replace(/\\frac\{([^{}]+)\}\{([^{}]+)\}/g, '<span class="inline-flex flex-col items-center align-middle mx-0.5 leading-tight text-[0.88em]"><span class="border-b border-current px-1">$1</span><span class="px-1">$2</span></span>')
        .replace(/\\sqrt\{([^{}]+)\}/g, '√($1)')
        .replace(/\\times/g, '×').replace(/\\cdot/g, '·').replace(/\\pm/g, '±')
        .replace(/\\mp/g, '∓').replace(/\\approx/g, '≈').replace(/\\implies/g, '⇒')
        .replace(/\\propto/g, '∝').replace(/\\ll/g, '≪').replace(/\\circ/g, '°')
        .replace(/\\pi/g, 'π').replace(/\\omega/g, 'ω').replace(/\\phi/g, 'φ')
        .replace(/\\Delta/g, 'Δ').replace(/\\rho/g, 'ρ').replace(/\\lambda/g, 'λ')
        .replace(/\\mu/g, 'μ').replace(/\\theta/g, 'θ').replace(/\\alpha/g, 'α')
        .replace(/\\beta/g, 'β').replace(/\\kappa/g, 'κ').replace(/\\nu/g, 'ν')
        .replace(/\\sigma/g, 'σ').replace(/\\tau/g, 'τ').replace(/\\epsilon/g, 'ε')
        .replace(/\\sin/g, 'sin').replace(/\\cos/g, 'cos').replace(/\\log/g, 'log')
        .replace(/\\quad/g, '  ').replace(/\\;/g, ' ').replace(/\\,/g, ' ').replace(/\\%/g, '%')
        .replace(/\^\{([^}]+)\}/g, '<sup>$1</sup>')
        .replace(/\^([0-9a-zA-Z+-])/g, '<sup>$1</sup>')
        .replace(/_\{([^}]+)\}/g, '<sub>$1</sub>')
        .replace(/_([0-9a-zA-Z])/g, '<sub>$1</sub>');
      return '<span class="font-serif italic tracking-tight">' + s + '</span>';
    }

    function formatMathHtml(rawText) {
      const escaped = String(rawText)
        .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
      return escaped.replace(/\$([^$]+)\$/g, (_, inner) => latexToHtml(inner));
    }

    function renderMath(el) {
      if (typeof renderMathInElement === 'function') {
        renderMathInElement(el, {
          delimiters: [
            { left: '$$', right: '$$', display: true },
            { left: '$', right: '$', display: false }
          ],
          throwOnError: false
        });
      } else {
        const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null);
        const nodes = [];
        let n;
        while ((n = walker.nextNode())) {
          if (n.nodeValue && n.nodeValue.includes('$')) nodes.push(n);
        }
        nodes.forEach(node => {
          const span = document.createElement('span');
          span.innerHTML = formatMathHtml(node.nodeValue);
          node.parentNode.replaceChild(span, node);
        });
      }
    }

    // ==================== SMART PHYSICS RUBRIC & DIAGNOSTIC EVALUATOR ====================
    function extractCandidates(text) {
      const results = [];
      if (!text) return results;
      const clean = text.replace(/,/g, '');

      // 1. Ratios like "3:2" or "16/15"
      const ratioRe = /(\d+(?:\.\d+)?)\s*[:\/]\s*(\d+(?:\.\d+)?)/g;
      let m;
      while ((m = ratioRe.exec(clean)) !== null) {
        const a = parseFloat(m[1]), b = parseFloat(m[2]);
        if (b !== 0 && Number.isFinite(a / b)) {
          results.push({ raw: a / b, unit: '', source: m[0] });
        }
      }

      // 2. Numbers with optional scientific notation and optional units
      const numRe = /(-?\d+(?:\.\d+)?)(?:\s*(?:[x×*]\s*10\^?\(?([+-]?\d+)\)?|e([+-]?\d+)))?\s*(khz|mhz|hz|km\/h|km\/hr|kph|m\/s|cm|mm|m)?/gi;
      while ((m = numRe.exec(clean)) !== null) {
        let val = parseFloat(m[1]);
        if (!Number.isFinite(val)) continue;
        const expStr = m[2] || m[3];
        if (expStr) val *= Math.pow(10, parseInt(expStr, 10));
        const unit = (m[4] || '').toLowerCase();
        results.push({ raw: val, unit, source: m[0].trim() });
      }
      return results;
    }

    function convertToTargetUnit(val, fromUnit, targetUnit) {
      const t = (targetUnit || '').toLowerCase();
      const f = (fromUnit || '').toLowerCase();
      if (!f || f === t) return { val, converted: false };
      if (t === 'hz' && f === 'khz') return { val: val * 1000, converted: true };
      if (t === 'hz' && f === 'mhz') return { val: val * 1e6, converted: true };
      if (t === 'khz' && f === 'hz') return { val: val / 1000, converted: true };
      if (t === 'm/s' && (f === 'km/h' || f === 'km/hr' || f === 'kph')) return { val: val / 3.6, converted: true };
      if (t === 'm' && f === 'cm') return { val: val / 100, converted: true };
      if (t === 'm' && f === 'mm') return { val: val / 1000, converted: true };
      return { val, converted: false };
    }

    function evaluateWithSmartRubric(q, essayText, finalMap) {
      const trimmed = (essayText || '').trim();
      const finalCombined = Object.values(finalMap || {}).filter(Boolean).join(' ; ');
      const fullText = (trimmed + '\n' + finalCombined).trim();

      if (!fullText) {
        return {
          score: 0, methodPts: 0, stepPts: 0, resultPts: 0,
          status: 'review', engine: 'Smart Physics Rubric',
          comments: ['No solution entered yet. Write your Doppler formula, show your sign convention and substitutions, and state your final numerical result with units.'],
          partResults: q.expected.map(e => ({ label: e.label, ok: false, note: 'Missing' }))
        };
      }

      const candidates = extractCandidates(fullText);
      const comments = [];

      // 1. Check Expected Numerical Subparts (4 points max)
      let matchedExact = 0;
      let matchedClose = 0;
      const partResults = [];

      q.expected.forEach((exp, idx) => {
        const tol = (exp.tolPct || 2.0) / 100;
        const closeTol = Math.max(tol * 2.5, 0.05);
        const dedicatedStr = (finalMap && finalMap[idx]) ? String(finalMap[idx]) : '';
        const localCands = dedicatedStr ? extractCandidates(dedicatedStr).concat(candidates) : candidates;

        let bestMatch = null;
        for (const c of localCands) {
          const conv = convertToTargetUnit(c.raw, c.unit, exp.unit);
          const denom = Math.max(Math.abs(exp.value), 1e-6);
          const relErr = Math.abs(conv.val - exp.value) / denom;
          const absErr = Math.abs(conv.val - exp.value);
          if (relErr <= tol || absErr <= 0.015) {
            bestMatch = { type: 'exact', c, conv, relErr };
            break;
          }
          if (relErr <= closeTol && (!bestMatch || relErr < bestMatch.relErr)) {
            bestMatch = { type: 'close', c, conv, relErr };
          }
        }

        if (bestMatch && bestMatch.type === 'exact') {
          matchedExact++;
          const note = bestMatch.conv.converted
            ? `Correct (${bestMatch.c.source} = ${exp.value} ${exp.unit})`
            : `Correct (${exp.value} ${exp.unit})`;
          partResults.push({ label: exp.label, ok: true, note });
        } else if (bestMatch && bestMatch.type === 'close') {
          matchedClose++;
          partResults.push({ label: exp.label, ok: 'partial', note: `Close (${bestMatch.c.source}; expected ${exp.value} ${exp.unit} — keep more sig figs in intermediate steps)` });
        } else {
          partResults.push({ label: exp.label, ok: false, note: `Not matched (expected ${exp.value} ${exp.unit})` });
        }
      });

      const numParts = q.expected.length;
      const resultFrac = (matchedExact + 0.65 * matchedClose) / numParts;
      const resultPts = Math.round(resultFrac * 4 * 10) / 10;

      // 2. Check Physics Misconception Traps
      const triggeredTraps = [];
      (q.traps || []).forEach(trap => {
        const denom = Math.max(Math.abs(trap.value), 1e-6);
        const hit = candidates.some(c => Math.abs(c.raw - trap.value) / denom <= 0.025);
        if (hit) triggeredTraps.push(trap.msg);
      });

      // 3. Check Method & Formula Setup (3 points max)
      const hints = q.formulaHints || [];
      let hintHits = 0;
      hints.forEach(pat => {
        try {
          if (new RegExp(pat, 'i').test(fullText)) hintHits++;
        } catch (e) {}
      });
      const dopplerConceptRe = /(f'|f_?o|f_?1|f_?2|doppler|v_?o|v_?s|343|331|1533|toward|away|approach|reced|echo|reflect|beat|cos|wind|wavelength|λ|lambda)/i;
      const hasConcept = dopplerConceptRe.test(fullText);

      let methodPts = 0;
      if (hints.length > 0 && hintHits === hints.length) {
        methodPts = 3;
      } else if (hintHits > 0 && hasConcept) {
        methodPts = 2.5;
      } else if (hintHits > 0 || hasConcept) {
        methodPts = 1.5;
      } else if (matchedExact === numParts) {
        // Student got exact numerical answer without writing formula
        methodPts = 1.5;
      }

      // 4. Check Derivation Steps & Sign Convention (3 points max)
      const hasEq = /[=≈]/.test(trimmed);
      const hasOps = /[\+\-\*\/×÷]/.test(trimmed);
      const lineCount = trimmed.split(/\n+/).filter(l => l.trim().length > 2).length;
      const wordCount = trimmed.split(/\s+/).filter(Boolean).length;

      let stepPts = 0;
      if (wordCount >= 12 && hasEq && hasOps && (lineCount >= 2 || trimmed.length >= 65)) {
        stepPts = 3;
      } else if (hasEq && hasOps && trimmed.length >= 25) {
        stepPts = 2;
      } else if (trimmed.length >= 10) {
        stepPts = 1;
      }
      // If a trap was triggered (wrong sign or swapped variable), cap step credit appropriately
      if (triggeredTraps.length > 0 && matchedExact < numParts) {
        stepPts = Math.min(stepPts, 1.5);
      }

      const rawTotal = methodPts + stepPts + resultPts;
      const score = Math.min(10, Math.round(rawTotal));
      const status = score >= 8 ? 'mastered' : (score >= 4 ? 'partial' : 'review');

      // Construct human-like coaching feedback
      if (matchedExact === numParts && score >= 9) {
        comments.push('Excellent work! Your Doppler setup, sign convention, and final numerical result are spot-on.');
      } else if (matchedExact === numParts && score < 9) {
        comments.push('Your final numerical answer is correct, but you lost partial credit because your written derivation was too brief. On a MUST PHY 101 essay exam, always write the governing Doppler equation and explicit sign substitutions.');
      } else if (triggeredTraps.length > 0) {
        triggeredTraps.forEach(msg => comments.push('Diagnostic Alert — ' + msg));
      } else if (matchedClose > 0) {
        comments.push('Your method is on the right track, but intermediate rounding shifted your final number slightly. Carry 4 significant figures until the final step.');
      } else if (methodPts >= 2) {
        comments.push('Good physics setup — you identified the right Doppler relation, but your arithmetic or final value does not match the expected result. Double-check your numerator/denominator signs and unit conversions.');
      } else {
        comments.push('Review the Doppler sign convention carefully: use +v_o (top) / −v_s (bottom) for approaching motion, and −v_o (top) / +v_s (bottom) for receding motion. Open the Hint or Model Solution to compare your steps.');
      }

      // Check units mention if expected has unit
      const needsUnit = q.expected.some(e => e.unit);
      if (needsUnit && matchedExact === numParts) {
        const hasAnyUnit = /(hz|khz|m\/s|km\/h|m\b|cm\b)/i.test(fullText);
        if (!hasAnyUnit) {
          comments.push('Reminder: Include explicit SI units (e.g., Hz, kHz, m/s, m) next to your final answer so you never drop exam unit points.');
        }
      }

      return {
        score,
        methodPts: Math.round(methodPts * 10) / 10,
        stepPts: Math.round(stepPts * 10) / 10,
        resultPts: Math.round(resultPts * 10) / 10,
        status,
        engine: 'Smart Physics Rubric',
        comments,
        partResults
      };
    }

    async function evaluateWithGeminiLive(q, essayText, finalMap) {
      const apiKey = state.geminiApiKey.trim();
      if (!apiKey) return evaluateWithSmartRubric(q, essayText, finalMap);

      const finalSummary = q.expected.map((e, i) => `${e.label}: ${(finalMap && finalMap[i]) || '(in essay)'}`).join('; ');
      const prompt = `You are a PHY 101 university physics professor grading an essay problem on the Doppler Effect.
Problem: ${q.question}
Expected Answer(s): ${q.expected.map(e => `${e.label} = ${e.value} ${e.unit}`).join(', ')}
Model Solution: ${q.solution}

Student Essay:
${essayText || '(empty)'}
Student Quick Final Answers: ${finalSummary}

Grade fairly out of 10 points (methodPts out of 3, stepPts out of 3, resultPts out of 4). Accept equivalent units (e.g. kHz vs Hz, cm vs m) and ±2% rounding. Identify exact sign-convention or algebra mistakes if any.
Return ONLY valid JSON with keys: {"score": number, "methodPts": number, "stepPts": number, "resultPts": number, "comments": [string, ...], "partResults": [{"label": string, "ok": true|false|"partial", "note": string}]}.`;

      try {
        const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=${encodeURIComponent(apiKey)}`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            contents: [{ parts: [{ text: prompt }] }],
            generationConfig: { responseMimeType: 'application/json', temperature: 0.1 }
          })
        });
        if (!res.ok) throw new Error('API status ' + res.status);
        const data = await res.json();
        const txt = data?.candidates?.[0]?.content?.parts?.[0]?.text || '';
        const parsed = JSON.parse(txt);
        const score = Math.max(0, Math.min(10, Math.round(Number(parsed.score) || 0)));
        return {
          score,
          methodPts: Number(parsed.methodPts) || 0,
          stepPts: Number(parsed.stepPts) || 0,
          resultPts: Number(parsed.resultPts) || 0,
          status: score >= 8 ? 'mastered' : (score >= 4 ? 'partial' : 'review'),
          engine: 'Live Gemini 2.5 Flash',
          comments: Array.isArray(parsed.comments) && parsed.comments.length ? parsed.comments : ['Graded by Gemini.'],
          partResults: Array.isArray(parsed.partResults) ? parsed.partResults : []
        };
      } catch (err) {
        const fb = evaluateWithSmartRubric(q, essayText, finalMap);
        fb.comments.unshift('Live Gemini API unreachable or key invalid — graded automatically with the built-in Smart Physics Rubric.');
        return fb;
      }
    }

    // ==================== FILTERING & NAVIGATION ====================
    function getFilteredQuestions() {
      const s = state.filters.search.trim().toLowerCase();
      return QUESTIONS.filter(q => {
        if (state.filters.diff !== 'all' && q.difficulty !== state.filters.diff) return false;
        const g = state.grades[q.id];
        if (state.filters.status === 'ungraded' && g !== undefined) return false;
        if (state.filters.status === 'mastered' && (!g || g.score < 8)) return false;
        if (state.filters.status === 'needs_review' && (!g || g.score >= 8)) return false;
        if (state.filters.status === 'flagged' && !state.flagged.has(q.id)) return false;
        if (s) {
          const hay = `${q.id} ${q.topic} ${q.difficulty} ${q.question}`.toLowerCase();
          if (!hay.includes(s)) return false;
        }
        return true;
      });
    }

    function formatTime(sec) {
      const h = String(Math.floor(sec / 3600)).padStart(2, '0');
      const m = String(Math.floor((sec % 3600) / 60)).padStart(2, '0');
      const s = String(sec % 60).padStart(2, '0');
      return `${h}:${m}:${s}`;
    }

    function startTimer() {
      if (state.timerInterval) clearInterval(state.timerInterval);
      state.timerRunning = true;
      document.getElementById('btnToggleTimer').textContent = 'Pause';
      state.timerInterval = setInterval(() => {
        if (state.timerSeconds > 0) {
          state.timerSeconds--;
          document.getElementById('timerDisplay').textContent = formatTime(state.timerSeconds);
        } else {
          clearInterval(state.timerInterval);
          state.timerRunning = false;
          submitExam();
        }
      }, 1000);
    }

    function stopTimer() {
      if (state.timerInterval) clearInterval(state.timerInterval);
      state.timerRunning = false;
      document.getElementById('btnToggleTimer').textContent = 'Resume';
    }

    async function submitExam() {
      stopTimer();
      state.examSubmitted = true;
      showToast('Grading all 25 essay responses...');
      for (const q of QUESTIONS) {
        const essay = state.essays[q.id] || '';
        const finals = state.finalVals[q.id] || {};
        if (essay.trim() || Object.values(finals).some(Boolean)) {
          state.grades[q.id] = evaluateWithSmartRubric(q, essay, finals);
        } else {
          state.grades[q.id] = evaluateWithSmartRubric(q, '', {});
        }
      }
      saveState();
      renderAll();
      openAnalytics();
    }

    function updateStats() {
      const reveal = state.mode === 'practice' || state.examSubmitted;
      let gradedCount = 0, totalPts = 0, mastered = 0, partial = 0, review = 0, drafted = 0;

      for (const q of QUESTIONS) {
        const hasDraft = (state.essays[q.id] || '').trim().length > 0 || Object.values(state.finalVals[q.id] || {}).some(Boolean);
        if (hasDraft) drafted++;
        const g = state.grades[q.id];
        if (g) {
          gradedCount++;
          totalPts += g.score;
          if (g.score >= 8) mastered++;
          else if (g.score >= 4) partial++;
          else review++;
        }
      }

      document.getElementById('statCount').textContent = reveal ? `${gradedCount} / ${TOTAL_Q} Graded` : `${drafted} / ${TOTAL_Q} Drafted`;
      document.getElementById('statBar').style.width = `${((reveal ? gradedCount : drafted) / TOTAL_Q) * 100}%`;
      document.getElementById('statScore').textContent = reveal ? `${totalPts} / ${MAX_PTS} pts` : 'Hidden in Exam';
      document.getElementById('statMastered').textContent = reveal ? mastered : '—';
      document.getElementById('statPartial').textContent = reveal ? partial : '—';
      document.getElementById('statReview').textContent = reveal ? review : '—';
      document.getElementById('examProgressLabel').textContent = `${drafted} / ${TOTAL_Q} Drafted`;
      document.getElementById('aiModeBadge').textContent = state.geminiApiKey ? 'Live Gemini' : 'Smart Rubric';
    }

    function renderNavigator(filtered) {
      const grid = document.getElementById('navGrid');
      document.getElementById('filteredCountLabel').textContent = `${filtered.length} shown`;
      grid.innerHTML = '';
      const reveal = state.mode === 'practice' || state.examSubmitted;

      filtered.forEach((q, idx) => {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.textContent = q.id;
        const isCurrent = idx === state.currentIndexInFiltered;
        const g = state.grades[q.id];
        const hasDraft = (state.essays[q.id] || '').trim().length > 0 || Object.values(state.finalVals[q.id] || {}).some(Boolean);

        let cls = 'h-8 rounded-lg text-xs font-bold border transition ';
        if (reveal && g) {
          if (g.score >= 8) cls += 'bg-emerald-500 text-white border-emerald-600';
          else if (g.score >= 4) cls += 'bg-amber-500 text-white border-amber-600';
          else cls += 'bg-rose-500 text-white border-rose-600';
        } else if (hasDraft) {
          cls += 'bg-indigo-600 text-white border-indigo-600';
        } else {
          cls += 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100';
        }
        if (state.flagged.has(q.id)) cls += ' ring-2 ring-amber-400';
        if (isCurrent) cls += ' outline outline-2 outline-slate-900 outline-offset-1';
        btn.className = cls;
        btn.addEventListener('click', () => {
          state.currentIndexInFiltered = idx;
          state.showHint = false;
          state.showSolution = false;
          renderAll();
        });
        grid.appendChild(btn);
      });
    }

    function renderFeedback(q) {
      const box = document.getElementById('feedbackBox');
      const reveal = state.mode === 'practice' || state.examSubmitted;
      const g = state.grades[q.id];
      if (!reveal || !g) {
        box.classList.add('hidden');
        return;
      }
      box.classList.remove('hidden');

      const theme = g.score >= 8
        ? { box: 'bg-emerald-50/80 border-emerald-200', badge: 'bg-emerald-600 text-white', title: 'Mastered — Strong Physics Solution' }
        : g.score >= 4
        ? { box: 'bg-amber-50/80 border-amber-200', badge: 'bg-amber-500 text-white', title: 'Partial Credit — Review Feedback' }
        : { box: 'bg-rose-50/80 border-rose-200', badge: 'bg-rose-600 text-white', title: 'Needs Review — Check Sign Convention' };

      box.className = `mb-5 rounded-2xl border p-4 sm:p-5 space-y-3 ${theme.box}`;
      const badge = document.getElementById('fbScoreBadge');
      badge.className = `px-3 py-1 rounded-full text-xs font-extrabold ${theme.badge}`;
      badge.textContent = `${g.score} / 10 pts`;
      document.getElementById('fbTitle').textContent = theme.title;
      document.getElementById('fbEngineTag').textContent = g.engine || 'Smart Physics Rubric';

      const rubricRow = document.getElementById('fbRubricRow');
      rubricRow.innerHTML = `
        <div class="bg-white/90 rounded-xl px-3 py-2 border border-slate-200/80 flex justify-between"><span class="text-slate-600 font-medium">Method &amp; Formula</span><strong class="text-slate-900">${g.methodPts} / 3</strong></div>
        <div class="bg-white/90 rounded-xl px-3 py-2 border border-slate-200/80 flex justify-between"><span class="text-slate-600 font-medium">Derivation &amp; Signs</span><strong class="text-slate-900">${g.stepPts} / 3</strong></div>
        <div class="bg-white/90 rounded-xl px-3 py-2 border border-slate-200/80 flex justify-between"><span class="text-slate-600 font-medium">Final Result &amp; Units</span><strong class="text-slate-900">${g.resultPts} / 4</strong></div>
      `;

      const commEl = document.getElementById('fbComments');
      commEl.innerHTML = '';
      (g.partResults || []).forEach(pr => {
        const row = document.createElement('div');
        row.className = 'flex items-start gap-2 text-xs bg-white/80 rounded-lg px-3 py-1.5 border border-slate-200/60';
        const icon = pr.ok === true ? '✓' : (pr.ok === 'partial' ? '≈' : '✕');
        const color = pr.ok === true ? 'text-emerald-700' : (pr.ok === 'partial' ? 'text-amber-700' : 'text-rose-700');
        row.innerHTML = `<span class="font-extrabold ${color}">${icon}</span><span><strong class="text-slate-800"></strong> <span class="text-slate-600"></span></span>`;
        row.querySelector('strong').textContent = pr.label + ':';
        row.querySelectorAll('span')[2].textContent = pr.note;
        commEl.appendChild(row);
      });

      (g.comments || []).forEach(c => {
        const p = document.createElement('p');
        p.className = 'text-slate-800 pt-1';
        p.textContent = c;
        commEl.appendChild(p);
      });
    }

    function renderQuestion(filtered) {
      const emptyEl = document.getElementById('emptyState');
      const wrapEl = document.getElementById('activeQuestionWrap');
      if (filtered.length === 0) {
        emptyEl.classList.remove('hidden');
        wrapEl.classList.add('hidden');
        return;
      }
      emptyEl.classList.add('hidden');
      wrapEl.classList.remove('hidden');

      if (state.currentIndexInFiltered >= filtered.length) state.currentIndexInFiltered = 0;
      const q = filtered[state.currentIndexInFiltered];
      const reveal = state.mode === 'practice' || state.examSubmitted;

      document.getElementById('qNumberBadge').textContent = `Problem ${q.id} / ${TOTAL_Q}`;
      const diffBadge = document.getElementById('qDiffBadge');
      diffBadge.textContent = q.difficulty;
      diffBadge.className = 'px-2.5 py-1 rounded-full text-xs font-semibold ' + (
        q.difficulty === 'Direct' ? 'bg-emerald-50 text-emerald-700' :
        q.difficulty === 'Medium' ? 'bg-amber-50 text-amber-700' :
        'bg-rose-50 text-rose-700'
      );
      document.getElementById('qTopicBadge').textContent = q.topic;

      const isFlagged = state.flagged.has(q.id);
      document.getElementById('flagIcon').textContent = isFlagged ? '★' : '☆';
      document.getElementById('flagText').textContent = isFlagged ? 'Flagged' : 'Flag';

      document.getElementById('qText').textContent = q.question;

      // Populate Essay textarea
      const essayEl = document.getElementById('essayInput');
      essayEl.value = state.essays[q.id] || '';

      // Populate optional quick final-answer inputs per subpart
      const finalsWrap = document.getElementById('finalInputsWrap');
      finalsWrap.innerHTML = '';
      const savedFinals = state.finalVals[q.id] || {};
      q.expected.forEach((exp, idx) => {
        const div = document.createElement('div');
        div.className = 'bg-white border border-slate-200 rounded-xl px-3 py-2';
        const lbl = document.createElement('label');
        lbl.className = 'block text-[11px] font-semibold text-slate-500 mb-1';
        lbl.textContent = `Final ${exp.label} (optional quick box)`;
        const inp = document.createElement('input');
        inp.type = 'text';
        inp.value = savedFinals[idx] || '';
        inp.placeholder = exp.unit ? `e.g. value in ${exp.unit}` : 'e.g. ratio (1.5 or 3:2)';
        inp.className = 'w-full text-xs font-mono text-slate-900 focus:outline-none';
        inp.addEventListener('input', (e) => {
          if (!state.finalVals[q.id]) state.finalVals[q.id] = {};
          state.finalVals[q.id][idx] = e.target.value;
          saveState();
          updateStats();
        });
        div.appendChild(lbl);
        div.appendChild(inp);
        finalsWrap.appendChild(div);
      });

      // Grade button visibility in exam mode vs practice mode
      const gradeBtn = document.getElementById('btnGradeEssay');
      gradeBtn.classList.toggle('hidden', state.mode === 'exam' && !state.examSubmitted);

      renderFeedback(q);

      // Hint & Solution visibility
      const hintBtn = document.getElementById('btnHint');
      const solBtn = document.getElementById('btnSolution');
      hintBtn.classList.toggle('hidden', !reveal);
      solBtn.classList.toggle('hidden', !reveal);

      const hintBox = document.getElementById('hintBox');
      const solBox = document.getElementById('solutionBox');
      if (reveal && state.showHint) {
        hintBox.classList.remove('hidden');
        document.getElementById('hintText').textContent = q.hint;
      } else {
        hintBox.classList.add('hidden');
      }
      if (reveal && state.showSolution) {
        solBox.classList.remove('hidden');
        document.getElementById('expectedAnsBadge').textContent = q.expected.map(e => `${e.value}${e.unit ? ' ' + e.unit : ''}`).join(' | ');
        document.getElementById('solutionText').textContent = q.solution;
      } else {
        solBox.classList.add('hidden');
      }

      document.getElementById('btnPrev').disabled = state.currentIndexInFiltered === 0;
      document.getElementById('btnNext').disabled = state.currentIndexInFiltered === filtered.length - 1;

      renderMath(document.getElementById('activeQuestionWrap'));
    }

    function openAnalytics() {
      const body = document.getElementById('analyticsBody');
      const graded = QUESTIONS.filter(q => state.grades[q.id]);
      const totalPts = graded.reduce((acc, q) => acc + state.grades[q.id].score, 0);
      const avgPct = graded.length ? Math.round((totalPts / (graded.length * 10)) * 100) : 0;
      const mastered = graded.filter(q => state.grades[q.id].score >= 8).length;

      let html = `
        <div class="grid grid-cols-3 gap-3 text-center">
          <div class="p-3 rounded-xl bg-indigo-50">
            <div class="text-2xl font-extrabold text-indigo-700">${graded.length}/${TOTAL_Q}</div>
            <div class="text-xs text-indigo-600 font-medium">Essays Graded</div>
          </div>
          <div class="p-3 rounded-xl bg-emerald-50">
            <div class="text-2xl font-extrabold text-emerald-700">${totalPts}/${MAX_PTS}</div>
            <div class="text-xs text-emerald-600 font-medium">Total Points</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-100">
            <div class="text-2xl font-extrabold text-slate-800">${avgPct}%</div>
            <div class="text-xs text-slate-600 font-medium">Avg Score (${mastered} Mastered)</div>
          </div>
        </div>
        <div class="space-y-2.5">
          <div class="text-xs font-bold uppercase tracking-wider text-slate-500">Performance by Difficulty</div>`;

      for (const d of ['Direct', 'Medium', 'Hard']) {
        const qs = QUESTIONS.filter(q => q.difficulty === d);
        const pts = qs.reduce((acc, q) => acc + (state.grades[q.id] ? state.grades[q.id].score : 0), 0);
        const maxD = qs.length * 10;
        const pct = maxD ? Math.round((pts / maxD) * 100) : 0;
        html += `
          <div>
            <div class="flex justify-between text-xs font-medium mb-1">
              <span>${d} (${qs.length} problems)</span>
              <span>${pts} / ${maxD} pts (${pct}%)</span>
            </div>
            <div class="w-full h-2 bg-slate-100 rounded-full overflow-hidden">
              <div class="h-full bg-indigo-600" style="width:${pct}%"></div>
            </div>
          </div>`;
      }
      html += `</div>`;
      body.innerHTML = html;
      document.getElementById('modalAnalytics').classList.remove('hidden');
    }

    function renderAll() {
      const filtered = getFilteredQuestions();
      updateStats();
      renderNavigator(filtered);
      renderQuestion(filtered);
    }

    // ==================== EVENT LISTENERS ====================
    document.getElementById('essayInput').addEventListener('input', (e) => {
      const filtered = getFilteredQuestions();
      if (!filtered.length) return;
      const q = filtered[state.currentIndexInFiltered];
      state.essays[q.id] = e.target.value;
      saveState();
      updateStats();
    });

    document.getElementById('symbolBar').addEventListener('click', (e) => {
      const btn = e.target.closest('button[data-sym]');
      if (!btn) return;
      const sym = btn.getAttribute('data-sym');
      const ta = document.getElementById('essayInput');
      const start = ta.selectionStart || 0;
      const end = ta.selectionEnd || 0;
      ta.value = ta.value.slice(0, start) + sym + ta.value.slice(end);
      ta.focus();
      ta.selectionStart = ta.selectionEnd = start + sym.length;
      ta.dispatchEvent(new Event('input'));
    });

    document.getElementById('btnGradeEssay').addEventListener('click', async () => {
      const filtered = getFilteredQuestions();
      if (!filtered.length) return;
      const q = filtered[state.currentIndexInFiltered];
      const essay = state.essays[q.id] || '';
      const finals = state.finalVals[q.id] || {};
      const btnText = document.getElementById('gradeBtnText');
      btnText.textContent = state.geminiApiKey ? 'Grading with Gemini...' : 'Evaluating...';
      const result = state.geminiApiKey
        ? await evaluateWithGeminiLive(q, essay, finals)
        : evaluateWithSmartRubric(q, essay, finals);
      state.grades[q.id] = result;
      saveState();
      btnText.textContent = 'AI-Correct My Essay';
      renderAll();
      showToast(`Graded: ${result.score} / 10 pts`);
    });

    document.getElementById('btnCopyForChat').addEventListener('click', () => {
      const filtered = getFilteredQuestions();
      if (!filtered.length) return;
      const q = filtered[state.currentIndexInFiltered];
      const essay = state.essays[q.id] || '(No derivation written yet)';
      const finals = state.finalVals[q.id] || {};
      const fStr = q.expected.map((e, i) => `${e.label}: ${finals[i] || '(see essay)'}`).join(', ');
      const payload = `Please AI-correct my PHY 101 Doppler Effect essay solution (Problem #${q.id} — ${q.topic}, ${q.difficulty}):\n\nProblem:\n${q.question}\n\nMy Derivation:\n${essay}\n\nMy Final Answers: ${fStr}`;
      copyTextSafe(payload, 'Copied essay prompt — paste directly into Gemini Chat!');
    });

    document.getElementById('btnClearEssay').addEventListener('click', () => {
      const filtered = getFilteredQuestions();
      if (!filtered.length) return;
      const q = filtered[state.currentIndexInFiltered];
      delete state.essays[q.id];
      delete state.finalVals[q.id];
      delete state.grades[q.id];
      saveState();
      renderAll();
      showToast('Cleared response for Problem ' + q.id);
    });

    document.getElementById('btnModePractice').addEventListener('click', () => {
      state.mode = 'practice';
      stopTimer();
      document.getElementById('examBar').classList.add('hidden');
      document.getElementById('btnModePractice').className = 'px-3 py-1.5 rounded-md bg-indigo-500 text-white';
      document.getElementById('btnModeExam').className = 'px-3 py-1.5 rounded-md text-slate-300 hover:text-white';
      renderAll();
    });

    document.getElementById('btnModeExam').addEventListener('click', () => {
      state.mode = 'exam';
      state.examSubmitted = false;
      state.showHint = false;
      state.showSolution = false;
      document.getElementById('examBar').classList.remove('hidden');
      document.getElementById('btnModeExam').className = 'px-3 py-1.5 rounded-md bg-indigo-500 text-white';
      document.getElementById('btnModePractice').className = 'px-3 py-1.5 rounded-md text-slate-300 hover:text-white';
      startTimer();
      renderAll();
    });

    document.getElementById('btnToggleTimer').addEventListener('click', () => {
      if (state.timerRunning) stopTimer(); else startTimer();
    });
    document.getElementById('btnSubmitExam').addEventListener('click', submitExam);

    document.getElementById('diffFilter').addEventListener('change', (e) => {
      state.filters.diff = e.target.value;
      state.currentIndexInFiltered = 0;
      state.showHint = false; state.showSolution = false;
      renderAll();
    });
    document.getElementById('statusFilter').addEventListener('change', (e) => {
      state.filters.status = e.target.value;
      state.currentIndexInFiltered = 0;
      state.showHint = false; state.showSolution = false;
      renderAll();
    });
    document.getElementById('searchInput').addEventListener('input', (e) => {
      state.filters.search = e.target.value;
      state.currentIndexInFiltered = 0;
      renderAll();
    });

    function resetFilters() {
      state.filters = { diff: 'all', status: 'all', search: '' };
      document.getElementById('diffFilter').value = 'all';
      document.getElementById('statusFilter').value = 'all';
      document.getElementById('searchInput').value = '';
      state.currentIndexInFiltered = 0;
      renderAll();
    }
    document.getElementById('btnResetFilters').addEventListener('click', resetFilters);
    document.getElementById('btnClearEmpty').addEventListener('click', resetFilters);

    document.getElementById('btnFlag').addEventListener('click', () => {
      const filtered = getFilteredQuestions();
      if (!filtered.length) return;
      const q = filtered[state.currentIndexInFiltered];
      if (state.flagged.has(q.id)) state.flagged.delete(q.id); else state.flagged.add(q.id);
      saveState();
      renderAll();
    });

    document.getElementById('btnHint').addEventListener('click', () => { state.showHint = !state.showHint; renderAll(); });
    document.getElementById('btnSolution').addEventListener('click', () => { state.showSolution = !state.showSolution; renderAll(); });

    document.getElementById('btnPrev').addEventListener('click', () => {
      if (state.currentIndexInFiltered > 0) {
        state.currentIndexInFiltered--;
        state.showHint = false; state.showSolution = false;
        renderAll();
      }
    });
    document.getElementById('btnNext').addEventListener('click', () => {
      const filtered = getFilteredQuestions();
      if (state.currentIndexInFiltered < filtered.length - 1) {
        state.currentIndexInFiltered++;
        state.showHint = false; state.showSolution = false;
        renderAll();
      }
    });

    document.getElementById('btnResetProgress').addEventListener('click', () => {
      state.essays = {};
      state.finalVals = {};
      state.grades = {};
      state.flagged = new Set();
      state.examSubmitted = false;
      state.timerSeconds = 75 * 60;
      document.getElementById('timerDisplay').textContent = formatTime(state.timerSeconds);
      saveState();
      showToast('All essay progress cleared.');
      renderAll();
    });

    // Modals
    document.getElementById('btnFormulas').addEventListener('click', () => {
      document.getElementById('modalFormulas').classList.remove('hidden');
      renderMath(document.getElementById('formulaContent'));
    });
    document.getElementById('closeFormulas').addEventListener('click', () => document.getElementById('modalFormulas').classList.add('hidden'));

    document.getElementById('btnAIGrader').addEventListener('click', () => {
      document.getElementById('geminiKeyInput').value = state.geminiApiKey;
      document.getElementById('modalAI').classList.remove('hidden');
    });
    document.getElementById('closeAI').addEventListener('click', () => document.getElementById('modalAI').classList.add('hidden'));
    document.getElementById('btnSaveAIKey').addEventListener('click', () => {
      const k = document.getElementById('geminiKeyInput').value.trim();
      state.geminiApiKey = k;
      document.getElementById('modalAI').classList.add('hidden');
      updateStats();
      showToast(k ? 'Live Gemini 2.5 Flash grader enabled.' : 'Using built-in Smart Physics Rubric.');
    });
    document.getElementById('btnClearAIKey').addEventListener('click', () => {
      state.geminiApiKey = '';
      document.getElementById('geminiKeyInput').value = '';
      document.getElementById('modalAI').classList.add('hidden');
      updateStats();
      showToast('Switched to built-in Smart Physics Rubric.');
    });

    document.getElementById('btnAnalytics').addEventListener('click', openAnalytics);
    document.getElementById('closeAnalytics').addEventListener('click', () => document.getElementById('modalAnalytics').classList.add('hidden'));

    document.getElementById('btnShare').addEventListener('click', () => document.getElementById('modalShare').classList.remove('hidden'));
    document.getElementById('closeShare').addEventListener('click', () => document.getElementById('modalShare').classList.add('hidden'));

    document.getElementById('btnCopyProgress').addEventListener('click', () => {
      const snapshot = JSON.stringify({ essays: state.essays, finalVals: state.finalVals, grades: state.grades, flagged: Array.from(state.flagged) });
      copyTextSafe(snapshot, 'Progress JSON copied to clipboard!');
    });

    document.getElementById('btnDownloadJSON').addEventListener('click', () => {
      const blob = new Blob([JSON.stringify(QUESTIONS, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'Physics_I_Doppler_25_Essay_QB.json';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
      showToast('Downloaded 25-question Doppler JSON.');
    });

    document.getElementById('btnImportProgress').addEventListener('click', () => {
      try {
        const parsed = JSON.parse(document.getElementById('importBox').value.trim());
        if (parsed.essays && typeof parsed.essays === 'object') state.essays = parsed.essays;
        if (parsed.finalVals && typeof parsed.finalVals === 'object') state.finalVals = parsed.finalVals;
        if (parsed.grades && typeof parsed.grades === 'object') state.grades = parsed.grades;
        if (Array.isArray(parsed.flagged)) state.flagged = new Set(parsed.flagged);
        saveState();
        document.getElementById('modalShare').classList.add('hidden');
        showToast('Progress loaded!');
        renderAll();
      } catch (e) {
        showToast('Invalid JSON format.');
      }
    });

    // Close modals on backdrop click
    ['modalFormulas', 'modalAI', 'modalAnalytics', 'modalShare'].forEach(id => {
      document.getElementById(id).addEventListener('click', (e) => {
        if (e.target.id === id) e.target.classList.add('hidden');
      });
    });

    window.addEventListener('DOMContentLoaded', () => {
      loadState();
      renderAll();
    });
  </script>
</body>
</html>
'''

out_html = html_template.replace("__QUESTIONS_JSON__", json_payload)
out_path = "artifacts/file_generation/ttl=63d/output/Physics_I_Doppler_25_Essay_QB.html"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(out_html)
print(f"Built {out_path} ({len(out_html):,} bytes)")
