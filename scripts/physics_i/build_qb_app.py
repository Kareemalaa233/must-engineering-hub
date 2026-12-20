import json, os

with open("artifacts/file_generation/ttl=63d/intermediate/qb/all_170.json", "r", encoding="utf-8") as f:
    questions = json.load(f)

assert len(questions) == 170

# Safely embed JSON inside <script>
json_payload = json.dumps(questions, ensure_ascii=False).replace("</script>", "<\\/script>")

html_template = r'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Physics I (PHY 101) — 170-Problem Final Exam Question Bank</title>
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
    .opt-btn { transition: all 0.15s ease; }
    .opt-btn:hover:not(:disabled) { transform: translateY(-1px); }
    @media print {
      .no-print { display: none !important; }
      body { background: white !important; color: black !important; }
    }
  </style>
</head>
<body class="bg-slate-50 text-slate-900 min-h-screen flex flex-col">

  <!-- Top Header -->
  <header class="bg-slate-900 text-white border-b border-slate-800 sticky top-0 z-30 no-print">
    <div class="max-w-7xl mx-auto px-4 py-3 flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-3">
        <div class="w-10 h-10 rounded-xl bg-indigo-500 flex items-center justify-center font-extrabold text-lg shadow-sm">Φ</div>
        <div>
          <h1 class="font-bold text-base sm:text-lg leading-tight">Physics I (PHY 101) — Final Exam Question Bank</h1>
          <p class="text-xs text-slate-300">Strictly 170 Problem-Based Questions • Chapters 1–6 • MUST Engineering</p>
        </div>
      </div>

      <div class="flex flex-wrap items-center gap-2">
        <div class="inline-flex rounded-lg bg-slate-800 p-1 text-xs font-semibold">
          <button id="btnModePractice" type="button" class="px-3 py-1.5 rounded-md bg-indigo-500 text-white">Practice Mode</button>
          <button id="btnModeExam" type="button" class="px-3 py-1.5 rounded-md text-slate-300 hover:text-white">Exam Simulation</button>
        </div>
        <button id="btnFormulas" type="button" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-medium text-slate-200 border border-slate-700">Constants &amp; Formulas</button>
        <button id="btnAnalytics" type="button" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-medium text-slate-200 border border-slate-700">Analytics</button>
        <button id="btnShare" type="button" class="px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-xs font-semibold text-white">Share / Export</button>
      </div>
    </div>

    <!-- Exam Timer Bar (visible in Exam mode) -->
    <div id="examBar" class="hidden bg-indigo-950 border-t border-indigo-800 px-4 py-2">
      <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-2 text-xs">
        <div class="flex items-center gap-3">
          <span class="px-2 py-0.5 rounded bg-indigo-800 text-indigo-100 font-semibold">EXAM SIMULATION</span>
          <span class="text-slate-200">Time Remaining: <strong id="timerDisplay" class="font-mono text-amber-300 text-sm">03:00:00</strong></span>
          <button id="btnToggleTimer" type="button" class="underline text-indigo-300 hover:text-white">Pause</button>
        </div>
        <div class="flex items-center gap-3">
          <span id="examProgressLabel" class="text-slate-200">0 / 170 Answered</span>
          <button id="btnSubmitExam" type="button" class="px-3 py-1 rounded-md bg-amber-500 hover:bg-amber-400 text-slate-950 font-bold">Submit &amp; Grade Exam</button>
        </div>
      </div>
    </div>
  </header>

  <!-- Main Workspace -->
  <main class="max-w-7xl w-full mx-auto px-4 py-5 flex-1 grid grid-cols-1 lg:grid-cols-12 gap-5">

    <!-- Left Sidebar: Filters & Navigator -->
    <aside class="lg:col-span-4 xl:col-span-3 space-y-4 no-print">
      <!-- Live Stats Card -->
      <div class="bg-white rounded-2xl border border-slate-200 p-4 shadow-sm">
        <div class="flex items-center justify-between mb-2">
          <span class="text-xs font-semibold uppercase tracking-wider text-slate-500">Overall Progress</span>
          <span id="statCount" class="text-xs font-bold text-indigo-600">0 / 170</span>
        </div>
        <div class="w-full h-2 bg-slate-100 rounded-full overflow-hidden mb-3">
          <div id="statBar" class="h-full bg-indigo-600 transition-all duration-300" style="width: 0%"></div>
        </div>
        <div class="grid grid-cols-3 gap-2 text-center">
          <div class="bg-emerald-50 rounded-xl p-2">
            <div id="statCorrect" class="text-lg font-extrabold text-emerald-700">0</div>
            <div class="text-[11px] text-emerald-600 font-medium">Correct</div>
          </div>
          <div class="bg-rose-50 rounded-xl p-2">
            <div id="statWrong" class="text-lg font-extrabold text-rose-700">0</div>
            <div class="text-[11px] text-rose-600 font-medium">Wrong</div>
          </div>
          <div class="bg-amber-50 rounded-xl p-2">
            <div id="statFlagged" class="text-lg font-extrabold text-amber-700">0</div>
            <div class="text-[11px] text-amber-600 font-medium">Flagged</div>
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
          <label for="searchInput" class="block text-xs font-medium text-slate-600 mb-1">Search (# or Topic)</label>
          <input id="searchInput" type="text" placeholder="e.g. 42, pendulum, Pascal..." class="w-full px-3 py-2 text-sm rounded-xl border border-slate-300 focus:outline-none focus:ring-2 focus:ring-indigo-500" />
        </div>

        <div>
          <label for="chapterFilter" class="block text-xs font-medium text-slate-600 mb-1">Chapter</label>
          <select id="chapterFilter" class="w-full px-3 py-2 text-sm rounded-xl border border-slate-300 bg-white focus:outline-none focus:ring-2 focus:ring-indigo-500">
            <option value="all">All Chapters (170)</option>
            <option value="1">Ch 1: Dimensions &amp; Units (25)</option>
            <option value="2">Ch 2: Elastic Properties (28)</option>
            <option value="3">Ch 3: Hydrostatics (29)</option>
            <option value="4">Ch 4: Oscillatory Motion (30)</option>
            <option value="5">Ch 5: Waves &amp; Standing Waves (30)</option>
            <option value="6">Ch 6: Sound Waves (28)</option>
          </select>
        </div>

        <div class="grid grid-cols-2 gap-2">
          <div>
            <label for="diffFilter" class="block text-xs font-medium text-slate-600 mb-1">Difficulty</label>
            <select id="diffFilter" class="w-full px-2.5 py-2 text-xs rounded-xl border border-slate-300 bg-white focus:outline-none focus:ring-2 focus:ring-indigo-500">
              <option value="all">All Levels</option>
              <option value="Direct">Direct (59)</option>
              <option value="Medium">Medium (68)</option>
              <option value="Exam-Hard">Exam-Hard (43)</option>
            </select>
          </div>
          <div>
            <label for="statusFilter" class="block text-xs font-medium text-slate-600 mb-1">Status</label>
            <select id="statusFilter" class="w-full px-2.5 py-2 text-xs rounded-xl border border-slate-300 bg-white focus:outline-none focus:ring-2 focus:ring-indigo-500">
              <option value="all">All Status</option>
              <option value="unanswered">Unanswered</option>
              <option value="wrong">Incorrect Only</option>
              <option value="flagged">Flagged Only</option>
            </select>
          </div>
        </div>
      </div>

      <!-- Question Grid Navigator -->
      <div class="bg-white rounded-2xl border border-slate-200 p-4 shadow-sm">
        <div class="flex items-center justify-between mb-2">
          <h2 class="text-xs font-bold uppercase tracking-wider text-slate-500">Question Navigator</h2>
          <span id="filteredCountLabel" class="text-xs font-semibold text-slate-500">170 shown</span>
        </div>
        <div id="navGrid" class="nav-grid max-h-72 overflow-y-auto pr-1"></div>
        <div class="mt-3 pt-2 border-t border-slate-100 flex flex-wrap gap-x-3 gap-y-1 text-[11px] text-slate-500">
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm bg-emerald-500 inline-block"></span>Correct</span>
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm bg-rose-500 inline-block"></span>Wrong</span>
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm bg-indigo-500 inline-block"></span>Saved</span>
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm ring-2 ring-amber-400 inline-block"></span>Flagged</span>
        </div>
      </div>
    </aside>

    <!-- Main Question Panel -->
    <section class="lg:col-span-8 xl:col-span-9 flex flex-col gap-4">
      <div id="questionCard" class="bg-white rounded-2xl border border-slate-200 p-5 sm:p-7 shadow-sm flex-1 flex flex-col">
        <!-- Empty filter state -->
        <div id="emptyState" class="hidden py-16 text-center">
          <p class="text-slate-500 font-medium mb-3">No problems match your current filter.</p>
          <button id="btnClearEmpty" type="button" class="px-4 py-2 rounded-xl bg-indigo-600 text-white text-sm font-semibold hover:bg-indigo-500">Show All 170 Problems</button>
        </div>

        <!-- Active Question Container -->
        <div id="activeQuestionWrap" class="flex-1 flex flex-col">
          <!-- Meta badges -->
          <div class="flex flex-wrap items-center justify-between gap-2 pb-4 border-b border-slate-100">
            <div class="flex flex-wrap items-center gap-2">
              <span id="qNumberBadge" class="px-3 py-1 rounded-full bg-slate-900 text-white text-xs font-bold">Problem 1 / 170</span>
              <span id="qChapterBadge" class="px-3 py-1 rounded-full bg-indigo-50 text-indigo-700 text-xs font-semibold">Chapter 1</span>
              <span id="qDiffBadge" class="px-2.5 py-1 rounded-full text-xs font-semibold bg-emerald-50 text-emerald-700">Direct</span>
              <span id="qTopicBadge" class="px-2.5 py-1 rounded-full bg-slate-100 text-slate-600 text-xs font-medium">Topic</span>
            </div>
            <button id="btnFlag" type="button" class="px-3 py-1.5 rounded-xl border border-slate-200 text-xs font-semibold text-slate-600 hover:bg-amber-50 hover:border-amber-300 flex items-center gap-1.5">
              <span id="flagIcon">☆</span> <span id="flagText">Flag</span>
            </button>
          </div>

          <!-- Question Text -->
          <div id="qText" class="text-base sm:text-lg font-medium text-slate-900 leading-relaxed my-5"></div>

          <!-- Options -->
          <div id="optionsList" class="grid grid-cols-1 sm:grid-cols-2 gap-3 mb-5"></div>

          <!-- Hint & Solution Controls -->
          <div class="flex flex-wrap items-center gap-2 mt-auto pt-3 border-t border-slate-100">
            <button id="btnHint" type="button" class="px-3.5 py-2 rounded-xl bg-amber-50 hover:bg-amber-100 text-amber-800 text-xs font-semibold border border-amber-200">Show Hint</button>
            <button id="btnSolution" type="button" class="px-3.5 py-2 rounded-xl bg-indigo-50 hover:bg-indigo-100 text-indigo-800 text-xs font-semibold border border-indigo-200">Show Step-by-Step Solution</button>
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

          <!-- Solution Box -->
          <div id="solutionBox" class="hidden mt-4 p-4 rounded-xl bg-slate-900 text-slate-100 text-sm">
            <div class="flex items-center justify-between mb-1.5">
              <span class="font-bold text-xs uppercase tracking-wider text-emerald-400">Step-by-Step Solution</span>
              <span id="correctAnsBadge" class="text-xs font-bold px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300"></span>
            </div>
            <div id="solutionText" class="leading-relaxed"></div>
          </div>
        </div>
      </div>

      <!-- Scope Banner -->
      <div class="bg-slate-100 border border-slate-200 rounded-2xl px-4 py-3 text-xs text-slate-600 flex flex-wrap items-center justify-between gap-2 no-print">
        <span><strong>Strict Final Scope:</strong> Ch 1–6 quantitative problems only. Excluded topics (Uncertainty/Sig Figs, Coordinates, Fluid Dynamics, Surface Tension/Capillarity, Viscosity, Damped/SHM Apps, Doppler, Sound Barrier, Ultrasound) are 100% omitted.</span>
        <button id="btnResetProgress" type="button" class="text-rose-600 hover:underline font-semibold">Reset All Progress</button>
      </div>
    </section>
  </main>

  <!-- Modal: Constants & Formulas -->
  <div id="modalFormulas" class="hidden fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-2xl w-full max-h-[85vh] overflow-y-auto p-6 shadow-2xl">
      <div class="flex items-center justify-between pb-3 border-b border-slate-200 mb-4">
        <h3 class="font-bold text-lg text-slate-900">Physics I (PHY 101) — Exam Constants &amp; Formula Sheet</h3>
        <button id="closeFormulas" type="button" class="text-slate-400 hover:text-slate-700 text-xl font-bold">&times;</button>
      </div>
      <div class="space-y-4 text-sm text-slate-700" id="formulaContent">
        <div class="p-3 rounded-xl bg-slate-50 border border-slate-200">
          <div class="font-bold text-slate-900 mb-1">Standard Constants</div>
          <p>$g = 9.80\text{ m/s}^2$, $P_0 = 1.013 \times 10^5\text{ Pa} = 1\text{ atm}$, $\rho_{\text{water}} = 1000\text{ kg/m}^3$, $I_0 = 1.00 \times 10^{-12}\text{ W/m}^2$</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">Ch 2 — Elasticity</div>
          <p>$Y = \frac{F/A}{\Delta L/L_0}$, $S = \frac{F/A}{\Delta x/h}$, $B = -\frac{\Delta P}{\Delta V/V_0}$, $\nu = -\frac{\Delta d/d_0}{\Delta L/L_0}$, $W = \frac{1}{2}F\Delta L$</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">Ch 3 — Hydrostatics</div>
          <p>$P = P_0 + \rho g h$, $\frac{F_1}{A_1} = \frac{F_2}{A_2}$, $F_B = \rho_f V_{\text{disp}} g$, $F_{\text{dam}} = \frac{1}{2}\rho g w H^2$</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">Ch 4 — Oscillatory Motion</div>
          <p>$x(t) = A\cos(\omega t + \phi)$, $\omega = \sqrt{k/m}$, $v = \pm\omega\sqrt{A^2-x^2}$, $E = \frac{1}{2}kA^2$, $T_{\text{simple}} = 2\pi\sqrt{\frac{L}{g}}$, $T_{\text{phys}} = 2\pi\sqrt{\frac{I}{mgd}}$, $T_{\text{torsion}} = 2\pi\sqrt{\frac{I}{\kappa}}$</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">Ch 5 — Waves &amp; Standing Waves</div>
          <p>$y = A\sin(kx \mp \omega t + \phi)$, $v = \lambda f = \frac{\omega}{k} = \sqrt{\frac{T}{\mu}}$, $P_{\text{avg}} = \frac{1}{2}\mu\omega^2 A^2 v$, $A_{\text{res}} = 2A\cos(\phi/2)$, $f_{n,\text{string/open}} = \frac{nv}{2L}$, $f_{n,\text{closed}} = \frac{nv}{4L}\;(n=1,3,5\dots)$</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">Ch 6 — Sound Waves</div>
          <p>$v_{\text{fluid}} = \sqrt{\frac{B}{\rho}}$, $v_{\text{rod}} = \sqrt{\frac{Y}{\rho}}$, $v_{\text{air}} = 331\sqrt{1+\frac{T_C}{273}}$, $\Delta P_{\max} = \rho v \omega s_{\max}$, $I = \frac{P_{\text{avg}}}{4\pi r^2} = \frac{(\Delta P_{\max})^2}{2\rho v}$, $\beta = 10\log_{10}\left(\frac{I}{I_0}\right)$</p>
        </div>
      </div>
    </div>
  </div>

  <!-- Modal: Analytics Dashboard -->
  <div id="modalAnalytics" class="hidden fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-2xl w-full max-h-[85vh] overflow-y-auto p-6 shadow-2xl">
      <div class="flex items-center justify-between pb-3 border-b border-slate-200 mb-4">
        <h3 class="font-bold text-lg text-slate-900">Performance &amp; Mastery Analytics</h3>
        <button id="closeAnalytics" type="button" class="text-slate-400 hover:text-slate-700 text-xl font-bold">&times;</button>
      </div>
      <div id="analyticsBody" class="space-y-4"></div>
    </div>
  </div>

  <!-- Modal: Share / Export -->
  <div id="modalShare" class="hidden fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-lg w-full p-6 shadow-2xl space-y-4">
      <div class="flex items-center justify-between pb-3 border-b border-slate-200">
        <h3 class="font-bold text-lg text-slate-900">Share &amp; Export Question Bank</h3>
        <button id="closeShare" type="button" class="text-slate-400 hover:text-slate-700 text-xl font-bold">&times;</button>
      </div>
      <p class="text-sm text-slate-600">Share this standalone HTML file directly with classmates, or copy your progress snapshot below to continue on another device.</p>
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
        <button id="btnCopyProgress" type="button" class="px-4 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold">Copy Progress Code</button>
        <button id="btnDownloadJSON" type="button" class="px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-white text-sm font-semibold">Download 170-Q JSON</button>
      </div>
      <div>
        <label for="importBox" class="block text-xs font-semibold text-slate-600 mb-1">Import Progress Code (paste JSON)</label>
        <textarea id="importBox" rows="3" placeholder='{"answers":{},"flagged":[]}' class="w-full p-2.5 text-xs font-mono rounded-xl border border-slate-300 focus:outline-none focus:ring-2 focus:ring-indigo-500"></textarea>
        <button id="btnImportProgress" type="button" class="mt-2 px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-semibold">Load Progress</button>
      </div>
    </div>
  </div>

  <!-- Toast -->
  <div id="toast" class="hidden fixed bottom-5 right-5 z-50 bg-slate-900 text-white text-xs font-semibold px-4 py-2.5 rounded-xl shadow-lg"></div>

  <script>
    const QUESTIONS = __QUESTIONS_JSON__;
    const LETTERS = ['A', 'B', 'C', 'D'];
    const STORAGE_KEY = 'phy101_final_170_qb_v1';

    const state = {
      mode: 'practice', // 'practice' | 'exam'
      examSubmitted: false,
      timerSeconds: 180 * 60,
      timerRunning: false,
      timerInterval: null,
      answers: {}, // { [id]: selectedIdx }
      flagged: new Set(),
      filters: { chapter: 'all', diff: 'all', status: 'all', search: '' },
      currentIndexInFiltered: 0,
      showHint: false,
      showSolution: false
    };

    function loadState() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (!raw) return;
        const parsed = JSON.parse(raw);
        if (parsed.answers && typeof parsed.answers === 'object') state.answers = parsed.answers;
        if (Array.isArray(parsed.flagged)) state.flagged = new Set(parsed.flagged);
      } catch (e) {}
    }

    function saveState() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify({
          answers: state.answers,
          flagged: Array.from(state.flagged)
        }));
      } catch (e) {}
    }

    function showToast(msg) {
      const el = document.getElementById('toast');
      el.textContent = msg;
      el.classList.remove('hidden');
      clearTimeout(el._t);
      el._t = setTimeout(() => el.classList.add('hidden'), 2600);
    }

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
        .replace(/\\arcsin/g, 'arcsin').replace(/\\int/g, '∫')
        .replace(/\\;/g, ' ').replace(/\\,/g, ' ').replace(/\%/g, '%')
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

    function getFilteredQuestions() {
      const s = state.filters.search.trim().toLowerCase();
      return QUESTIONS.filter(q => {
        if (state.filters.chapter !== 'all' && String(q.chapter) !== state.filters.chapter) return false;
        if (state.filters.diff !== 'all' && q.difficulty !== state.filters.diff) return false;
        const ans = state.answers[q.id];
        if (state.filters.status === 'unanswered' && ans !== undefined) return false;
        if (state.filters.status === 'wrong' && (ans === undefined || ans === q.correctIndex)) return false;
        if (state.filters.status === 'flagged' && !state.flagged.has(q.id)) return false;
        if (s) {
          const hay = `${q.id} ${q.topic} ${q.chapterName} ${q.question}`.toLowerCase();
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

    function submitExam() {
      stopTimer();
      state.examSubmitted = true;
      showToast('Exam submitted! Reviewing results and solutions.');
      renderAll();
      openAnalytics();
    }

    function updateStats() {
      const answeredIds = Object.keys(state.answers);
      const totalAns = answeredIds.length;
      let correct = 0, wrong = 0;
      const reveal = state.mode === 'practice' || state.examSubmitted;
      for (const q of QUESTIONS) {
        if (state.answers[q.id] !== undefined) {
          if (state.answers[q.id] === q.correctIndex) correct++;
          else wrong++;
        }
      }
      document.getElementById('statCount').textContent = `${totalAns} / 170`;
      document.getElementById('statBar').style.width = `${(totalAns / 170) * 100}%`;
      document.getElementById('statCorrect').textContent = reveal ? correct : '—';
      document.getElementById('statWrong').textContent = reveal ? wrong : '—';
      document.getElementById('statFlagged').textContent = state.flagged.size;
      document.getElementById('examProgressLabel').textContent = `${totalAns} / 170 Answered`;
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
        const ans = state.answers[q.id];
        let cls = 'h-8 rounded-lg text-xs font-bold border transition ';
        if (ans === undefined) {
          cls += 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100';
        } else if (!reveal) {
          cls += 'bg-indigo-600 text-white border-indigo-600';
        } else if (ans === q.correctIndex) {
          cls += 'bg-emerald-500 text-white border-emerald-600';
        } else {
          cls += 'bg-rose-500 text-white border-rose-600';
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
      const ans = state.answers[q.id];
      const reveal = state.mode === 'practice' || state.examSubmitted;

      document.getElementById('qNumberBadge').textContent = `Problem ${q.id} / 170`;
      document.getElementById('qChapterBadge').textContent = q.chapterName;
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

      const qTextEl = document.getElementById('qText');
      qTextEl.textContent = q.question;

      const optsEl = document.getElementById('optionsList');
      optsEl.innerHTML = '';
      q.options.forEach((opt, i) => {
        const btn = document.createElement('button');
        btn.type = 'button';
        let cls = 'opt-btn text-left p-4 rounded-xl border-2 flex items-start gap-3 text-sm sm:text-base font-medium ';
        if (ans === undefined) {
          cls += 'border-slate-200 bg-white hover:border-indigo-400 hover:bg-indigo-50/40 text-slate-800';
        } else if (!reveal) {
          cls += (ans === i)
            ? 'border-indigo-600 bg-indigo-50 text-indigo-950'
            : 'border-slate-200 bg-white hover:border-slate-300 text-slate-700';
        } else {
          if (i === q.correctIndex) {
            cls += 'border-emerald-500 bg-emerald-50 text-emerald-950';
          } else if (ans === i) {
            cls += 'border-rose-500 bg-rose-50 text-rose-950';
          } else {
            cls += 'border-slate-200 bg-slate-50/60 text-slate-500';
          }
        }
        btn.className = cls;
        btn.innerHTML = `<span class="w-7 h-7 rounded-lg shrink-0 flex items-center justify-center text-xs font-bold ${
          ans === i ? 'bg-indigo-600 text-white' : 'bg-slate-100 text-slate-700'
        }">${LETTERS[i]}</span><span class="opt-label pt-0.5"></span>`;
        btn.querySelector('.opt-label').textContent = opt;
        btn.addEventListener('click', () => {
          state.answers[q.id] = i;
          saveState();
          if (state.mode === 'practice') {
            state.showSolution = true;
          }
          renderAll();
        });
        optsEl.appendChild(btn);
      });

      // Hint & Solution visibility
      const hintBtn = document.getElementById('btnHint');
      const solBtn = document.getElementById('btnSolution');
      const canShowHelpers = state.mode === 'practice' || state.examSubmitted;
      hintBtn.classList.toggle('hidden', !canShowHelpers);
      solBtn.classList.toggle('hidden', !canShowHelpers);

      const hintBox = document.getElementById('hintBox');
      const solBox = document.getElementById('solutionBox');
      if (canShowHelpers && state.showHint) {
        hintBox.classList.remove('hidden');
        document.getElementById('hintText').textContent = q.hint;
      } else {
        hintBox.classList.add('hidden');
      }
      if (canShowHelpers && state.showSolution) {
        solBox.classList.remove('hidden');
        document.getElementById('correctAnsBadge').textContent = `Correct: ${LETTERS[q.correctIndex]}`;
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
      const totalAns = Object.keys(state.answers).length;
      const totalCorrect = QUESTIONS.filter(q => state.answers[q.id] === q.correctIndex).length;
      const pct = totalAns ? Math.round((totalCorrect / totalAns) * 100) : 0;

      const chNames = {
        1: 'Ch 1: Dimensions & Units',
        2: 'Ch 2: Elastic Properties',
        3: 'Ch 3: Hydrostatics',
        4: 'Ch 4: Oscillatory Motion',
        5: 'Ch 5: Waves & Standing Waves',
        6: 'Ch 6: Sound Waves'
      };

      let html = `
        <div class="grid grid-cols-3 gap-3 text-center">
          <div class="p-3 rounded-xl bg-indigo-50">
            <div class="text-2xl font-extrabold text-indigo-700">${totalAns}/170</div>
            <div class="text-xs text-indigo-600 font-medium">Attempted</div>
          </div>
          <div class="p-3 rounded-xl bg-emerald-50">
            <div class="text-2xl font-extrabold text-emerald-700">${totalCorrect}</div>
            <div class="text-xs text-emerald-600 font-medium">Correct</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-100">
            <div class="text-2xl font-extrabold text-slate-800">${pct}%</div>
            <div class="text-xs text-slate-600 font-medium">Accuracy</div>
          </div>
        </div>
        <div class="space-y-2.5">
          <div class="text-xs font-bold uppercase tracking-wider text-slate-500">By Chapter</div>`;

      for (let c = 1; c <= 6; c++) {
        const qs = QUESTIONS.filter(q => q.chapter === c);
        const att = qs.filter(q => state.answers[q.id] !== undefined).length;
        const cor = qs.filter(q => state.answers[q.id] === q.correctIndex).length;
        const barPct = qs.length ? Math.round((cor / qs.length) * 100) : 0;
        html += `
          <div>
            <div class="flex justify-between text-xs font-medium mb-1">
              <span>${chNames[c]}</span>
              <span>${cor} / ${qs.length} correct (${att} attempted)</span>
            </div>
            <div class="w-full h-2 bg-slate-100 rounded-full overflow-hidden">
              <div class="h-full bg-indigo-600" style="width:${barPct}%"></div>
            </div>
          </div>`;
      }

      html += `</div><div class="space-y-2"><div class="text-xs font-bold uppercase tracking-wider text-slate-500">By Difficulty</div><div class="grid grid-cols-3 gap-2 text-center">`;
      for (const d of ['Direct', 'Medium', 'Exam-Hard']) {
        const qs = QUESTIONS.filter(q => q.difficulty === d);
        const cor = qs.filter(q => state.answers[q.id] === q.correctIndex).length;
        html += `<div class="p-2.5 rounded-xl border border-slate-200"><div class="text-sm font-bold">${cor}/${qs.length}</div><div class="text-[11px] text-slate-500">${d}</div></div>`;
      }
      html += `</div></div>`;
      body.innerHTML = html;
      document.getElementById('modalAnalytics').classList.remove('hidden');
    }

    function renderAll() {
      const filtered = getFilteredQuestions();
      updateStats();
      renderNavigator(filtered);
      renderQuestion(filtered);
    }

    // Event Listeners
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
      if (state.timerRunning) stopTimer();
      else startTimer();
    });

    document.getElementById('btnSubmitExam').addEventListener('click', submitExam);

    document.getElementById('chapterFilter').addEventListener('change', (e) => {
      state.filters.chapter = e.target.value;
      state.currentIndexInFiltered = 0;
      state.showHint = false; state.showSolution = false;
      renderAll();
    });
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
      state.filters = { chapter: 'all', diff: 'all', status: 'all', search: '' };
      document.getElementById('chapterFilter').value = 'all';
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
      if (state.flagged.has(q.id)) state.flagged.delete(q.id);
      else state.flagged.add(q.id);
      saveState();
      renderAll();
    });

    document.getElementById('btnHint').addEventListener('click', () => {
      state.showHint = !state.showHint;
      renderAll();
    });
    document.getElementById('btnSolution').addEventListener('click', () => {
      state.showSolution = !state.showSolution;
      renderAll();
    });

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
      state.answers = {};
      state.flagged = new Set();
      state.examSubmitted = false;
      state.timerSeconds = 180 * 60;
      document.getElementById('timerDisplay').textContent = formatTime(state.timerSeconds);
      saveState();
      showToast('Progress cleared.');
      renderAll();
    });

    // Modals
    document.getElementById('btnFormulas').addEventListener('click', () => {
      const m = document.getElementById('modalFormulas');
      m.classList.remove('hidden');
      renderMath(document.getElementById('formulaContent'));
    });
    document.getElementById('closeFormulas').addEventListener('click', () => document.getElementById('modalFormulas').classList.add('hidden'));

    document.getElementById('btnAnalytics').addEventListener('click', openAnalytics);
    document.getElementById('closeAnalytics').addEventListener('click', () => document.getElementById('modalAnalytics').classList.add('hidden'));

    document.getElementById('btnShare').addEventListener('click', () => document.getElementById('modalShare').classList.remove('hidden'));
    document.getElementById('closeShare').addEventListener('click', () => document.getElementById('modalShare').classList.add('hidden'));

    document.getElementById('btnCopyProgress').addEventListener('click', () => {
      const payload = JSON.stringify({ answers: state.answers, flagged: Array.from(state.flagged) });
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(payload).then(() => showToast('Progress code copied!')).catch(() => {
          const ta = document.getElementById('importBox'); ta.value = payload; ta.select(); document.execCommand('copy');
          showToast('Progress code copied!');
        });
      } else {
        const ta = document.getElementById('importBox'); ta.value = payload; ta.select(); document.execCommand('copy');
        showToast('Progress code copied!');
      }
    });

    document.getElementById('btnDownloadJSON').addEventListener('click', () => {
      const blob = new Blob([JSON.stringify(QUESTIONS, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url; a.download = 'Physics_I_170_Question_Bank.json';
      document.body.appendChild(a); a.click(); a.remove();
      URL.revokeObjectURL(url);
      showToast('Downloaded 170-question JSON!');
    });

    document.getElementById('btnImportProgress').addEventListener('click', () => {
      try {
        const parsed = JSON.parse(document.getElementById('importBox').value);
        if (parsed.answers) state.answers = parsed.answers;
        if (Array.isArray(parsed.flagged)) state.flagged = new Set(parsed.flagged);
        saveState();
        document.getElementById('modalShare').classList.add('hidden');
        showToast('Progress loaded!');
        renderAll();
      } catch (e) {
        showToast('Invalid JSON progress code.');
      }
    });

    window.addEventListener('DOMContentLoaded', () => {
      loadState();
      renderAll();
    });
    window.addEventListener('load', () => {
      renderMath(document.body);
    });
  </script>
</body>
</html>
'''

out_path = "artifacts/file_generation/ttl=63d/output/Physics_I_Final_170_QB.html"
os.makedirs(os.path.dirname(out_path), exist_ok=True)
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html_template.replace("__QUESTIONS_JSON__", json_payload))
print("Built:", out_path, "bytes:", os.path.getsize(out_path))
