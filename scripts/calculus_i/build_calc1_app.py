import json

with open("artifacts/file_generation/ttl=63d/intermediate/qb/calc1_130.json", "r", encoding="utf-8") as f:
    questions = json.load(f)

assert len(questions) == 130, f"Expected 130 questions, got {len(questions)}"

json_payload = json.dumps(questions, ensure_ascii=False).replace("</script>", "<\\/script>")

html_template = r'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Calculus I (MATH 101) — 130-Question Final Exam Question Bank</title>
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
    .opt-btn, .sym-btn { transition: all 0.14s ease; }
    .opt-btn:hover:not(:disabled), .sym-btn:hover { transform: translateY(-1px); }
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
        <div class="w-10 h-10 rounded-xl bg-indigo-500 flex items-center justify-center font-extrabold text-xl shadow-sm">∫</div>
        <div>
          <h1 class="font-bold text-base sm:text-lg leading-tight">Calculus I (MATH 101) — Final Exam Question Bank</h1>
          <p class="text-xs text-slate-300">Strictly 130 Questions • 78 MCQ + 52 AI-Corrected Essays • 30% Direct • 50% Medium • 20% Hard</p>
        </div>
      </div>

      <div class="flex flex-wrap items-center gap-2">
        <div class="inline-flex rounded-lg bg-slate-800 p-1 text-xs font-semibold">
          <button id="btnModePractice" type="button" class="px-3 py-1.5 rounded-md bg-indigo-500 text-white">Practice Mode</button>
          <button id="btnModeExam" type="button" class="px-3 py-1.5 rounded-md text-slate-300 hover:text-white">Exam Simulation</button>
        </div>
        <button id="btnFormulas" type="button" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-medium text-slate-200 border border-slate-700">Formula Sheet</button>
        <button id="btnAIGrader" type="button" class="px-3 py-1.5 rounded-lg bg-indigo-900/80 hover:bg-indigo-800 text-xs font-semibold text-indigo-100 border border-indigo-600/60">AI Grader: <span id="aiModeBadge">Smart Rubric</span></button>
        <button id="btnAnalytics" type="button" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-medium text-slate-200 border border-slate-700">Analytics</button>
        <button id="btnShare" type="button" class="px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-xs font-semibold text-white">Share / Export</button>
      </div>
    </div>

    <!-- Exam Timer Bar -->
    <div id="examBar" class="hidden bg-indigo-950 border-t border-indigo-800 px-4 py-2">
      <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-2 text-xs">
        <div class="flex items-center gap-3">
          <span class="px-2 py-0.5 rounded bg-indigo-800 text-indigo-100 font-semibold">FINAL EXAM SIMULATION</span>
          <span class="text-slate-200">Time Remaining: <strong id="timerDisplay" class="font-mono text-amber-300 text-sm">03:00:00</strong></span>
          <button id="btnToggleTimer" type="button" class="underline text-indigo-300 hover:text-white">Pause</button>
        </div>
        <div class="flex items-center gap-3">
          <span id="examProgressLabel" class="text-slate-200">0 / 130 Completed</span>
          <button id="btnSubmitExam" type="button" class="px-3 py-1 rounded-md bg-amber-500 hover:bg-amber-400 text-slate-950 font-bold">Submit &amp; Grade Exam</button>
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
          <span id="statCount" class="text-xs font-bold text-indigo-600">0 / 130</span>
        </div>
        <div class="w-full h-2 bg-slate-100 rounded-full overflow-hidden mb-3">
          <div id="statBar" class="h-full bg-indigo-600 transition-all duration-300" style="width: 0%"></div>
        </div>
        <div class="grid grid-cols-3 gap-2 text-center">
          <div class="bg-emerald-50 rounded-xl p-2">
            <div id="statCorrect" class="text-lg font-extrabold text-emerald-700">0</div>
            <div class="text-[11px] text-emerald-600 font-medium">Mastered</div>
          </div>
          <div class="bg-rose-50 rounded-xl p-2">
            <div id="statWrong" class="text-lg font-extrabold text-rose-700">0</div>
            <div class="text-[11px] text-rose-600 font-medium">Review</div>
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
          <input id="searchInput" type="text" placeholder="e.g. 42, L'Hopital, Maclaurin, cusp..." class="w-full px-3 py-2 text-sm rounded-xl border border-slate-300 focus:outline-none focus:ring-2 focus:ring-indigo-500" />
        </div>

        <div>
          <label for="unitFilter" class="block text-xs font-medium text-slate-600 mb-1">Curriculum Unit</label>
          <select id="unitFilter" class="w-full px-3 py-2 text-xs rounded-xl border border-slate-300 bg-white focus:outline-none focus:ring-2 focus:ring-indigo-500">
            <option value="all">All Units (130)</option>
            <option value="1">Unit 1: Functions, Sets &amp; Inequalities (24)</option>
            <option value="2">Unit 2: Limits &amp; Asymptotes (26)</option>
            <option value="3">Unit 3: Continuity &amp; Differentiability (20)</option>
            <option value="4">Unit 4: Differentiation &amp; Inverses (30)</option>
            <option value="5">Unit 5: Applications &amp; Series (30)</option>
          </select>
        </div>

        <div class="grid grid-cols-3 gap-1.5">
          <div>
            <label for="formatFilter" class="block text-[11px] font-medium text-slate-600 mb-1">Format</label>
            <select id="formatFilter" class="w-full px-2 py-2 text-xs rounded-xl border border-slate-300 bg-white focus:outline-none focus:ring-2 focus:ring-indigo-500">
              <option value="all">All (130)</option>
              <option value="mcq">MCQ (78)</option>
              <option value="essay">Essay (52)</option>
            </select>
          </div>
          <div>
            <label for="diffFilter" class="block text-[11px] font-medium text-slate-600 mb-1">Difficulty</label>
            <select id="diffFilter" class="w-full px-2 py-2 text-xs rounded-xl border border-slate-300 bg-white focus:outline-none focus:ring-2 focus:ring-indigo-500">
              <option value="all">All</option>
              <option value="Direct">Direct (39)</option>
              <option value="Medium">Medium (65)</option>
              <option value="Hard">Hard (26)</option>
            </select>
          </div>
          <div>
            <label for="statusFilter" class="block text-[11px] font-medium text-slate-600 mb-1">Status</label>
            <select id="statusFilter" class="w-full px-2 py-2 text-xs rounded-xl border border-slate-300 bg-white focus:outline-none focus:ring-2 focus:ring-indigo-500">
              <option value="all">All</option>
              <option value="unanswered">Pending</option>
              <option value="wrong">Review</option>
              <option value="flagged">Flagged</option>
            </select>
          </div>
        </div>
      </div>

      <!-- Question Grid Navigator -->
      <div class="bg-white rounded-2xl border border-slate-200 p-4 shadow-sm">
        <div class="flex items-center justify-between mb-2">
          <h2 class="text-xs font-bold uppercase tracking-wider text-slate-500">Question Navigator</h2>
          <span id="filteredCountLabel" class="text-xs font-semibold text-slate-500">130 shown</span>
        </div>
        <div id="navGrid" class="nav-grid max-h-72 overflow-y-auto pr-1"></div>
        <div class="mt-3 pt-2 border-t border-slate-100 flex flex-wrap gap-x-3 gap-y-1 text-[11px] text-slate-500">
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm bg-emerald-500 inline-block"></span>Correct/≥8</span>
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm bg-amber-500 inline-block"></span>Partial</span>
          <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-sm bg-rose-500 inline-block"></span>Wrong/&lt;4</span>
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
          <p class="text-slate-500 font-medium mb-3">No questions match your current filter.</p>
          <button id="btnClearEmpty" type="button" class="px-4 py-2 rounded-xl bg-indigo-600 text-white text-sm font-semibold hover:bg-indigo-500">Show All 130 Questions</button>
        </div>

        <!-- Active Question Container -->
        <div id="activeQuestionWrap" class="flex-1 flex flex-col">
          <!-- Meta badges -->
          <div class="flex flex-wrap items-center justify-between gap-2 pb-4 border-b border-slate-100">
            <div class="flex flex-wrap items-center gap-2">
              <span id="qNumberBadge" class="px-3 py-1 rounded-full bg-slate-900 text-white text-xs font-bold">Problem 1 / 130</span>
              <span id="qFormatBadge" class="px-2.5 py-1 rounded-full text-xs font-bold bg-indigo-100 text-indigo-800">MCQ</span>
              <span id="qUnitBadge" class="px-3 py-1 rounded-full bg-indigo-50 text-indigo-700 text-xs font-semibold">Unit 1</span>
              <span id="qDiffBadge" class="px-2.5 py-1 rounded-full text-xs font-semibold bg-emerald-50 text-emerald-700">Direct</span>
              <span id="qTopicBadge" class="px-2.5 py-1 rounded-full bg-slate-100 text-slate-600 text-xs font-medium">Topic</span>
            </div>
            <button id="btnFlag" type="button" class="px-3 py-1.5 rounded-xl border border-slate-200 text-xs font-semibold text-slate-600 hover:bg-amber-50 hover:border-amber-300 flex items-center gap-1.5">
              <span id="flagIcon">☆</span> <span id="flagText">Flag</span>
            </button>
          </div>

          <!-- Question Text -->
          <div id="qText" class="text-base sm:text-lg font-medium text-slate-900 leading-relaxed my-5"></div>

          <!-- MCQ Options Container -->
          <div id="optionsList" class="grid grid-cols-1 sm:grid-cols-2 gap-3 mb-5"></div>

          <!-- Essay Workspace Container (shown when q.type === 'essay') -->
          <div id="essayWorkspace" class="hidden bg-slate-50 border border-slate-200 rounded-2xl p-4 mb-5 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2">
              <label for="essayInput" class="text-xs font-bold uppercase tracking-wider text-slate-600">Your Step-by-Step Derivation &amp; Solution</label>
              <div class="flex flex-wrap items-center gap-1" id="symbolBar">
                <button type="button" data-sym="lim " class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">lim</button>
                <button type="button" data-sym="dy/dx = " class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">dy/dx</button>
                <button type="button" data-sym="f'(x) = " class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">f'(x)</button>
                <button type="button" data-sym="f''(x) = " class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">f''(x)</button>
                <button type="button" data-sym="∞" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">∞</button>
                <button type="button" data-sym="π" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">π</button>
                <button type="button" data-sym="√(" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">√</button>
                <button type="button" data-sym="≤" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">≤</button>
                <button type="button" data-sym="≥" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">≥</button>
                <button type="button" data-sym="≠" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">≠</button>
                <button type="button" data-sym="±" class="sym-btn px-2 py-0.5 rounded bg-white border border-slate-200 text-xs font-mono text-slate-700 hover:border-indigo-400">±</button>
              </div>
            </div>

            <textarea id="essayInput" rows="5" placeholder="Show your theorem/rule, algebraic steps, substitutions, and final numerical/exact result (fractions like 2/3 or decimals both accepted)..." class="w-full p-3.5 text-sm rounded-xl border border-slate-300 bg-white text-slate-900 focus:outline-none focus:ring-2 focus:ring-indigo-500 leading-relaxed"></textarea>

            <div id="finalInputsWrap" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5"></div>

            <div class="flex flex-wrap items-center gap-2 pt-1">
              <button id="btnGradeEssay" type="button" class="px-4 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-bold shadow-sm">
                <span id="gradeBtnText">AI-Correct My Essay</span>
              </button>
              <button id="btnCopyForChat" type="button" class="px-3.5 py-2.5 rounded-xl bg-white hover:bg-slate-100 text-slate-700 text-xs font-semibold border border-slate-300">Copy Essay for Gemini Chat</button>
              <button id="btnClearEssay" type="button" class="ml-auto px-3 py-2 rounded-xl text-xs font-semibold text-slate-500 hover:text-rose-600">Clear Answer</button>
            </div>
          </div>

          <!-- Essay AI Feedback Panel -->
          <div id="feedbackBox" class="hidden mb-5 rounded-2xl border p-4 sm:p-5 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2">
              <div class="flex items-center gap-2.5">
                <span id="fbScoreBadge" class="px-3 py-1 rounded-full text-xs font-extrabold">10 / 10</span>
                <span id="fbTitle" class="font-bold text-sm text-slate-900">AI Evaluation</span>
              </div>
              <span id="fbEngineTag" class="text-[11px] font-semibold px-2.5 py-0.5 rounded-full bg-white/80 text-slate-600 border border-slate-200">Smart Calculus Rubric</span>
            </div>
            <div id="fbRubricRow" class="grid grid-cols-1 sm:grid-cols-3 gap-2 text-xs"></div>
            <div id="fbComments" class="text-sm leading-relaxed space-y-1.5"></div>
          </div>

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
            <div class="flex flex-wrap items-center justify-between gap-2 mb-1.5">
              <span class="font-bold text-xs uppercase tracking-wider text-emerald-400">Step-by-Step Model Solution</span>
              <span id="correctAnsBadge" class="text-xs font-bold px-2.5 py-0.5 rounded bg-emerald-500/20 text-emerald-300"></span>
            </div>
            <div id="solutionText" class="leading-relaxed"></div>
          </div>
        </div>
      </div>

      <!-- Scope Banner -->
      <div class="bg-slate-100 border border-slate-200 rounded-2xl px-4 py-3 text-xs text-slate-600 flex flex-wrap items-center justify-between gap-2 no-print">
        <span><strong>Full MUST MATH 101 Final Scope:</strong> Sets &amp; Inequalities, Functions, Limits &amp; Asymptotes, Continuity &amp; Differentiability, Chain/Implicit/Parametric/Inverse/Inverse-Trig Rules, Higher-Order/Leibniz, L'Hôpital, Taylor &amp; Maclaurin, MVT/Rolle, Monotony, Extrema &amp; Concavity.</span>
        <button id="btnResetProgress" type="button" class="text-rose-600 hover:underline font-semibold">Reset All Progress</button>
      </div>
    </section>
  </main>

  <!-- Modal: Calculus I Formula Sheet -->
  <div id="modalFormulas" class="hidden fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-2xl w-full max-h-[85vh] overflow-y-auto p-6 shadow-2xl">
      <div class="flex items-center justify-between pb-3 border-b border-slate-200 mb-4">
        <h3 class="font-bold text-lg text-slate-900">Calculus I (MATH 101) — Complete Formula Sheet</h3>
        <button id="closeFormulas" type="button" class="text-slate-400 hover:text-slate-700 text-xl font-bold">&times;</button>
      </div>
      <div class="space-y-3.5 text-sm text-slate-700" id="formulaContent">
        <div>
          <div class="font-bold text-indigo-700">1. Limits &amp; Continuity</div>
          <p>$\lim_{u\to 0}\frac{\sin u}{u} = 1$, $\lim_{u\to 0}\frac{\tan u}{u} = 1$, $\lim_{u\to 0}\frac{1-\cos u}{u^2} = \frac{1}{2}$, $\lim_{x\to\infty}\left(1+\frac{k}{x}\right)^x = e^k$. Continuous at $c \iff f(c)$ defined, $\lim_{x\to c}f(x)$ exists, and $\lim_{x\to c}f(x)=f(c)$.</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">2. Derivative Definition, Parametric &amp; Inverses</div>
          <p>$f'(x) = \lim_{h\to 0}\frac{f(x+h)-f(x)}{h}$, $\quad \frac{dy}{dx} = \frac{dy/dt}{dx/dt}$, $\quad \frac{d^2y}{dx^2} = \frac{\frac{d}{dt}(dy/dx)}{dx/dt}$, $\quad (f^{-1})'(b) = \frac{1}{f'(a)}$ where $f(a)=b$.</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">3. Inverse Trigonometric Derivatives</div>
          <p>$(\arcsin u)' = \frac{u'}{\sqrt{1-u^2}}$, $\quad (\arccos u)' = -\frac{u'}{\sqrt{1-u^2}}$, $\quad (\arctan u)' = \frac{u'}{1+u^2}$, $\quad (\text{arcsec } u)' = \frac{u'}{|u|\sqrt{u^2-1}}$.</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">4. Taylor &amp; Maclaurin Series</div>
          <p>$f(x) = \sum_{n=0}^\infty \frac{f^{(n)}(a)}{n!}(x-a)^n$. Key Maclaurin: $e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots$, $\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \dots$, $\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots$, $\ln(1+x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \dots$.</p>
        </div>
        <div>
          <div class="font-bold text-indigo-700">5. MVT, Extrema &amp; Concavity</div>
          <p><strong>MVT:</strong> $f'(c) = \frac{f(b)-f(a)}{b-a}$. <strong>Monotony:</strong> $f'>0$ increasing, $f'<0$ decreasing. <strong>Concavity:</strong> $f''>0$ concave up, $f''<0$ concave down; sign change in $f''$ gives inflection point.</p>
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
          <div class="font-bold text-xs uppercase tracking-wider text-emerald-700 mb-1">Active by Default: Smart Calculus Rubric Engine</div>
          <p class="text-xs leading-relaxed">Automatically parses fractions (e.g., <code>2/3</code>, <code>-5/4</code>, <code>15/64</code>), decimals, <code>pi/4</code>, ±2% tolerance, awards 10-point partial credit (Method 3 + Derivation 3 + Final Result 4), and diagnoses common Calculus traps.</p>
        </div>
        <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-xs uppercase tracking-wider text-slate-700">Optional: Live Gemini 2.5 Flash LLM Grading</div>
          <p class="text-xs text-slate-600">Optionally paste a Gemini API key below (kept only in this browser session) for live natural-language LLM grading of the 52 essay questions.</p>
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
        <h3 class="font-bold text-lg text-slate-900">Calculus I Performance &amp; Mastery Analytics</h3>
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
      <p class="text-sm text-slate-600">Share this standalone HTML file directly with your classmates, copy your progress snapshot, or download the 130-question JSON bank.</p>
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
        <button id="btnCopyProgress" type="button" class="px-4 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold">Copy Progress Code</button>
        <button id="btnDownloadJSON" type="button" class="px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-white text-sm font-semibold">Download 130-Q JSON</button>
      </div>
      <div>
        <label for="importBox" class="block text-xs font-semibold text-slate-600 mb-1">Import Progress Code (paste JSON)</label>
        <textarea id="importBox" rows="3" placeholder='{"mcqAnswers":{},"essays":{},"grades":{},"flagged":[]}' class="w-full p-2.5 text-xs font-mono rounded-xl border border-slate-300 focus:outline-none focus:ring-2 focus:ring-indigo-500"></textarea>
        <button id="btnImportProgress" type="button" class="mt-2 px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-semibold">Load Progress</button>
      </div>
    </div>
  </div>

  <!-- Toast -->
  <div id="toast" class="hidden fixed bottom-5 right-5 z-50 bg-slate-900 text-white text-xs font-semibold px-4 py-2.5 rounded-xl shadow-lg"></div>

  <script>
    const QUESTIONS = __QUESTIONS_JSON__;
    const TOTAL_Q = QUESTIONS.length;
    const LETTERS = ['A', 'B', 'C', 'D'];
    const STORAGE_KEY = 'math101_calc1_final_130_qb_v1';

    const state = {
      mode: 'practice',
      examSubmitted: false,
      timerSeconds: 180 * 60,
      timerRunning: false,
      timerInterval: null,
      mcqAnswers: {},  // { [id]: selectedIdx }
      essays: {},      // { [id]: string }
      finalVals: {},   // { [id]: { [idx]: string } }
      grades: {},      // { [id]: rubricObj }
      flagged: new Set(),
      filters: { unit: 'all', format: 'all', diff: 'all', status: 'all', search: '' },
      currentIndexInFiltered: 0,
      showHint: false,
      showSolution: false,
      geminiApiKey: ''
    };

    function loadState() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (!raw) return;
        const p = JSON.parse(raw);
        if (p.mcqAnswers && typeof p.mcqAnswers === 'object') state.mcqAnswers = p.mcqAnswers;
        if (p.essays && typeof p.essays === 'object') state.essays = p.essays;
        if (p.finalVals && typeof p.finalVals === 'object') state.finalVals = p.finalVals;
        if (p.grades && typeof p.grades === 'object') state.grades = p.grades;
        if (Array.isArray(p.flagged)) state.flagged = new Set(p.flagged);
      } catch (e) {}
    }

    function saveState() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify({
          mcqAnswers: state.mcqAnswers,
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
      try { document.execCommand('copy'); showToast(successMsg); } catch (e) { showToast('Copy failed.'); }
      document.body.removeChild(ta);
    }

    // Enhanced offline LaTeX-to-HTML fallback (handles piecewise cases, sets, limits, integrals, fractions)
    function latexToHtml(expr) {
      let s = expr
        .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
        .replace(/\\begin\{cases\}([\s\S]*?)\\end\{cases\}/g, (_, body) => {
          const rows = body.split('\\\\').map(r => r.replace(/&amp;/g, ',  ').trim()).join(' ; ');
          return '{ ' + rows + ' }';
        })
        .replace(/\\left\(/g, '(').replace(/\\right\)/g, ')')
        .replace(/\\left\[/g, '[').replace(/\\right\]/g, ']')
        .replace(/\\left\./g, '').replace(/\\right\|/g, '|')
        .replace(/\\mathbb\{R\}/g, 'ℝ').replace(/\\mathbb\{Z\}/g, 'ℤ').replace(/\\mathbb\{N\}/g, 'ℕ')
        .replace(/\\text\{([^}]*)\}/g, '$1')
        .replace(/\\binom\{([^{}]+)\}\{([^{}]+)\}/g, 'C($1,$2)')
        .replace(/\\frac\{([^{}]+)\}\{([^{}]+)\}/g, '<span class="inline-flex flex-col items-center align-middle mx-0.5 leading-tight text-[0.88em]"><span class="border-b border-current px-1">$1</span><span class="px-1">$2</span></span>')
        .replace(/\\frac\{([^{}]+)\}\{([^{}]+)\}/g, '<span class="inline-flex flex-col items-center align-middle mx-0.5 leading-tight text-[0.88em]"><span class="border-b border-current px-1">$1</span><span class="px-1">$2</span></span>')
        .replace(/\\sqrt\{([^{}]+)\}/g, '√($1)')
        .replace(/\\lim_\{([^}]+)\}/g, 'lim<sub>$1</sub> ')
        .replace(/\\sum_\{([^}]+)\}\^\{([^}]+)\}/g, '∑<sub>$1</sub><sup>$2</sup> ')
        .replace(/\\to/g, '→').replace(/\\infty/g, '∞').replace(/\\implies/g, '⇒').replace(/\\iff/g, '⇔')
        .replace(/\\le/g, '≤').replace(/\\ge/g, '≥').replace(/\\neq/g, '≠').replace(/\\approx/g, '≈')
        .replace(/\\cap/g, '∩').replace(/\\cup/g, '∪').replace(/\\in/g, '∈').replace(/\\setminus/g, '\\')
        .replace(/\\circ/g, '∘').replace(/\\dots/g, '…').replace(/\\times/g, '×').replace(/\\cdot/g, '·')
        .replace(/\\pm/g, '±').replace(/\\mp/g, '∓').replace(/\\pi/g, 'π').replace(/\\theta/g, 'θ')
        .replace(/\\sin/g, 'sin').replace(/\\cos/g, 'cos').replace(/\\tan/g, 'tan')
        .replace(/\\sec/g, 'sec').replace(/\\cot/g, 'cot').replace(/\\ln/g, 'ln')
        .replace(/\\arcsin/g, 'arcsin').replace(/\\arccos/g, 'arccos').replace(/\\arctan/g, 'arctan')
        .replace(/\\cosh/g, 'cosh').replace(/\\sinh/g, 'sinh')
        .replace(/\\quad/g, '  ').replace(/\\;/g, ' ').replace(/\\,/g, ' ').replace(/\\\{/g, '{').replace(/\\\}/g, '}')
        .replace(/\^\{([^}]+)\}/g, '<sup>$1</sup>')
        .replace(/\^([0-9a-zA-Z+-])/g, '<sup>$1</sup>')
        .replace(/_\{([^}]+)\}/g, '<sub>$1</sub>')
        .replace(/_([0-9a-zA-Z])/g, '<sub>$1</sub>');
      return '<span class="font-serif italic tracking-tight">' + s + '</span>';
    }

    function formatMathHtml(rawText) {
      const escaped = String(rawText).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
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

    // ==================== SMART CALCULUS RUBRIC EVALUATOR ====================
    function extractCalcCandidates(text) {
      const results = [];
      if (!text) return results;
      const clean = text.replace(/,/g, '');

      // 1. Fractions & pi expressions: e.g. -5/4, pi/4, 2/e, 1/sqrt(3)
      const piFracRe = /(-?\d*(?:\.\d+)?)\s*(?:pi|π)\s*\/\s*(\d+(?:\.\d+)?)/gi;
      let m;
      while ((m = piFracRe.exec(clean)) !== null) {
        const num = m[1] === '' ? 1 : (m[1] === '-' ? -1 : parseFloat(m[1]));
        const den = parseFloat(m[2]);
        if (den !== 0 && Number.isFinite(num / den)) {
          results.push({ raw: (num * Math.PI) / den, source: m[0] });
        }
      }

      const fracRe = /(-?\d+(?:\.\d+)?)\s*\/\s*(-?\d+(?:\.\d+)?)/g;
      while ((m = fracRe.exec(clean)) !== null) {
        const a = parseFloat(m[1]), b = parseFloat(m[2]);
        if (b !== 0 && Number.isFinite(a / b)) {
          results.push({ raw: a / b, source: m[0] });
        }
      }

      const sqrtFracRe = /(-?\d+(?:\.\d+)?)\s*\/\s*(?:sqrt|√)\(?\s*(\d+(?:\.\d+)?)\s*\)?/gi;
      while ((m = sqrtFracRe.exec(clean)) !== null) {
        const a = parseFloat(m[1]), b = Math.sqrt(parseFloat(m[2]));
        if (b !== 0 && Number.isFinite(a / b)) results.push({ raw: a / b, source: m[0] });
      }

      const eFracRe = /(-?\d+(?:\.\d+)?)\s*\/\s*e\b/gi;
      while ((m = eFracRe.exec(clean)) !== null) {
        results.push({ raw: parseFloat(m[1]) / Math.E, source: m[0] });
      }

      // 2. Standard numbers
      const numRe = /(-?\d+(?:\.\d+)?)(?:e([+-]?\d+))?/gi;
      while ((m = numRe.exec(clean)) !== null) {
        let val = parseFloat(m[1]);
        if (!Number.isFinite(val)) continue;
        if (m[2]) val *= Math.pow(10, parseInt(m[2], 10));
        results.push({ raw: val, source: m[0] });
      }
      return results;
    }

    function evaluateWithSmartRubric(q, essayText, finalMap) {
      const trimmed = (essayText || '').trim();
      const finalCombined = Object.values(finalMap || {}).filter(Boolean).join(' ; ');
      const fullText = (trimmed + '\n' + finalCombined).trim();

      if (!fullText) {
        return {
          score: 0, methodPts: 0, stepPts: 0, resultPts: 0,
          status: 'review', engine: 'Smart Calculus Rubric',
          comments: ['No solution entered yet. Show your theorem/rule, algebraic steps, and final numerical/exact value.'],
          partResults: q.expected.map(e => ({ label: e.label, ok: false, note: 'Missing' }))
        };
      }

      const candidates = extractCalcCandidates(fullText);
      const comments = [];
      let matchedExact = 0, matchedClose = 0;
      const partResults = [];

      q.expected.forEach((exp, idx) => {
        const tol = (exp.tolPct || 2.0) / 100;
        const closeTol = Math.max(tol * 2.5, 0.05);
        const dedicatedStr = (finalMap && finalMap[idx]) ? String(finalMap[idx]) : '';
        const localCands = dedicatedStr ? extractCalcCandidates(dedicatedStr).concat(candidates) : candidates;

        let bestMatch = null;
        for (const c of localCands) {
          const denom = Math.max(Math.abs(exp.value), 1e-6);
          const relErr = Math.abs(c.raw - exp.value) / denom;
          const absErr = Math.abs(c.raw - exp.value);
          if ((exp.value === 0 && absErr <= 0.005) || (exp.value !== 0 && (relErr <= tol || absErr <= 0.01))) {
            bestMatch = { type: 'exact', c, relErr };
            break;
          }
          if (exp.value !== 0 && relErr <= closeTol && (!bestMatch || relErr < bestMatch.relErr)) {
            bestMatch = { type: 'close', c, relErr };
          }
        }

        if (bestMatch && bestMatch.type === 'exact') {
          matchedExact++;
          partResults.push({ label: exp.label, ok: true, note: `Correct (${bestMatch.c.source} ≈ ${exp.value})` });
        } else if (bestMatch && bestMatch.type === 'close') {
          matchedClose++;
          partResults.push({ label: exp.label, ok: 'partial', note: `Close (${bestMatch.c.source}; expected ${exp.value} — carry more digits)` });
        } else {
          partResults.push({ label: exp.label, ok: false, note: `Not matched (expected ${exp.value})` });
        }
      });

      const numParts = q.expected.length;
      const resultPts = Math.round(((matchedExact + 0.65 * matchedClose) / numParts) * 4 * 10) / 10;

      const triggeredTraps = [];
      (q.traps || []).forEach(trap => {
        const denom = Math.max(Math.abs(trap.value), 1e-6);
        const hit = candidates.some(c => (trap.value === 0 ? Math.abs(c.raw) <= 0.005 : Math.abs(c.raw - trap.value) / denom <= 0.025));
        if (hit && matchedExact < numParts) triggeredTraps.push(trap.msg);
      });

      const hints = q.formulaHints || [];
      let hintHits = 0;
      hints.forEach(pat => { try { if (new RegExp(pat, 'i').test(fullText)) hintHits++; } catch (e) {} });
      const calcConceptRe = /(lim|deriv|f'|f''|dy\/dx|hopital|l'hopital|taylor|maclaurin|rolle|mvt|mean value|ivt|squeeze|sandwich|asymptote|continu|discontinu|cusp|corner|inflection|concave|critical|chain|implicit|parametric|inverse|ln|sin|cos|tan|arctan|arcsin)/i;
      const hasConcept = calcConceptRe.test(fullText);

      let methodPts = 0;
      if (hints.length > 0 && hintHits === hints.length) methodPts = 3;
      else if (hintHits > 0 && hasConcept) methodPts = 2.5;
      else if (hintHits > 0 || hasConcept) methodPts = 1.5;
      else if (matchedExact === numParts) methodPts = 1.5;

      const hasEq = /[=≈<>≤≥]/.test(trimmed);
      const hasOps = /[\+\-\*\/×÷]/.test(trimmed);
      const lineCount = trimmed.split(/\n+/).filter(l => l.trim().length > 2).length;
      const wordCount = trimmed.split(/\s+/).filter(Boolean).length;

      let stepPts = 0;
      if (wordCount >= 10 && hasEq && hasOps && (lineCount >= 2 || trimmed.length >= 55)) stepPts = 3;
      else if (hasEq && hasOps && trimmed.length >= 20) stepPts = 2;
      else if (trimmed.length >= 8) stepPts = 1;
      if (triggeredTraps.length > 0 && matchedExact < numParts) stepPts = Math.min(stepPts, 1.5);

      const score = Math.min(10, Math.round(methodPts + stepPts + resultPts));
      const status = score >= 8 ? 'mastered' : (score >= 4 ? 'partial' : 'review');

      if (matchedExact === numParts && score >= 9) {
        comments.push('Excellent work! Your theorem setup, derivation steps, and final result are all verified.');
      } else if (matchedExact === numParts) {
        comments.push('Your final value is correct, though writing out the explicit calculus steps/theorems will secure full essay credit on the final exam.');
      } else if (triggeredTraps.length > 0) {
        triggeredTraps.forEach(msg => comments.push('Diagnostic Alert — ' + msg));
      } else if (matchedClose > 0) {
        comments.push('Right approach, slightly off due to rounding — keep exact fractions or 4 significant digits until the final step.');
      } else if (methodPts >= 2) {
        comments.push('Solid calculus setup, but check your algebra or sign in the final evaluation. Compare with the Model Solution.');
      } else {
        comments.push('Check which Calculus I theorem or differentiation rule governs this problem — open the Hint or Model Solution to compare.');
      }

      return {
        score,
        methodPts: Math.round(methodPts * 10) / 10,
        stepPts: Math.round(stepPts * 10) / 10,
        resultPts: Math.round(resultPts * 10) / 10,
        status,
        engine: 'Smart Calculus Rubric',
        comments,
        partResults
      };
    }

    async function evaluateWithGeminiLive(q, essayText, finalMap) {
      const apiKey = state.geminiApiKey.trim();
      if (!apiKey) return evaluateWithSmartRubric(q, essayText, finalMap);

      const finalSummary = q.expected.map((e, i) => `${e.label}: ${(finalMap && finalMap[i]) || '(in essay)'}`).join('; ');
      const prompt = `You are a university Calculus I (MATH 101) professor grading an essay problem.
Problem: ${q.question}
Expected Answer(s): ${q.expected.map(e => `${e.label} = ${e.value}`).join(', ')}
Model Solution: ${q.solution}

Student Essay:
${essayText || '(empty)'}
Student Quick Answers: ${finalSummary}

Grade fairly out of 10 (methodPts/3, stepPts/3, resultPts/4). Accept exact fractions or equivalent decimals within 2%. Diagnose exact algebra/calculus mistakes.
Return ONLY valid JSON: {"score": number, "methodPts": number, "stepPts": number, "resultPts": number, "comments": [string], "partResults": [{"label": string, "ok": true|false|"partial", "note": string}]}.`;

      try {
        const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=${encodeURIComponent(apiKey)}`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            contents: [{ parts: [{ text: prompt }] }],
            generationConfig: { responseMimeType: 'application/json', temperature: 0.1 }
          })
        });
        if (!res.ok) throw new Error('API ' + res.status);
        const data = await res.json();
        const parsed = JSON.parse(data?.candidates?.[0]?.content?.parts?.[0]?.text || '{}');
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
      } catch (e) {
        const fb = evaluateWithSmartRubric(q, essayText, finalMap);
        fb.comments.unshift('Live Gemini API unreachable — graded with Smart Calculus Rubric.');
        return fb;
      }
    }

    // ==================== FILTERING & STATS ====================
    function isQuestionDone(q) {
      if (q.type === 'mcq') return state.mcqAnswers[q.id] !== undefined;
      return state.grades[q.id] !== undefined || (state.essays[q.id] || '').trim().length > 0 || Object.values(state.finalVals[q.id] || {}).some(Boolean);
    }

    function isQuestionMastered(q) {
      if (q.type === 'mcq') return state.mcqAnswers[q.id] === q.correctIndex;
      return state.grades[q.id] && state.grades[q.id].score >= 8;
    }

    function isQuestionReview(q) {
      if (q.type === 'mcq') return state.mcqAnswers[q.id] !== undefined && state.mcqAnswers[q.id] !== q.correctIndex;
      return state.grades[q.id] && state.grades[q.id].score < 8;
    }

    function getFilteredQuestions() {
      const s = state.filters.search.trim().toLowerCase();
      return QUESTIONS.filter(q => {
        if (state.filters.unit !== 'all' && String(q.unit) !== state.filters.unit) return false;
        if (state.filters.format !== 'all' && q.type !== state.filters.format) return false;
        if (state.filters.diff !== 'all' && q.difficulty !== state.filters.diff) return false;
        if (state.filters.status === 'unanswered' && isQuestionDone(q)) return false;
        if (state.filters.status === 'wrong' && !isQuestionReview(q)) return false;
        if (state.filters.status === 'flagged' && !state.flagged.has(q.id)) return false;
        if (s) {
          const hay = `${q.id} ${q.type} ${q.topic} ${q.unitName} ${q.question}`.toLowerCase();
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
      for (const q of QUESTIONS) {
        if (q.type === 'essay') {
          state.grades[q.id] = evaluateWithSmartRubric(q, state.essays[q.id] || '', state.finalVals[q.id] || {});
        }
      }
      saveState();
      showToast('Exam submitted & all 130 questions graded!');
      renderAll();
      openAnalytics();
    }

    function updateStats() {
      const reveal = state.mode === 'practice' || state.examSubmitted;
      let done = 0, mastered = 0, review = 0;
      for (const q of QUESTIONS) {
        if (isQuestionDone(q)) done++;
        if (isQuestionMastered(q)) mastered++;
        else if (isQuestionReview(q)) review++;
      }
      document.getElementById('statCount').textContent = `${done} / ${TOTAL_Q}`;
      document.getElementById('statBar').style.width = `${(done / TOTAL_Q) * 100}%`;
      document.getElementById('statCorrect').textContent = reveal ? mastered : '—';
      document.getElementById('statWrong').textContent = reveal ? review : '—';
      document.getElementById('statFlagged').textContent = state.flagged.size;
      document.getElementById('examProgressLabel').textContent = `${done} / ${TOTAL_Q} Completed`;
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
        btn.title = `Q${q.id} (${q.type.toUpperCase()} — ${q.topic})`;
        btn.textContent = q.id;
        const isCurrent = idx === state.currentIndexInFiltered;

        let cls = 'h-8 rounded-lg text-xs font-bold border transition relative ';
        if (q.type === 'mcq') {
          const ans = state.mcqAnswers[q.id];
          if (ans === undefined) cls += 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100';
          else if (!reveal) cls += 'bg-indigo-600 text-white border-indigo-600';
          else if (ans === q.correctIndex) cls += 'bg-emerald-500 text-white border-emerald-600';
          else cls += 'bg-rose-500 text-white border-rose-600';
        } else {
          const g = state.grades[q.id];
          const hasDraft = isQuestionDone(q);
          if (reveal && g) {
            if (g.score >= 8) cls += 'bg-emerald-500 text-white border-emerald-600';
            else if (g.score >= 4) cls += 'bg-amber-500 text-white border-amber-600';
            else cls += 'bg-rose-500 text-white border-rose-600';
          } else if (hasDraft) cls += 'bg-indigo-600 text-white border-indigo-600';
          else cls += 'bg-violet-50/70 text-violet-800 border-violet-200 hover:bg-violet-100';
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

    function renderEssayFeedback(q) {
      const box = document.getElementById('feedbackBox');
      const reveal = state.mode === 'practice' || state.examSubmitted;
      const g = state.grades[q.id];
      if (q.type !== 'essay' || !reveal || !g) {
        box.classList.add('hidden');
        return;
      }
      box.classList.remove('hidden');

      const theme = g.score >= 8
        ? { box: 'bg-emerald-50/80 border-emerald-200', badge: 'bg-emerald-600 text-white', title: 'Mastered — Strong Calculus Derivation' }
        : g.score >= 4
        ? { box: 'bg-amber-50/80 border-amber-200', badge: 'bg-amber-500 text-white', title: 'Partial Credit — Review Feedback' }
        : { box: 'bg-rose-50/80 border-rose-200', badge: 'bg-rose-600 text-white', title: 'Needs Review — Check Theorem/Algebra' };

      box.className = `mb-5 rounded-2xl border p-4 sm:p-5 space-y-3 ${theme.box}`;
      const badge = document.getElementById('fbScoreBadge');
      badge.className = `px-3 py-1 rounded-full text-xs font-extrabold ${theme.badge}`;
      badge.textContent = `${g.score} / 10 pts`;
      document.getElementById('fbTitle').textContent = theme.title;
      document.getElementById('fbEngineTag').textContent = g.engine || 'Smart Calculus Rubric';

      document.getElementById('fbRubricRow').innerHTML = `
        <div class="bg-white/90 rounded-xl px-3 py-2 border border-slate-200/80 flex justify-between"><span class="text-slate-600 font-medium">Theorem &amp; Setup</span><strong class="text-slate-900">${g.methodPts} / 3</strong></div>
        <div class="bg-white/90 rounded-xl px-3 py-2 border border-slate-200/80 flex justify-between"><span class="text-slate-600 font-medium">Steps &amp; Algebra</span><strong class="text-slate-900">${g.stepPts} / 3</strong></div>
        <div class="bg-white/90 rounded-xl px-3 py-2 border border-slate-200/80 flex justify-between"><span class="text-slate-600 font-medium">Final Result</span><strong class="text-slate-900">${g.resultPts} / 4</strong></div>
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
      const fmtBadge = document.getElementById('qFormatBadge');
      if (q.type === 'mcq') {
        fmtBadge.textContent = 'MCQ';
        fmtBadge.className = 'px-2.5 py-1 rounded-full text-xs font-bold bg-indigo-100 text-indigo-800';
      } else {
        fmtBadge.textContent = 'Essay • AI-Corrected';
        fmtBadge.className = 'px-2.5 py-1 rounded-full text-xs font-bold bg-violet-100 text-violet-800';
      }
      document.getElementById('qUnitBadge').textContent = q.unitName;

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

      const optsEl = document.getElementById('optionsList');
      const essayElWrap = document.getElementById('essayWorkspace');

      if (q.type === 'mcq') {
        optsEl.classList.remove('hidden');
        essayElWrap.classList.add('hidden');
        document.getElementById('feedbackBox').classList.add('hidden');
        optsEl.innerHTML = '';
        const ans = state.mcqAnswers[q.id];
        q.options.forEach((opt, i) => {
          const btn = document.createElement('button');
          btn.type = 'button';
          let cls = 'opt-btn text-left p-4 rounded-xl border-2 flex items-start gap-3 text-sm sm:text-base font-medium ';
          if (ans === undefined) cls += 'border-slate-200 bg-white hover:border-indigo-400 hover:bg-indigo-50/40 text-slate-800';
          else if (!reveal) cls += (ans === i) ? 'border-indigo-600 bg-indigo-50 text-indigo-950' : 'border-slate-200 bg-white text-slate-700';
          else if (i === q.correctIndex) cls += 'border-emerald-500 bg-emerald-50 text-emerald-950';
          else if (ans === i) cls += 'border-rose-500 bg-rose-50 text-rose-950';
          else cls += 'border-slate-200 bg-slate-50/60 text-slate-500';
          btn.className = cls;
          btn.innerHTML = `<span class="w-7 h-7 rounded-lg shrink-0 flex items-center justify-center text-xs font-bold ${ans === i ? 'bg-indigo-600 text-white' : 'bg-slate-100 text-slate-700'}">${LETTERS[i]}</span><span class="opt-label pt-0.5"></span>`;
          btn.querySelector('.opt-label').textContent = opt;
          btn.addEventListener('click', () => {
            state.mcqAnswers[q.id] = i;
            saveState();
            if (state.mode === 'practice') state.showSolution = true;
            renderAll();
          });
          optsEl.appendChild(btn);
        });
      } else {
        optsEl.classList.add('hidden');
        essayElWrap.classList.remove('hidden');
        document.getElementById('essayInput').value = state.essays[q.id] || '';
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
          inp.placeholder = 'e.g. exact fraction or decimal';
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
        document.getElementById('btnGradeEssay').classList.toggle('hidden', state.mode === 'exam' && !state.examSubmitted);
        renderEssayFeedback(q);
      }

      document.getElementById('btnHint').classList.toggle('hidden', !reveal);
      document.getElementById('btnSolution').classList.toggle('hidden', !reveal);

      const hintBox = document.getElementById('hintBox');
      const solBox = document.getElementById('solutionBox');
      if (reveal && state.showHint) {
        hintBox.classList.remove('hidden');
        document.getElementById('hintText').textContent = q.hint;
      } else hintBox.classList.add('hidden');

      if (reveal && state.showSolution) {
        solBox.classList.remove('hidden');
        document.getElementById('correctAnsBadge').textContent = q.type === 'mcq'
          ? `Correct: ${LETTERS[q.correctIndex]}`
          : q.expected.map(e => `${e.label}: ${e.value}`).join(' | ');
        document.getElementById('solutionText').textContent = q.solution;
      } else solBox.classList.add('hidden');

      document.getElementById('btnPrev').disabled = state.currentIndexInFiltered === 0;
      document.getElementById('btnNext').disabled = state.currentIndexInFiltered === filtered.length - 1;

      renderMath(document.getElementById('activeQuestionWrap'));
    }

    function openAnalytics() {
      const body = document.getElementById('analyticsBody');
      const mcqs = QUESTIONS.filter(q => q.type === 'mcq');
      const essays = QUESTIONS.filter(q => q.type === 'essay');
      const mcqAtt = mcqs.filter(q => state.mcqAnswers[q.id] !== undefined).length;
      const mcqCor = mcqs.filter(q => state.mcqAnswers[q.id] === q.correctIndex).length;
      const essayGraded = essays.filter(q => state.grades[q.id]).length;
      const essayPts = essays.reduce((s, q) => s + (state.grades[q.id] ? state.grades[q.id].score : 0), 0);

      const unitNames = {
        1: 'Unit 1: Functions, Sets & Inequalities',
        2: 'Unit 2: Limits & Asymptotes',
        3: 'Unit 3: Continuity & Differentiability',
        4: 'Unit 4: Differentiation & Inverses',
        5: 'Unit 5: Applications & Series'
      };

      let html = `
        <div class="grid grid-cols-3 gap-3 text-center">
          <div class="p-3 rounded-xl bg-indigo-50">
            <div class="text-xl font-extrabold text-indigo-700">${mcqCor}/${mcqs.length}</div>
            <div class="text-xs text-indigo-600 font-medium">MCQ Correct (${mcqAtt} tried)</div>
          </div>
          <div class="p-3 rounded-xl bg-violet-50">
            <div class="text-xl font-extrabold text-violet-700">${essayPts}/${essays.length * 10}</div>
            <div class="text-xs text-violet-600 font-medium">Essay Score (${essayGraded} graded)</div>
          </div>
          <div class="p-3 rounded-xl bg-emerald-50">
            <div class="text-xl font-extrabold text-emerald-700">${QUESTIONS.filter(isQuestionMastered).length}/${TOTAL_Q}</div>
            <div class="text-xs text-emerald-600 font-medium">Total Mastered</div>
          </div>
        </div>
        <div class="space-y-2.5">
          <div class="text-xs font-bold uppercase tracking-wider text-slate-500">Mastery by Unit</div>`;

      for (let u = 1; u <= 5; u++) {
        const qs = QUESTIONS.filter(q => q.unit === u);
        const mast = qs.filter(isQuestionMastered).length;
        const pct = qs.length ? Math.round((mast / qs.length) * 100) : 0;
        html += `
          <div>
            <div class="flex justify-between text-xs font-medium mb-1">
              <span>${unitNames[u]}</span>
              <span>${mast} / ${qs.length} mastered (${pct}%)</span>
            </div>
            <div class="w-full h-2 bg-slate-100 rounded-full overflow-hidden">
              <div class="h-full bg-indigo-600" style="width:${pct}%"></div>
            </div>
          </div>`;
      }

      html += `</div><div class="space-y-2"><div class="text-xs font-bold uppercase tracking-wider text-slate-500">By Difficulty</div><div class="grid grid-cols-3 gap-2 text-center">`;
      for (const d of ['Direct', 'Medium', 'Hard']) {
        const qs = QUESTIONS.filter(q => q.difficulty === d);
        const mast = qs.filter(isQuestionMastered).length;
        html += `<div class="p-2.5 rounded-xl border border-slate-200"><div class="text-sm font-bold">${mast}/${qs.length}</div><div class="text-[11px] text-slate-500">${d}</div></div>`;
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

    // ==================== EVENT LISTENERS ====================
    document.getElementById('essayInput').addEventListener('input', (e) => {
      const filtered = getFilteredQuestions();
      if (!filtered.length) return;
      const q = filtered[state.currentIndexInFiltered];
      if (q.type !== 'essay') return;
      state.essays[q.id] = e.target.value;
      saveState();
      updateStats();
    });

    document.getElementById('symbolBar').addEventListener('click', (e) => {
      const btn = e.target.closest('button[data-sym]');
      if (!btn) return;
      const sym = btn.getAttribute('data-sym');
      const ta = document.getElementById('essayInput');
      const start = ta.selectionStart || 0, end = ta.selectionEnd || 0;
      ta.value = ta.value.slice(0, start) + sym + ta.value.slice(end);
      ta.focus();
      ta.selectionStart = ta.selectionEnd = start + sym.length;
      ta.dispatchEvent(new Event('input'));
    });

    document.getElementById('btnGradeEssay').addEventListener('click', async () => {
      const filtered = getFilteredQuestions();
      if (!filtered.length) return;
      const q = filtered[state.currentIndexInFiltered];
      if (q.type !== 'essay') return;
      const btnText = document.getElementById('gradeBtnText');
      btnText.textContent = state.geminiApiKey ? 'Grading with Gemini...' : 'Evaluating...';
      const result = state.geminiApiKey
        ? await evaluateWithGeminiLive(q, state.essays[q.id] || '', state.finalVals[q.id] || {})
        : evaluateWithSmartRubric(q, state.essays[q.id] || '', state.finalVals[q.id] || {});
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
      const fStr = (q.expected || []).map((e, i) => `${e.label}: ${finals[i] || '(see essay)'}`).join(', ');
      const payload = `Please AI-correct my Calculus I (MATH 101) essay solution (Problem #${q.id} — ${q.topic}, ${q.difficulty}):\n\nProblem:\n${q.question}\n\nMy Derivation:\n${essay}\n\nMy Final Answers: ${fStr}`;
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

    document.getElementById('btnToggleTimer').addEventListener('click', () => { if (state.timerRunning) stopTimer(); else startTimer(); });
    document.getElementById('btnSubmitExam').addEventListener('click', submitExam);

    ['unitFilter', 'formatFilter', 'diffFilter', 'statusFilter'].forEach(id => {
      document.getElementById(id).addEventListener('change', (e) => {
        const key = id.replace('Filter', '');
        state.filters[key] = e.target.value;
        state.currentIndexInFiltered = 0;
        state.showHint = false; state.showSolution = false;
        renderAll();
      });
    });

    document.getElementById('searchInput').addEventListener('input', (e) => {
      state.filters.search = e.target.value;
      state.currentIndexInFiltered = 0;
      renderAll();
    });

    function resetFilters() {
      state.filters = { unit: 'all', format: 'all', diff: 'all', status: 'all', search: '' };
      document.getElementById('unitFilter').value = 'all';
      document.getElementById('formatFilter').value = 'all';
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
      if (state.currentIndexInFiltered > 0) { state.currentIndexInFiltered--; state.showHint = false; state.showSolution = false; renderAll(); }
    });
    document.getElementById('btnNext').addEventListener('click', () => {
      const filtered = getFilteredQuestions();
      if (state.currentIndexInFiltered < filtered.length - 1) { state.currentIndexInFiltered++; state.showHint = false; state.showSolution = false; renderAll(); }
    });

    document.getElementById('btnResetProgress').addEventListener('click', () => {
      state.mcqAnswers = {}; state.essays = {}; state.finalVals = {}; state.grades = {};
      state.flagged = new Set(); state.examSubmitted = false; state.timerSeconds = 180 * 60;
      document.getElementById('timerDisplay').textContent = formatTime(state.timerSeconds);
      saveState(); showToast('All progress cleared.'); renderAll();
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
      state.geminiApiKey = document.getElementById('geminiKeyInput').value.trim();
      document.getElementById('modalAI').classList.add('hidden');
      updateStats();
      showToast(state.geminiApiKey ? 'Live Gemini 2.5 Flash grader enabled.' : 'Using Smart Calculus Rubric.');
    });
    document.getElementById('btnClearAIKey').addEventListener('click', () => {
      state.geminiApiKey = '';
      document.getElementById('geminiKeyInput').value = '';
      document.getElementById('modalAI').classList.add('hidden');
      updateStats();
      showToast('Switched to Smart Calculus Rubric.');
    });

    document.getElementById('btnAnalytics').addEventListener('click', openAnalytics);
    document.getElementById('closeAnalytics').addEventListener('click', () => document.getElementById('modalAnalytics').classList.add('hidden'));

    document.getElementById('btnShare').addEventListener('click', () => document.getElementById('modalShare').classList.remove('hidden'));
    document.getElementById('closeShare').addEventListener('click', () => document.getElementById('modalShare').classList.add('hidden'));

    document.getElementById('btnCopyProgress').addEventListener('click', () => {
      const snap = JSON.stringify({ mcqAnswers: state.mcqAnswers, essays: state.essays, finalVals: state.finalVals, grades: state.grades, flagged: Array.from(state.flagged) });
      copyTextSafe(snap, 'Progress JSON copied to clipboard!');
    });

    document.getElementById('btnDownloadJSON').addEventListener('click', () => {
      const blob = new Blob([JSON.stringify(QUESTIONS, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url; a.download = 'Calculus_I_Final_130_QB.json';
      document.body.appendChild(a); a.click(); document.body.removeChild(a);
      URL.revokeObjectURL(url);
      showToast('Downloaded 130-question Calculus I JSON.');
    });

    document.getElementById('btnImportProgress').addEventListener('click', () => {
      try {
        const p = JSON.parse(document.getElementById('importBox').value.trim());
        if (p.mcqAnswers) state.mcqAnswers = p.mcqAnswers;
        if (p.essays) state.essays = p.essays;
        if (p.finalVals) state.finalVals = p.finalVals;
        if (p.grades) state.grades = p.grades;
        if (Array.isArray(p.flagged)) state.flagged = new Set(p.flagged);
        saveState();
        document.getElementById('modalShare').classList.add('hidden');
        showToast('Progress loaded!');
        renderAll();
      } catch (e) { showToast('Invalid JSON format.'); }
    });

    ['modalFormulas', 'modalAI', 'modalAnalytics', 'modalShare'].forEach(id => {
      document.getElementById(id).addEventListener('click', (e) => {
        if (e.target.id === id) e.target.classList.add('hidden');
      });
    });

    window.addEventListener('DOMContentLoaded', () => { loadState(); renderAll(); });
  </script>
</body>
</html>
'''

out_html = html_template.replace("__QUESTIONS_JSON__", json_payload)
out_path = "artifacts/file_generation/ttl=63d/output/Calculus_I_Final_130_QB.html"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(out_html)
print(f"Built {out_path} ({len(out_html):,} bytes)")
