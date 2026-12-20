import json, random
from collections import Counter

def mcq(unit, unit_name, topic, diff, q, opts, ans_idx, hint, sol):
    return {
        "type": "mcq",
        "unit": unit,
        "unitName": unit_name,
        "topic": topic,
        "difficulty": diff,
        "question": q,
        "options": opts,
        "correctIndex": ans_idx,
        "hint": hint,
        "solution": sol
    }

def essay(unit, unit_name, topic, diff, q, expected, traps, formula_hints, hint, sol):
    return {
        "type": "essay",
        "unit": unit,
        "unitName": unit_name,
        "topic": topic,
        "difficulty": diff,
        "question": q,
        "expected": expected,
        "traps": traps,
        "formulaHints": formula_hints,
        "hint": hint,
        "solution": sol
    }

U5 = "Unit 5: Applications of Derivatives & Series"

u5_questions = [
    # --- UNIT 5 MCQs (17: 5 Direct, 9 Medium, 3 Hard) ---
    mcq(5, U5, "L'Hôpital's Rule", "Direct",
        r"Use L'Hôpital's Rule to evaluate $\lim_{x \to 0} \frac{e^{3x} - 1}{x}$.",
        [r"$3$", r"$1$", r"$0$", r"$e^3$"], 0,
        r"This is a $\frac{0}{0}$ form; differentiate numerator and denominator separately.",
        r"$\lim_{x\to 0}\frac{3e^{3x}}{1} = 3$."),

    mcq(5, U5, "Maclaurin Series", "Direct",
        r"What is the coefficient of $x^3$ in the Maclaurin series of $f(x) = e^{2x}$?",
        [r"$\frac{4}{3}$", r"$\frac{8}{3}$", r"$\frac{2}{3}$", r"$8$"], 0,
        r"Recall $e^u = \sum_{n=0}^{\infty}\frac{u^n}{n!}$ and substitute $u = 2x$.",
        r"The $n=3$ term is $\frac{(2x)^3}{3!} = \frac{8}{6}x^3 = \frac{4}{3}x^3$."),

    mcq(5, U5, "Monotony (Increasing/Decreasing)", "Direct",
        r"On which interval is $f(x) = x^2 - 6x + 5$ strictly decreasing?",
        [r"$(-\infty, 3)$", r"$(3, \infty)$", r"$(-\infty, 6)$", r"$(1, 5)$"], 0,
        r"Solve $f'(x) < 0$.",
        r"$f'(x) = 2x - 6 < 0 \implies x < 3$, i.e., $(-\infty, 3)$."),

    mcq(5, U5, "Critical Points", "Direct",
        r"Find all critical numbers of $f(x) = x^3 - 3x^2 - 9x + 4$.",
        [r"$x = -1$ and $x = 3$", r"$x = 1$ and $x = -3$", r"$x = 0$ and $x = 3$", r"$x = -1$ only"], 0,
        r"Solve $f'(x) = 3x^2 - 6x - 9 = 0$.",
        r"$3(x-3)(x+1) = 0 \implies x = -1$ and $x = 3$."),

    mcq(5, U5, "Concavity & Inflection Points", "Direct",
        r"Find the $x$-coordinate of the inflection point of $f(x) = x^3 - 6x^2 + 9x + 2$.",
        [r"$x = 2$", r"$x = 1$", r"$x = 3$", r"$x = 0$"], 0,
        r"Solve $f''(x) = 0$ and verify that $f''(x)$ changes sign.",
        r"$f'(x) = 3x^2 - 12x + 9$, $f''(x) = 6x - 12 = 0 \implies x = 2$, where $f''$ changes from $-$ to $+$."),

    mcq(5, U5, "L'Hôpital's Rule", "Medium",
        r"Evaluate $\lim_{x \to 0} \frac{x - \sin x}{x^3}$.",
        [r"$\frac{1}{6}$", r"$\frac{1}{3}$", r"$0$", r"$1$"], 0,
        r"Apply L'Hôpital's Rule three times (or use $\sin x = x - \frac{x^3}{6} + \dots$).",
        r"$\lim_{x\to 0}\frac{1-\cos x}{3x^2} = \lim_{x\to 0}\frac{\sin x}{6x} = \frac{1}{6}$."),

    mcq(5, U5, "L'Hôpital's Rule", "Medium",
        r"Evaluate $\lim_{x \to 0^+} x \ln(x)$.",
        [r"$0$", r"$-\infty$", r"$-1$", r"$1$"], 0,
        r"Rewrite the $0\cdot(-\infty)$ form as $\frac{\ln x}{1/x}$ ($\frac{-\infty}{\infty}$) and apply L'Hôpital's Rule.",
        r"$\lim_{x\to 0^+}\frac{\ln x}{x^{-1}} = \lim_{x\to 0^+}\frac{1/x}{-x^{-2}} = \lim_{x\to 0^+}(-x) = 0$."),

    mcq(5, U5, "Maclaurin Series", "Medium",
        r"Find the Maclaurin polynomial $P_4(x)$ of degree $4$ for $f(x) = \cos(2x)$.",
        [r"$1 - 2x^2 + \frac{2}{3}x^4$", r"$1 - 2x^2 + \frac{4}{3}x^4$", r"$1 - 4x^2 + \frac{8}{3}x^4$", r"$2x - \frac{4}{3}x^3$"], 0,
        r"Substitute $u = 2x$ into $\cos u = 1 - \frac{u^2}{2!} + \frac{u^4}{4!} - \dots$.",
        r"$1 - \frac{4x^2}{2} + \frac{16x^4}{24} = 1 - 2x^2 + \frac{2}{3}x^4$."),

    mcq(5, U5, "Mean Value Theorem", "Medium",
        r"Find the value $c \in (1, 4)$ guaranteed by the Mean Value Theorem for $f(x) = \sqrt{x}$ on $[1, 4]$.",
        [r"$c = \frac{9}{4}$", r"$c = \frac{5}{2}$", r"$c = 2$", r"$c = 3$"], 0,
        r"Solve $f'(c) = \frac{f(4) - f(1)}{4 - 1}$.",
        r"$\frac{1}{2\sqrt{c}} = \frac{2 - 1}{3} = \frac{1}{3} \implies \sqrt{c} = \frac{3}{2} \implies c = \frac{9}{4}$."),

    mcq(5, U5, "Rolle's Theorem", "Medium",
        r"For $f(x) = x^2 - 4x + 3$ on $[1, 3]$, what value of $c \in (1, 3)$ satisfies Rolle's Theorem?",
        [r"$c = 2$", r"$c = 1.5$", r"$c = 2.5$", r"Rolle's Theorem does not apply"], 0,
        r"Verify $f(1) = f(3) = 0$ and solve $f'(c) = 0$.",
        r"$f(1) = 0 = f(3)$. $f'(c) = 2c - 4 = 0 \implies c = 2 \in (1, 3)$."),

    mcq(5, U5, "Local Extrema (2nd Deriv Test)", "Medium",
        r"For $f(x) = x^3 - 12x + 1$, classify the critical point $x = 2$.",
        [r"Local minimum ($f(2) = -15$)", r"Local maximum ($f(2) = -15$)", r"Inflection point", r"Neither max nor min"], 0,
        r"Check the sign of $f''(2)$.",
        r"$f'(x) = 3x^2 - 12 = 0 \implies x = \pm 2$. $f''(x) = 6x \implies f''(2) = 12 > 0$, so $x=2$ is a local minimum with $f(2) = -15$."),

    mcq(5, U5, "Absolute Extrema", "Medium",
        r"Find the absolute maximum value of $f(x) = x^3 - 3x^2 + 1$ on $[-1, 4]$.",
        [r"$17$", r"$1$", r"$-3$", r"$15$"], 0,
        r"Evaluate $f$ at critical points in $(-1, 4)$ ($x = 0, 2$) AND endpoints ($x = -1, 4$).",
        r"$f(-1) = -3$, $f(0) = 1$, $f(2) = -3$, $f(4) = 64 - 48 + 1 = 17$. Absolute max is $17$."),

    mcq(5, U5, "Critical Points (Singular)", "Medium",
        r"Find all critical numbers of $f(x) = x^{2/3}(x - 5)$.",
        [r"$x = 0$ and $x = 2$", r"$x = 2$ only", r"$x = 0$ and $x = 5$", r"$x = 0$ and $x = 3$"], 0,
        r"Critical points occur where $f'(x) = 0$ OR where $f'(x)$ does not exist (within $D(f)$).",
        r"$f(x) = x^{5/3} - 5x^{2/3} \implies f'(x) = \frac{5}{3}x^{2/3} - \frac{10}{3}x^{-1/3} = \frac{5(x - 2)}{3x^{1/3}}$. Zero at $x=2$, undefined at $x=0$."),

    mcq(5, U5, "Concavity & Inflection Points", "Medium",
        r"On which interval is $f(x) = x^4 - 6x^2 + 5$ concave downward?",
        [r"$(-1, 1)$", r"$(-\infty, -1) \cup (1, \infty)$", r"$(0, 1)$", r"Nowhere"], 0,
        r"Solve $f''(x) < 0$.",
        r"$f'(x) = 4x^3 - 12x$, $f''(x) = 12x^2 - 12 = 12(x^2 - 1) < 0 \implies x \in (-1, 1)$."),

    mcq(5, U5, "L'Hôpital's Rule (Indeterminate Powers)", "Hard",
        r"Evaluate $\lim_{x \to \infty} \left(1 + \frac{3}{x}\right)^{2x}$.",
        [r"$e^6$", r"$e^3$", r"$e^2$", r"$1$"], 0,
        r"Let $L = \lim y$, take $\ln L = \lim 2x\ln(1 + 3/x)$, and apply L'Hôpital's Rule.",
        r"$\ln L = \lim_{t\to 0^+}\frac{2\ln(1+3t)}{t} = \lim_{t\to 0^+}\frac{6}{1+3t} = 6 \implies L = e^6$."),

    mcq(5, U5, "Taylor Series", "Hard",
        r"Find the coefficient of $(x - 1)^3$ in the Taylor series of $f(x) = \ln(x)$ centered at $a = 1$.",
        [r"$\frac{1}{3}$", r"$-\frac{1}{3}$", r"$\frac{2}{3}$", r"$-\frac{1}{6}$"], 0,
        r"Compute $c_3 = \frac{f'''(1)}{3!}$.",
        r"$f'(x)=x^{-1}, f''(x)=-x^{-2}, f'''(x)=2x^{-3} \implies f'''(1)=2$. Thus $c_3 = \frac{2}{3!} = \frac{2}{6} = \frac{1}{3}$."),

    mcq(5, U5, "Local Extrema (1st vs 2nd Test)", "Hard",
        r"Consider $f(x) = x^4 - 4x^3$. Which statement accurately describes $x = 0$ and $x = 3$?",
        [r"$x = 0$ is an inflection point (no extremum); $x = 3$ is a local minimum", r"$x = 0$ is a local max; $x = 3$ is a local min", r"Both $x = 0$ and $x = 3$ are local minima", r"$x = 0$ is a local min; $x = 3$ is an inflection point"], 0,
        r"Factor $f'(x) = 4x^2(x - 3)$ and check whether $f'(x)$ changes sign at $x = 0$ vs. $x = 3$.",
        r"$f'(x) = 4x^2(x-3) \le 0$ for all $x < 3$ (no sign change at $x=0$, where $f''(0)=0$ and changes sign: inflection point), and changes from $-$ to $+$ at $x=3$ (local min)."),

    # --- UNIT 5 ESSAYS (13: 4 Direct, 7 Medium, 2 Hard) ---
    essay(5, U5, "L'Hôpital's Rule", "Direct",
        r"Evaluate $\lim_{x \to 0} \frac{e^{2x} - 1 - 2x}{x^2}$ using L'Hôpital's Rule.",
        [{"label": "Limit value", "value": 2, "unit": "", "tolPct": 1.0}],
        [{"value": 1, "msg": "Apply L'Hôpital's Rule TWICE: (2e^{2x}-2)/(2x) -> 4e^{2x}/2 = 2."}],
        [r"2e\^\{?2x\}?", r"4e\^\{?2x\}?", r"2"],
        r"Verify the $\frac{0}{0}$ form twice and differentiate numerator and denominator each time.",
        r"First L'Hôpital: $\lim_{x\to 0}\frac{2e^{2x}-2}{2x}$ ($\frac{0}{0}$). Second L'Hôpital: $\lim_{x\to 0}\frac{4e^{2x}}{2} = 2$."),

    essay(5, U5, "Maclaurin Series", "Direct",
        r"Derive the Maclaurin polynomial $P_3(x)$ of degree $3$ for $f(x) = \ln(1 + x)$ and use it to approximate $\ln(1.2)$ (to 4 decimal places).",
        [{"label": "Approximation P_3(0.2)", "value": 0.1827, "unit": "", "tolPct": 1.5}],
        [{"value": 0.2227, "msg": "Check the alternating signs! ln(1+x) ≈ x - x^2/2 + x^3/3, so at x=0.2: 0.2 - 0.02 + 0.00267 = 0.1827."}],
        [r"x\s*-\s*x\^2/2|0\.182|0\.183"],
        r"Use $f(0)=0, f'(0)=1, f''(0)=-1, f'''(0)=2$ to get $P_3(x) = x - \frac{x^2}{2} + \frac{x^3}{3}$.",
        r"$P_3(x) = x - \frac{x^2}{2} + \frac{x^3}{3}$. At $x = 0.2$: $0.2 - \frac{0.04}{2} + \frac{0.008}{3} = 0.2 - 0.02 + 0.00267 = 0.1827$."),

    essay(5, U5, "Mean Value Theorem", "Direct",
        r"Verify that $f(x) = x^3 - 3x^2 + 3x + 4$ satisfies the hypotheses of the Mean Value Theorem on $[0, 2]$, and find the exact value(s) of $c \in (0, 2)$ where $f'(c) = \frac{f(2)-f(0)}{2-0}$.",
        [{"label": "Smaller c_1", "value": 0.423, "unit": "", "tolPct": 2.0}, {"label": "Larger c_2", "value": 1.577, "unit": "", "tolPct": 2.0}],
        [{"value": 1, "msg": "Solve 3c^2 - 6c + 3 = 1 => 3(c-1)^2 = 1 => c = 1 ± 1/√3 ≈ 0.423 and 1.577."}],
        [r"3c\^2\s*-\s*6c\s*\+\s*3|c\s*-\s*1", r"0\.42|1\.58"],
        r"Compute $\frac{f(2)-f(0)}{2-0} = \frac{6 - 4}{2} = 1$ and solve $3c^2 - 6c + 3 = 1$.",
        r"$f$ is a polynomial (continuous on $[0,2]$, differentiable on $(0,2)$). $f(0)=4, f(2)=6$, so average slope $= 1$. $f'(c) = 3(c-1)^2 = 1 \implies c = 1 \pm \frac{1}{\sqrt{3}} \approx 0.423$ and $1.577$ (both in $(0,2)$)."),

    essay(5, U5, "Absolute Extrema", "Direct",
        r"Find the absolute maximum and absolute minimum values of $f(x) = 2x^3 - 3x^2 - 12x + 5$ on the closed interval $[-2, 3]$.",
        [{"label": "Absolute Maximum", "value": 12, "unit": "", "tolPct": 1.0}, {"label": "Absolute Minimum", "value": -15, "unit": "", "tolPct": 1.0}],
        [{"value": -4, "msg": "Don't forget to evaluate at the critical point x = 2: f(2) = 16 - 12 - 24 + 5 = -15, and at x = -1: f(-1) = -2 - 3 + 12 + 5 = 12."}],
        [r"6x\^2\s*-\s*6x\s*-\s*12", r"12", r"-15"],
        r"Find critical points from $f'(x) = 6(x-2)(x+1) = 0$, then compare $f(-2), f(-1), f(2), f(3)$.",
        r"$f'(x) = 6(x-2)(x+1) = 0 \implies x = -1, 2$. Values: $f(-2) = 1$, $f(-1) = 12$, $f(2) = -15$, $f(3) = -4$. Absolute max $= 12$, absolute min $= -15$."),

    essay(5, U5, "L'Hôpital's Rule (∞ - ∞)", "Medium",
        r"Evaluate $\lim_{x \to 0^+} \left(\frac{1}{x} - \frac{1}{\sin x}\right)$ using L'Hôpital's Rule.",
        [{"label": "Limit value", "value": 0, "unit": "", "tolPct": 1.0}],
        [{"value": 1, "msg": "Combine into (sin x - x)/(x sin x), then apply L'Hôpital twice: (cos x - 1)/(sin x + x cos x) -> (-sin x)/(2cos x - x sin x) = 0/2 = 0."}],
        [r"sin\s*x\s*-\s*x", r"0"],
        r"Combine the two fractions into $\frac{\sin x - x}{x\sin x}$ ($\frac{0}{0}$ form), then apply L'Hôpital's Rule twice.",
        r"$\lim_{x\to 0^+}\frac{\sin x - x}{x\sin x} = \lim_{x\to 0^+}\frac{\cos x - 1}{\sin x + x\cos x} = \lim_{x\to 0^+}\frac{-\sin x}{2\cos x - x\sin x} = \frac{0}{2} = 0$."),

    essay(5, U5, "L'Hôpital's Rule (Indeterminate Power)", "Medium",
        r"Evaluate $\lim_{x \to 0^+} x^x$ using logarithms and L'Hôpital's Rule.",
        [{"label": "Limit value", "value": 1, "unit": "", "tolPct": 1.0}],
        [{"value": 0, "msg": "Careful: ln(L) = lim x ln(x) = 0, so L = e^0 = 1 (not 0!)."}],
        [r"\\ln\s*L|ln\s*y", r"e\^0|1"],
        r"Set $y = x^x$, compute $\lim_{x\to 0^+}\ln y = \lim_{x\to 0^+}\frac{\ln x}{1/x}$, and exponentiate the result.",
        r"$\ln L = \lim_{x\to 0^+}\frac{\ln x}{x^{-1}} = \lim_{x\to 0^+}\frac{1/x}{-x^{-2}} = 0 \implies L = e^0 = 1$."),

    essay(5, U5, "Taylor Series", "Medium",
        r"Find the Taylor polynomial $P_3(x)$ of $f(x) = \sqrt{x}$ centered at $a = 4$, and use it to estimate $\sqrt{4.2}$ (to 5 decimal places).",
        [{"label": "P_3(4.2)", "value": 2.04939, "unit": "", "tolPct": 0.2}],
        [{"value": 2.05, "msg": "2.05 is only the linear approximation P_1(4.2). Include the quadratic (-0.000625) and cubic (+0.0000156) terms to get 2.04939."}],
        [r"2\s*\+\s*\\?frac\{?1\}?\{?4\}?|0\.25", r"2\.049"],
        r"Compute $f(4)=2, f'(4)=\frac{1}{4}, f''(4)=-\frac{1}{32}, f'''(4)=\frac{3}{256}$, then build $P_3(x)$ in powers of $(x-4)$.",
        r"$P_3(x) = 2 + \frac{1}{4}(x-4) - \frac{1}{64}(x-4)^2 + \frac{1}{512}(x-4)^3$. At $x=4.2$ ($h=0.2$): $2 + 0.05 - \frac{0.04}{64} + \frac{0.008}{512} = 2.05 - 0.000625 + 0.0000156 = 2.04939$."),

    essay(5, U5, "Monotony & Local Extrema", "Medium",
        r"Find the critical points, intervals of increase/decrease, and local maximum and minimum values of $f(x) = x^{5/3} - 5x^{2/3}$ (Lecture 10 classic).",
        [{"label": "Local Max value (at x=0)", "value": 0, "unit": "", "tolPct": 1.0}, {"label": "Local Min value (at x=2)", "value": -4.76, "unit": "", "tolPct": 2.0}],
        [{"value": 2, "msg": "x = 2 is the location of the local minimum; its VALUE is f(2) = 2^(5/3) - 5*2^(2/3) = -3 * 2^(2/3) ≈ -4.76."}],
        [r"x\s*-\s*2", r"0", r"-4\.76"],
        r"Factor $f'(x) = \frac{5(x - 2)}{3x^{1/3}}$; critical points are $x = 0$ (undefined) and $x = 2$ (zero).",
        r"$f'(x) = \frac{5(x-2)}{3x^{1/3}}$. Signs of $f'$: $+$ on $(-\infty, 0)$, $-$ on $(0, 2)$, $+$ on $(2, \infty)$. Local max at $(0, 0)$ (value $0$); local min at $x=2$ with $f(2) = 2^{5/3} - 5(2^{2/3}) = -3(4^{1/3}) \approx -4.76$."),

    essay(5, U5, "Concavity & Inflection Points", "Medium",
        r"Find all intervals of concavity and the two inflection points $(x_1, y_1)$ and $(x_2, y_2)$ of $f(x) = x^4 - 4x^3 + 10$. State the two inflection $x$-coordinates.",
        [{"label": "Smaller inflection x_1", "value": 0, "unit": "", "tolPct": 1.0}, {"label": "Larger inflection x_2", "value": 2, "unit": "", "tolPct": 1.0}],
        [{"value": 3, "msg": "x = 3 is where f'(x) = 0 (local min), NOT where f''(x) = 0! Solve f''(x) = 12x(x-2) = 0."}],
        [r"12x\^2\s*-\s*24x|12x\(x-2\)", r"0", r"2"],
        r"Compute $f''(x) = 12x^2 - 24x = 12x(x - 2)$ and verify sign changes across both roots.",
        r"$f''(x) = 12x(x-2)$. Concave up on $(-\infty, 0) \cup (2, \infty)$, concave down on $(0, 2)$. Inflection points at $(0, 10)$ and $(2, -6)$, so $x_1 = 0, x_2 = 2$."),

    essay(5, U5, "Local Extrema (Rational/Exp)", "Medium",
        r"Find the local maximum value of $f(x) = x e^{-x/2}$ for $x \in \mathbb{R}$ (to 3 decimal places).",
        [{"label": "Local Max x", "value": 2, "unit": "", "tolPct": 1.0}, {"label": "Local Max value f(2)", "value": 0.736, "unit": "", "tolPct": 2.0}],
        [{"value": 0.368, "msg": "Critical point is x = 2 (where 1 - x/2 = 0), so f(2) = 2 e^{-1} = 2/e ≈ 0.736 (not 1/e)."}],
        [r"1\s*-\s*x/2|e\^\{?-x/2\}?", r"2/e|0\.736"],
        r"Differentiate $f'(x) = e^{-x/2}(1 - \frac{x}{2}) = 0$ and verify the sign change from $+$ to $-$.",
        r"$f'(x) = e^{-x/2}\left(1 - \frac{x}{2}\right) = 0 \implies x = 2$. Since $f' > 0$ for $x < 2$ and $f' < 0$ for $x > 2$, local max is $f(2) = \frac{2}{e} \approx 0.736$."),

    essay(5, U5, "Rolle's Theorem & Uniqueness", "Medium",
        r"Prove using IVT and Rolle's Theorem that $f(x) = x^3 + 3x - 2$ has EXACTLY one real root. Also find $f(0)$ and $f(1)$ to bracket the root.",
        [{"label": "f(0)", "value": -2, "unit": "", "tolPct": 1.0}, {"label": "f(1)", "value": 2, "unit": "", "tolPct": 1.0}],
        [{"value": 0, "msg": "Check f(0) = -2 and f(1) = 1 + 3 - 2 = 2. Since f'(x) = 3x^2 + 3 > 0, Rolle's Theorem forbids two distinct roots."}],
        [r"3x\^2\s*\+\s*3", r"rolle|ivt|intermediate", r"-2", r"2"],
        r"Show $f(0) < 0 < f(1)$ (existence by IVT), then assume two roots $a < b$ and apply Rolle's Theorem to reach a contradiction with $f'(x) = 3x^2 + 3 > 0$.",
        r"$f(0) = -2 < 0$ and $f(1) = 2 > 0$, so by IVT at least one root exists in $(0, 1)$. If two roots existed, Rolle's Theorem would require $f'(c) = 0$ for some $c$, impossible since $f'(x) = 3x^2 + 3 \ge 3 > 0$. Hence exactly one real root."),

    essay(5, U5, "L'Hôpital's Rule (Indeterminate Power)", "Hard",
        r"Evaluate $\lim_{x \to 0} (\cos x)^{3/x^2}$ using logarithms and L'Hôpital's Rule (give both the exact exponent of $e$ and decimal value to 3 decimal places).",
        [{"label": "Exponent of e", "value": -1.5, "unit": "", "tolPct": 2.0}, {"label": "Decimal limit value", "value": 0.223, "unit": "", "tolPct": 2.0}],
        [{"value": 1.5, "msg": "Watch the negative sign from (cos x)' = -sin x: ln(L) = -3/2 = -1.5, so L = e^{-1.5} ≈ 0.223."}],
        [r"\\ln\(cos|ln\(cos", r"-3/2|-1\.5", r"0\.223"],
        r"Set $\ln L = \lim_{x\to 0}\frac{3\ln(\cos x)}{x^2}$ ($\frac{0}{0}$ form) and apply L'Hôpital's Rule.",
        r"$\ln L = \lim_{x\to 0}\frac{3(-\sin x/\cos x)}{2x} = -\frac{3}{2}\lim_{x\to 0}\frac{\tan x}{x} = -\frac{3}{2} = -1.5$. Thus $L = e^{-3/2} \approx 0.223$."),

    essay(5, U5, "Maclaurin Series & Limit Evaluation", "Hard",
        r"Write the Maclaurin series of $\sin(x)$ and $e^x$ up to the $x^3$ term, and use them to evaluate $\lim_{x \to 0} \frac{e^x - 1 - \sin x - \frac{1}{2}x^2}{x^3}$.",
        [{"label": "Limit value", "value": 0.333, "unit": "", "tolPct": 2.0}],
        [{"value": 0, "msg": "Check signs of the x^3 terms: e^x has +x^3/6 and -sin(x) has -(-x^3/6) = +x^3/6, so total is 2/6 = 1/3 ≈ 0.333!"}],
        [r"x\^3/6", r"1/3|0\.33"],
        r"Substitute $e^x = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \dots$ and $\sin x = x - \frac{x^3}{6} + \dots$; notice the $1, x, x^2$ terms cancel completely!",
        r"Numerator $= \left(1 + x + \frac{x^2}{2} + \frac{x^3}{6}\right) - 1 - \left(x - \frac{x^3}{6}\right) - \frac{x^2}{2} + O(x^4) = \frac{2x^3}{6} + O(x^4) = \frac{1}{3}x^3 + O(x^4)$. Dividing by $x^3$ gives $\frac{1}{3} \approx 0.333$."),
]

# Load U1-U4
with open("artifacts/file_generation/ttl=63d/intermediate/qb/calc_u1_u2.json", "r", encoding="utf-8") as f:
    u12 = json.load(f)
with open("artifacts/file_generation/ttl=63d/intermediate/qb/calc_u3_u4.json", "r", encoding="utf-8") as f:
    u34 = json.load(f)

all_qs = u12 + u34 + u5_questions

assert len(all_qs) == 130, f"Expected 130, got {len(all_qs)}"

# Verify counts
type_counts = Counter(q["type"] for q in all_qs)
diff_counts = Counter(q["difficulty"] for q in all_qs)
unit_counts = Counter(q["unit"] for q in all_qs)
print("Total:", len(all_qs))
print("Types:", dict(type_counts))
print("Difficulties:", dict(diff_counts))
print("Units:", dict(unit_counts))

assert type_counts["mcq"] == 78 and type_counts["essay"] == 52
assert diff_counts["Direct"] == 39 and diff_counts["Medium"] == 65 and diff_counts["Hard"] == 26

# Deterministically balance MCQ correctIndex evenly across 0, 1, 2, 3 (20, 20, 19, 19)
rng = random.Random(20261219)
mcq_indices = [i for i, q in enumerate(all_qs) if q["type"] == "mcq"]
target_slots = ([0]*20 + [1]*20 + [2]*19 + [3]*19)
rng.shuffle(target_slots)

for idx, target in zip(mcq_indices, target_slots):
    q = all_qs[idx]
    correct_text = q["options"][q["correctIndex"]]
    others = [opt for j, opt in enumerate(q["options"]) if j != q["correctIndex"]]
    rng.shuffle(others)
    new_opts = others[:target] + [correct_text] + others[target:]
    q["options"] = new_opts
    q["correctIndex"] = target

# Interleave questions across Units and Formats (user said order doesn't have to be curriculum order!)
# Deterministic shuffle that feels like a real comprehensive Final Exam
rng.shuffle(all_qs)

for i, q in enumerate(all_qs, 1):
    q["id"] = i

# Verify balanced answer keys
key_dist = Counter(q["correctIndex"] for q in all_qs if q["type"] == "mcq")
print("Balanced MCQ Answer Keys:", dict(sorted(key_dist.items())))

# Check no duplicate question stems
stems = [q["question"] for q in all_qs]
assert len(stems) == len(set(stems)), "Duplicate question detected!"

out_path = "artifacts/file_generation/ttl=63d/intermediate/qb/calc1_130.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(all_qs, f, ensure_ascii=False, indent=2)
print("Saved", out_path, "successfully!")
