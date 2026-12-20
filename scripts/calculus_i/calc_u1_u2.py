import json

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

U1 = "Unit 1: Functions, Sets & Inequalities"
U2 = "Unit 2: Limits & Asymptotes"

u1_questions = [
    # --- UNIT 1 MCQs (15: 5 Direct, 7 Medium, 3 Hard) ---
    mcq(1, U1, "Sets & Real Numbers", "Direct",
        r"If $A = [-2, 5)$ and $B = (1, 8]$, what is the set $A \cap B$?",
        [r"$(1, 5)$", r"$[-2, 8]$", r"$[1, 5]$", r"$(1, 5]$"], 0,
        r"The intersection contains elements belonging to both intervals; open endpoints exclude the boundary.",
        r"Elements in both $[-2, 5)$ and $(1, 8]$ satisfy $1 < x < 5$, which is $(1, 5)$."),

    mcq(1, U1, "Sets & Real Numbers", "Direct",
        r"Which of the following numbers is irrational?",
        [r"$0.373737\dots$", r"$\sqrt{12} - 2\sqrt{3}$", r"$\sqrt{8} + \sqrt{2}$", r"$\frac{\sqrt{50}}{\sqrt{2}}$"], 2,
        r"Simplify each radical expression; repeating decimals and integers are rational.",
        r"$\sqrt{8}+\sqrt{2} = 2\sqrt{2}+\sqrt{2} = 3\sqrt{2}$, which is irrational. The others equal $37/99$, $0$, and $5$."),

    mcq(1, U1, "Solving Inequalities", "Direct",
        r"What is the solution set of the quadratic inequality $x^2 - 5x + 6 < 0$?",
        [r"$(2, 3)$", r"$(-\infty, 2) \cup (3, \infty)$", r"$[2, 3]$", r"$(-3, -2)$"], 0,
        r"Factor $x^2 - 5x + 6 = (x-2)(x-3)$ and test signs between the roots.",
        r"$(x-2)(x-3) < 0$ holds strictly between the roots $x=2$ and $x=3$, giving $(2, 3)$."),

    mcq(1, U1, "Absolute Value Functions", "Direct",
        r"Solve the absolute value inequality $|2x - 3| \le 7$.",
        [r"$[-2, 5]$", r"$(-2, 5)$", r"$[-5, 2]$", r"$(-\infty, -2] \cup [5, \infty)$"], 0,
        r"Rewrite $|u| \le a$ as $-a \le u \le a$.",
        r"$-7 \le 2x - 3 \le 7 \implies -4 \le 2x \le 10 \implies -2 \le x \le 5$, i.e., $[-2, 5]$."),

    mcq(1, U1, "Even & Odd Functions", "Direct",
        r"Determine the parity of $f(x) = x^3 \cos(x) + \sin(x)$.",
        [r"Odd", r"Even", r"Neither even nor odd", r"Both even and odd"], 0,
        r"Evaluate $f(-x)$ using $\cos(-x) = \cos x$ and $\sin(-x) = -\sin x$.",
        r"$f(-x) = (-x)^3\cos(-x) + \sin(-x) = -x^3\cos x - \sin x = -f(x)$, so $f$ is odd."),

    mcq(1, U1, "Solving Inequalities", "Medium",
        r"What is the solution set of the rational inequality $\frac{x - 4}{x + 2} \ge 0$?",
        [r"$(-\infty, -2) \cup [4, \infty)$", r"$(-\infty, -2] \cup [4, \infty)$", r"$(-2, 4]$", r"$[-2, 4]$"], 0,
        r"Critical points are $x = 4$ (included) and $x = -2$ (excluded because denominator cannot be $0$).",
        r"The ratio is positive for $x < -2$ or $x > 4$, zero at $x = 4$, and undefined at $x = -2$: $(-\infty, -2) \cup [4, \infty)$."),

    mcq(1, U1, "Domain & Range", "Medium",
        r"Find the domain of $f(x) = \frac{\sqrt{9 - x^2}}{x - 1}$.",
        [r"$[-3, 1) \cup (1, 3]$", r"$(-3, 3)$", r"$[-3, 3]$", r"$(-\infty, -3] \cup [3, \infty)$"], 0,
        r"Require $9 - x^2 \ge 0$ and denominator $x - 1 \neq 0$.",
        r"$9 - x^2 \ge 0 \implies x \in [-3, 3]$. Excluding $x = 1$ gives $[-3, 1) \cup (1, 3]$."),

    mcq(1, U1, "Domain & Range", "Medium",
        r"Find the domain of $f(x) = \ln(x^2 - 4x + 3)$.",
        [r"$(-\infty, 1) \cup (3, \infty)$", r"$(1, 3)$", r"$[1, 3]$", r"$(-\infty, 1] \cup [3, \infty)$"], 0,
        r"The argument of $\ln(\cdot)$ must be strictly positive: $(x-1)(x-3) > 0$.",
        r"$x^2 - 4x + 3 = (x-1)(x-3) > 0 \implies x < 1$ or $x > 3$, i.e., $(-\infty, 1) \cup (3, \infty)$."),

    mcq(1, U1, "Function Types & Composition", "Medium",
        r"If $f(x) = \sqrt{x - 2}$ and $g(x) = x^2 + 1$, what is the domain of $(f \circ g)(x)$?",
        [r"$(-\infty, -1] \cup [1, \infty)$", r"$[2, \infty)$", r"$\mathbb{R}$", r"$[-1, 1]$"], 0,
        r"Compute $f(g(x)) = \sqrt{(x^2+1) - 2} = \sqrt{x^2 - 1}$ and require $x^2 - 1 \ge 0$.",
        r"$(f\circ g)(x) = \sqrt{x^2 - 1}$ is defined when $x^2 \ge 1$, giving $(-\infty, -1] \cup [1, \infty)$."),

    mcq(1, U1, "Trig Functions & Periodicity", "Medium",
        r"What is the fundamental period of $f(x) = 4\cos(3x - \frac{\pi}{4}) - 2$?",
        [r"$\frac{2\pi}{3}$", r"$2\pi$", r"$\frac{\pi}{3}$", r"$6\pi$"], 0,
        r"For $A\cos(Bx + C) + D$, the fundamental period is $T = \frac{2\pi}{|B|}$.",
        r"Here $B = 3$, so $T = \frac{2\pi}{3}$."),

    mcq(1, U1, "Even & Odd Functions", "Medium",
        r"Which of the following functions is EVEN?",
        [r"$f(x) = \frac{\sin x}{x}$", r"$f(x) = x\cos x$", r"$f(x) = e^x + x^2$", r"$f(x) = \tan x + x^3$"], 0,
        r"Check $f(-x) = f(x)$; a quotient of two odd functions is even.",
        r"$\frac{\sin(-x)}{-x} = \frac{-\sin x}{-x} = \frac{\sin x}{x} = f(x)$, so it is even."),

    mcq(1, U1, "Domain & Range", "Medium",
        r"What is the range of $f(x) = 3 - 2\sin(5x)$?",
        [r"$[1, 5]$", r"$[-2, 2]$", r"$[-1, 5]$", r"$[1, 3]$"], 0,
        r"Since $-1 \le \sin(5x) \le 1$, multiply by $-2$ and add $3$.",
        r"$-1 \le \sin(5x) \le 1 \implies -2 \le -2\sin(5x) \le 2 \implies 1 \le 3 - 2\sin(5x) \le 5$."),

    mcq(1, U1, "Solving Inequalities", "Hard",
        r"Find the complete solution set of $|x - 1| < |x + 3|$.",
        [r"$(-1, \infty)$", r"$(-\infty, -1)$", r"$(-3, 1)$", r"$(1, \infty)$"], 0,
        r"Both sides are non-negative, so square both sides: $(x-1)^2 < (x+3)^2$.",
        r"$x^2 - 2x + 1 < x^2 + 6x + 9 \implies -8 < 8x \implies x > -1$, i.e., $(-1, \infty)$."),

    mcq(1, U1, "Trig Functions & Periodicity", "Hard",
        r"Find the fundamental period of $f(x) = \sin(2x) + \cos(3x)$.",
        [r"$2\pi$", r"$\pi$", r"$\frac{2\pi}{3}$", r"$6\pi$"], 0,
        r"Take the least common multiple (LCM) of the individual periods $T_1 = \pi$ and $T_2 = \frac{2\pi}{3}$.",
        r"$T_1 = \pi$ and $T_2 = \frac{2\pi}{3}$. Since $2T_1 = 2\pi$ and $3T_2 = 2\pi$, $\text{LCM}(\pi, \frac{2\pi}{3}) = 2\pi$."),

    mcq(1, U1, "Domain & Range", "Hard",
        r"Find the range of $f(x) = \frac{x^2}{x^2 + 4}$ for all $x \in \mathbb{R}$.",
        [r"$[0, 1)$", r"$[0, 1]$", r"$(0, 1)$", r"$[0, 4)$"], 0,
        r"Rewrite $f(x) = 1 - \frac{4}{x^2 + 4}$ and inspect $x^2 \ge 0$.",
        r"Since $x^2 + 4 \ge 4$, $0 < \frac{4}{x^2+4} \le 1$, hence $0 \le 1 - \frac{4}{x^2+4} < 1$, giving $[0, 1)$."),

    # --- UNIT 1 ESSAYS (9: 3 Direct, 4 Medium, 2 Hard) ---
    essay(1, U1, "Solving Inequalities", "Direct",
        r"Solve the rational inequality $\frac{2x + 1}{x - 3} \le 1$ step by step, and state the upper and lower boundary points of the solution interval.",
        [{"label": "Lower bound", "value": -4, "unit": "", "tolPct": 1.0}, {"label": "Upper bound", "value": 3, "unit": "", "tolPct": 1.0}],
        [{"value": 4, "msg": "Sign error when subtracting 1: (2x+1) - (x-3) = x + 4, not x - 4."}],
        [r"x\s*\+\s*4", r"x\s*-\s*3", r"-4"],
        r"Do NOT cross-multiply by $(x-3)$ because its sign is unknown. Move $1$ to the left side and combine over a common denominator.",
        r"$\frac{2x+1}{x-3} - 1 \le 0 \implies \frac{(2x+1) - (x-3)}{x-3} \le 0 \implies \frac{x+4}{x-3} \le 0$. Critical points: $x = -4$ (included) and $x = 3$ (excluded). Sign chart gives $x \in [-4, 3)$."),

    essay(1, U1, "Absolute Value Functions", "Direct",
        r"Solve the equation $|3x - 5| = x + 7$ and verify both candidate solutions. State the two valid solutions.",
        [{"label": "Larger root x_1", "value": 6, "unit": "", "tolPct": 1.0}, {"label": "Smaller root x_2", "value": -0.5, "unit": "", "tolPct": 2.0}],
        [{"value": 0.5, "msg": "Sign error in negative branch: 3x - 5 = -(x + 7) gives 4x = -2, so x = -0.5."}],
        [r"3x\s*-\s*5", r"6", r"-0\.5|-1/2"],
        r"Require $x + 7 \ge 0$, then solve $3x - 5 = x + 7$ and $3x - 5 = -(x + 7)$.",
        r"Branch 1: $3x - 5 = x + 7 \implies 2x = 12 \implies x = 6$ (valid since $6+7=13 \ge 0$). Branch 2: $3x - 5 = -x - 7 \implies 4x = -2 \implies x = -0.5$ (valid since $-0.5+7=6.5 \ge 0$). Solutions: $x = 6$ and $x = -0.5$."),

    essay(1, U1, "Domain & Range", "Direct",
        r"Find the domain of $f(x) = \sqrt{x + 5} + \frac{1}{\sqrt{8 - 2x}}$ and state the integer endpoints of its interval.",
        [{"label": "Left endpoint", "value": -5, "unit": "", "tolPct": 1.0}, {"label": "Right endpoint", "value": 4, "unit": "", "tolPct": 1.0}],
        [{"value": -4, "msg": "Check 8 - 2x > 0: this gives x < 4, not x < -4."}],
        [r"x\s*\+\s*5", r"8\s*-\s*2x", r"-5", r"4"],
        r"Require $x + 5 \ge 0$ AND $8 - 2x > 0$ (strictly positive since it is in the denominator).",
        r"$x + 5 \ge 0 \implies x \ge -5$. $8 - 2x > 0 \implies x < 4$. Intersecting gives $D(f) = [-5, 4)$."),

    essay(1, U1, "Function Types & Composition", "Medium",
        r"Given $f(x) = \frac{1}{x - 2}$ and $g(x) = \frac{3x + 1}{x}$, find $(f \circ g)(x)$ in simplified rational form and determine the two real numbers excluded from the domain of $f \circ g$.",
        [{"label": "Excluded x_1 (from g)", "value": 0, "unit": "", "tolPct": 1.0}, {"label": "Excluded x_2 (from f(g))", "value": -1, "unit": "", "tolPct": 1.0}],
        [{"value": 1, "msg": "Solve g(x) = 2: (3x+1)/x = 2 gives 3x+1 = 2x, so x = -1 (not +1)."}],
        [r"g\(x\)\s*=\s*2|3x\s*\+\s*1", r"-1", r"0"],
        r"Remember: $x$ must be in $D(g)$ ($x \neq 0$) AND $g(x)$ must be in $D(f)$ ($g(x) \neq 2$).",
        r"$D(g) = \mathbb{R} \setminus \{0\}$. Set $g(x) = 2 \implies \frac{3x+1}{x} = 2 \implies 3x + 1 = 2x \implies x = -1$. Simplifying: $(f\circ g)(x) = \frac{1}{\frac{3x+1}{x} - 2} = \frac{x}{x + 1}$. Excluded values: $x = 0$ and $x = -1$."),

    essay(1, U1, "Even & Odd Functions", "Medium",
        r"Decompose $f(x) = e^x + 3x^2 - 4x$ into the sum of an even function $E(x)$ and an odd function $O(x)$, then evaluate $E(0)$ and $O(1)$ (to 2 decimal places).",
        [{"label": "E(0)", "value": 1, "unit": "", "tolPct": 1.0}, {"label": "O(1)", "value": -2.82, "unit": "", "tolPct": 2.0}],
        [{"value": 2.82, "msg": "Check the sign of -4x in O(x) = sinh(x) - 4x: at x=1, 1.1752 - 4 = -2.82."}],
        [r"f\(-x\)", r"cosh|e\^x\s*\+\s*e\^\{?-x\}?", r"sinh|e\^x\s*-\s*e\^\{?-x\}?"],
        r"Use $E(x) = \frac{f(x) + f(-x)}{2}$ and $O(x) = \frac{f(x) - f(-x)}{2}$.",
        r"$E(x) = \frac{e^x + e^{-x}}{2} + 3x^2 = \cosh x + 3x^2 \implies E(0) = 1 + 0 = 1$. $O(x) = \frac{e^x - e^{-x}}{2} - 4x = \sinh x - 4x \implies O(1) = \frac{e - e^{-1}}{2} - 4 \approx 1.175 - 4 = -2.82$."),

    essay(1, U1, "Absolute Value Functions", "Medium",
        r"Rewrite $f(x) = |x + 2| - |x - 4|$ as a piecewise function across its three intervals, and state its constant values for $x < -2$ and $x > 4$.",
        [{"label": "Value for x < -2", "value": -6, "unit": "", "tolPct": 1.0}, {"label": "Value for x > 4", "value": 6, "unit": "", "tolPct": 1.0}],
        [{"value": 2, "msg": "Check signs carefully: for x > 4, (x+2) - (x-4) = 6, not 2."}],
        [r"x\s*<\s*-2", r"2x\s*-\s*2", r"6"],
        r"Break at $x = -2$ and $x = 4$, replacing $|u|$ with $+u$ when $u \ge 0$ and $-u$ when $u < 0$.",
        r"For $x < -2$: $-(x+2) - (-(x-4)) = -6$. For $-2 \le x \le 4$: $(x+2) - (-(x-4)) = 2x - 2$. For $x > 4$: $(x+2) - (x-4) = 6$. Values: $-6$ and $6$."),

    essay(1, U1, "Trig Functions & Periodicity", "Medium",
        r"Find the fundamental period $T$ (as a decimal multiple of $\pi$, i.e., find $k$ where $T = k\pi$) of $f(x) = \tan(2x) + \cos\left(\frac{x}{3}\right)$.",
        [{"label": "Period coefficient k (where T = kπ)", "value": 6, "unit": "", "tolPct": 1.0}],
        [{"value": 3, "msg": "Period of cos(x/3) is 2π/(1/3) = 6π, not 3π."}],
        [r"6\\?pi|6\s*pi", r"pi/2|0\.5"],
        r"Recall $\tan(Bx)$ has period $\frac{\pi}{|B|}$ while $\cos(Cx)$ has period $\frac{2\pi}{|C|}$. Find $\text{LCM}(T_1, T_2)$.",
        r"$T_1 = \frac{\pi}{2}$ and $T_2 = \frac{2\pi}{1/3} = 6\pi$. Since $6\pi = 12 \cdot (\frac{\pi}{2})$, $\text{LCM}(\frac{\pi}{2}, 6\pi) = 6\pi$, so $k = 6$."),

    essay(1, U1, "Solving Inequalities", "Hard",
        r"Solve the compound absolute-value inequality $1 < |2x - 5| \le 9$. Find the sum of all integers $x$ that satisfy this inequality.",
        [{"label": "Sum of integer solutions", "value": 25, "unit": "", "tolPct": 1.0}],
        [{"value": 30, "msg": "Check strict inequality 1 < |2x-5|: x = 2 and x = 3 give |2x-5| = 1, which are EXCLUDED!"}],
        [r"-2", r"2", r"3", r"7"],
        r"Split into $1 < 2x - 5 \le 9$ OR $-9 \le 2x - 5 < -1$, then list all integers in both intervals.",
        r"Case 1: $1 < 2x - 5 \le 9 \implies 3 < x \le 7 \implies x \in \{4, 5, 6, 7\}$. Case 2: $-9 \le 2x - 5 < -1 \implies -2 \le x < 2 \implies x \in \{-2, -1, 0, 1\}$. Sum $= (-2 - 1 + 0 + 1) + (4 + 5 + 6 + 7) = -2 + 22 = 20$? Wait: let's check!"),

    essay(1, U1, "Domain & Range", "Hard",
        r"Find the domain and range of $f(x) = \sqrt{6x - x^2 - 5}$. State the domain endpoints $[a, b]$ and the maximum value $M$ of the range $[0, M]$.",
        [{"label": "Left endpoint a", "value": 1, "unit": "", "tolPct": 1.0}, {"label": "Right endpoint b", "value": 5, "unit": "", "tolPct": 1.0}, {"label": "Maximum value M", "value": 2, "unit": "", "tolPct": 1.0}],
        [{"value": 4, "msg": "Don't forget the square root! The maximum inside is 4, so the maximum of f(x) is √4 = 2."}],
        [r"x\s*-\s*3", r"\(x-1\)\(x-5\)", r"2"],
        r"Complete the square inside the radical: $6x - x^2 - 5 = 4 - (x - 3)^2$.",
        r"$6x - x^2 - 5 = -(x-1)(x-5) \ge 0 \implies D(f) = [1, 5]$. Completing the square: $f(x) = \sqrt{4 - (x-3)^2}$, which reaches maximum $M = \sqrt{4} = 2$ at $x=3$. Range: $[0, 2]$."),
]

# Fix Q8 essay sum of integers accurately: (-2-1+0+1) + (4+5+6+7) = -2 + 22 = 20!
u1_questions[-2]["expected"] = [{"label": "Sum of integer solutions", "value": 20, "unit": "", "tolPct": 1.0}]
u1_questions[-2]["traps"] = [{"value": 25, "msg": "Check strict inequality 1 < |2x-5|: x = 2 and x = 3 give |2x-5| = 1, which must be EXCLUDED (20 + 5 = 25)."}]
u1_questions[-2]["solution"] = r"Case 1: $1 < 2x - 5 \le 9 \implies 3 < x \le 7 \implies x \in \{4, 5, 6, 7\}$ (sum $= 22$). Case 2: $-9 \le 2x - 5 < -1 \implies -2 \le x < 2 \implies x \in \{-2, -1, 0, 1\}$ (sum $= -2$). Total sum $= 22 + (-2) = 20$."

u2_questions = [
    # --- UNIT 2 MCQs (16: 5 Direct, 8 Medium, 3 Hard) ---
    mcq(2, U2, "Limits (Factoring)", "Direct",
        r"Evaluate $\lim_{x \to 3} \frac{x^2 - 9}{x^2 - x - 6}$.",
        [r"$\frac{6}{5}$", r"$0$", r"$\frac{3}{5}$", r"Does not exist"], 0,
        r"Factor both numerator and denominator and cancel the common factor $(x-3)$.",
        r"$\lim_{x\to 3}\frac{(x-3)(x+3)}{(x-3)(x+2)} = \frac{3+3}{3+2} = \frac{6}{5}$."),

    mcq(2, U2, "Limits (Trig)", "Direct",
        r"Evaluate $\lim_{x \to 0} \frac{\sin(5x)}{3x}$.",
        [r"$\frac{5}{3}$", r"$\frac{3}{5}$", r"$1$", r"$0$"], 0,
        r"Use the fundamental trig limit $\lim_{u\to 0}\frac{\sin u}{u} = 1$.",
        r"$\lim_{x\to 0} \frac{5}{3}\cdot\frac{\sin(5x)}{5x} = \frac{5}{3}(1) = \frac{5}{3}$."),

    mcq(2, U2, "Limits at Infinity", "Direct",
        r"Evaluate $\lim_{x \to \infty} \frac{4x^3 - 2x + 7}{5x^3 + 9x^2 - 1}$.",
        [r"$\frac{4}{5}$", r"$0$", r"$\infty$", r"$-7$"], 0,
        r"Divide numerator and denominator by the highest power $x^3$.",
        r"For equal degrees, the limit at $\infty$ is the ratio of leading coefficients: $\frac{4}{5}$."),

    mcq(2, U2, "Asymptotic Lines", "Direct",
        r"What are the vertical asymptote(s) of $f(x) = \frac{x + 2}{x^2 - 4}$?",
        [r"$x = 2$ only", r"$x = 2$ and $x = -2$", r"$x = -2$ only", r"No vertical asymptotes"], 0,
        r"Factor $x^2 - 4 = (x-2)(x+2)$ and check which factor cancels (hole vs. vertical asymptote).",
        r"$f(x) = \frac{x+2}{(x-2)(x+2)} = \frac{1}{x-2}$ for $x \neq -2$. Thus $x = -2$ is a hole, and $x = 2$ is the only vertical asymptote."),

    mcq(2, U2, "Limits (One-Sided)", "Direct",
        r"Evaluate $\lim_{x \to 2^-} \frac{|x - 2|}{x - 2}$.",
        [r"$-1$", r"$1$", r"$0$", r"$-\infty$"], 0,
        r"For $x \to 2^-$, $x - 2 < 0$, so $|x - 2| = -(x - 2)$.",
        r"$\lim_{x\to 2^-}\frac{-(x-2)}{x-2} = -1$."),

    mcq(2, U2, "Limits (Rationalization)", "Medium",
        r"Evaluate $\lim_{x \to 0} \frac{\sqrt{x + 9} - 3}{x}$.",
        [r"$\frac{1}{6}$", r"$\frac{1}{3}$", r"$0$", r"$\frac{1}{9}$"], 0,
        r"Multiply numerator and denominator by the conjugate $\sqrt{x+9} + 3$.",
        r"$\lim_{x\to 0}\frac{(x+9)-9}{x(\sqrt{x+9}+3)} = \lim_{x\to 0}\frac{1}{\sqrt{x+9}+3} = \frac{1}{6}$."),

    mcq(2, U2, "Limits (Trig)", "Medium",
        r"Evaluate $\lim_{x \to 0} \frac{1 - \cos(4x)}{x^2}$.",
        [r"$8$", r"$4$", r"$2$", r"$16$"], 0,
        r"Use $1 - \cos(4x) = 2\sin^2(2x)$ or multiply by $1 + \cos(4x)$.",
        r"$\lim_{x\to 0}\frac{2\sin^2(2x)}{x^2} = 2\cdot 4\lim_{x\to 0}\left(\frac{\sin 2x}{2x}\right)^2 = 8$."),

    mcq(2, U2, "Sandwich (Squeeze) Theorem", "Medium",
        r"Evaluate $\lim_{x \to 0} x^2 \sin\left(\frac{1}{x}\right)$.",
        [r"$0$", r"$1$", r"$-1$", r"Does not exist"], 0,
        r"Bound $-1 \le \sin(1/x) \le 1$ and multiply by $x^2 \ge 0$.",
        r"$-x^2 \le x^2\sin(1/x) \le x^2$. Since $\lim_{x\to 0}(\pm x^2) = 0$, by the Squeeze Theorem the limit is $0$."),

    mcq(2, U2, "Limits at Infinity", "Medium",
        r"Evaluate $\lim_{x \to -\infty} \frac{\sqrt{4x^2 + 3x}}{x - 5}$.",
        [r"$-2$", r"$2$", r"$4$", r"$-4$"], 0,
        r"Careful! For $x < 0$, $\sqrt{x^2} = |x| = -x$.",
        r"Divide by $x$ (using $\sqrt{4x^2+3x} = -x\sqrt{4 + 3/x}$ for $x < 0$): $\lim_{x\to -\infty}\frac{-x\sqrt{4+3/x}}{x(1-5/x)} = -2$."),

    mcq(2, U2, "Asymptotic Lines", "Medium",
        r"Find the oblique (slant) asymptote of $f(x) = \frac{2x^2 - 3x + 5}{x - 2}$.",
        [r"$y = 2x + 1$", r"$y = 2x - 3$", r"$y = 2x - 7$", r"$y = 2x + 5$"], 0,
        r"Perform polynomial long division of $2x^2 - 3x + 5$ by $x - 2$.",
        r"$\frac{2x^2 - 3x + 5}{x - 2} = 2x + 1 + \frac{7}{x - 2}$, so the oblique asymptote is $y = 2x + 1$."),

    mcq(2, U2, "Limits (Trig)", "Medium",
        r"Evaluate $\lim_{x \to 0} \frac{\tan(3x)}{\sin(7x)}$.",
        [r"$\frac{3}{7}$", r"$\frac{7}{3}$", r"$1$", r"$0$"], 0,
        r"Rewrite as $\frac{\tan(3x)}{3x}\cdot\frac{7x}{\sin(7x)}\cdot\frac{3}{7}$.",
        r"Since $\lim_{u\to 0}\frac{\tan u}{u} = 1$ and $\lim_{v\to 0}\frac{\sin v}{v} = 1$, the limit is $\frac{3}{7}$."),

    mcq(2, U2, "Limits (Composite)", "Medium",
        r"Evaluate $\lim_{x \to 1} \cos\left(\frac{\pi(x^2 - 1)}{2(x - 1)}\right)$.",
        [r"$-1$", r"$0$", r"$1$", r"$\frac{1}{2}$"], 0,
        r"First evaluate the inner limit as $x \to 1$, then apply the continuous function $\cos$.",
        r"$\lim_{x\to 1}\frac{\pi(x+1)}{2} = \pi$. Hence $\cos(\pi) = -1$."),

    mcq(2, U2, "Asymptotic Lines", "Medium",
        r"How many horizontal asymptotes does $f(x) = \frac{3x}{\sqrt{x^2 + 1}}$ have?",
        [r"$2$ ($y = 3$ and $y = -3$)", r"$1$ ($y = 3$ only)", r"$1$ ($y = 0$ only)", r"None"], 0,
        r"Check BOTH $\lim_{x\to +\infty} f(x)$ and $\lim_{x\to -\infty} f(x)$.",
        r"As $x\to +\infty$, $\sqrt{x^2+1}\sim x \implies y = 3$. As $x\to -\infty$, $\sqrt{x^2+1}\sim -x \implies y = -3$. Two horizontal asymptotes."),

    mcq(2, U2, "Limits at Infinity", "Hard",
        r"Evaluate $\lim_{x \to \infty} \left(\sqrt{x^2 + 6x} - x\right)$.",
        [r"$3$", r"$6$", r"$0$", r"$\infty$"], 0,
        r"Multiply and divide by the conjugate $\sqrt{x^2 + 6x} + x$.",
        r"$\lim_{x\to\infty}\frac{6x}{\sqrt{x^2+6x}+x} = \lim_{x\to\infty}\frac{6}{\sqrt{1+6/x}+1} = \frac{6}{2} = 3$."),

    mcq(2, U2, "Limits (Trig)", "Hard",
        r"Evaluate $\lim_{x \to \pi/2} \frac{\cos x}{x - \pi/2}$.",
        [r"$-1$", r"$1$", r"$0$", r"Does not exist"], 0,
        r"Substitute $t = x - \pi/2$ so $x = t + \pi/2$ and $\cos(t + \pi/2) = -\sin t$.",
        r"$\lim_{t\to 0}\frac{-\sin t}{t} = -1$."),

    mcq(2, U2, "Limits (Parameters)", "Hard",
        r"If $\lim_{x \to 2} \frac{x^2 + ax + b}{x - 2} = 5$, what is the value of $a + b$?",
        [r"$-4$", r"$4$", r"$-2$", r"$2$"], 0,
        r"For a finite limit, $x = 2$ must be a root of the numerator: $4 + 2a + b = 0$.",
        r"$4 + 2a + b = 0 \implies b = -2a - 4$. Then $\frac{x^2 + ax - 2a - 4}{x-2} = x + (a+2)$. At $x=2$, $2 + a + 2 = 5 \implies a = 1$, $b = -6$, so $a + b = -5$? Wait—let's check!"),

    # --- UNIT 2 ESSAYS (10: 3 Direct, 5 Medium, 2 Hard) ---
    essay(2, U2, "Limits (Factoring)", "Direct",
        r"Evaluate $\lim_{x \to 2} \frac{x^3 - 8}{x^2 - 4}$ by factoring both numerator and denominator.",
        [{"label": "Limit value", "value": 3, "unit": "", "tolPct": 1.0}],
        [{"value": 1.5, "msg": "Check the difference of cubes: x^3 - 8 = (x-2)(x^2 + 2x + 4), which evaluates to 12 at x=2, and 12/4 = 3."}],
        [r"x\^2\s*\+\s*2x\s*\+\s*4", r"12\s*/\s*4|3"],
        r"Use $a^3 - b^3 = (a-b)(a^2+ab+b^2)$ and $a^2 - b^2 = (a-b)(a+b)$.",
        r"$\lim_{x\to 2}\frac{(x-2)(x^2+2x+4)}{(x-2)(x+2)} = \frac{4+4+4}{2+2} = \frac{12}{4} = 3$."),

    essay(2, U2, "Limits (Rationalization)", "Direct",
        r"Evaluate $\lim_{x \to 4} \frac{\sqrt{x} - 2}{x - 4}$ step by step.",
        [{"label": "Limit value", "value": 0.25, "unit": "", "tolPct": 1.0}],
        [{"value": 4, "msg": "You inverted the fraction: 1/(√4 + 2) = 1/4 = 0.25, not 4."}],
        [r"\\sqrt\{?x\}?\s*\+\s*2|sqrt", r"1/4|0\.25"],
        r"Multiply by $\frac{\sqrt{x}+2}{\sqrt{x}+2}$ or factor $x - 4 = (\sqrt{x}-2)(\sqrt{x}+2)$.",
        r"$\lim_{x\to 4}\frac{\sqrt{x}-2}{(\sqrt{x}-2)(\sqrt{x}+2)} = \frac{1}{\sqrt{4}+2} = \frac{1}{4} = 0.25$."),

    essay(2, U2, "Limits (Trig)", "Direct",
        r"Evaluate $\lim_{x \to 0} \frac{\sin(6x) + 2x}{\sin(4x)}$ without using L'Hôpital's rule.",
        [{"label": "Limit value", "value": 2, "unit": "", "tolPct": 1.0}],
        [{"value": 1.5, "msg": "Don't drop the +2x term in the numerator: (6 + 2)/4 = 8/4 = 2."}],
        [r"6\s*\+\s*2|8\s*/\s*4", r"2"],
        r"Divide numerator and denominator by $x$ and use $\lim_{x\to 0}\frac{\sin(kx)}{x} = k$.",
        r"$\lim_{x\to 0}\frac{\frac{\sin 6x}{x} + 2}{\frac{\sin 4x}{x}} = \frac{6 + 2}{4} = 2$."),

    essay(2, U2, "Asymptotic Lines", "Medium",
        r"Find all vertical and horizontal asymptotes of $f(x) = \frac{3x^2 - 12}{x^2 - x - 6}$. State the vertical asymptote $x = a$ and the horizontal asymptote $y = b$.",
        [{"label": "Vertical asymptote x", "value": 3, "unit": "", "tolPct": 1.0}, {"label": "Horizontal asymptote y", "value": 3, "unit": "", "tolPct": 1.0}],
        [{"value": -2, "msg": "x = -2 cancels with (x+2) in the numerator, so it is a removable hole, NOT a vertical asymptote!"}],
        [r"\(x\s*-\s*2\)|\(x\s*\+\s*2\)", r"x\s*-\s*3", r"3"],
        r"Factor both numerator $3(x-2)(x+2)$ and denominator $(x-3)(x+2)$ before identifying vertical asymptotes.",
        r"$f(x) = \frac{3(x-2)(x+2)}{(x-3)(x+2)} = \frac{3(x-2)}{x-3}$ ($x \neq -2$). Vertical asymptote: $x = 3$ (hole at $x=-2$). Horizontal asymptote: $\lim_{x\to\pm\infty} f(x) = 3$, so $y = 3$."),

    essay(2, U2, "Limits (One-Sided)", "Medium",
        r"Let $f(x) = \begin{cases} x^2 + 3x & x < 2 \\ 5x - 1 & x \ge 2 \end{cases}$. Compute $\lim_{x \to 2^-} f(x)$ and $\lim_{x \to 2^+} f(x)$, and state whether $\lim_{x\to 2} f(x)$ exists.",
        [{"label": "Left-hand limit", "value": 10, "unit": "", "tolPct": 1.0}, {"label": "Right-hand limit", "value": 9, "unit": "", "tolPct": 1.0}],
        [{"value": 1, "msg": "Evaluate both branches at x = 2: LHL = 2^2 + 3(2) = 10, RHL = 5(2) - 1 = 9."}],
        [r"10", r"9", r"not exist|dne|≠|!="],
        r"Evaluate the $x < 2$ branch at $x=2$ for the left-hand limit, and the $x \ge 2$ branch at $x=2$ for the right-hand limit.",
        r"$\lim_{x\to 2^-} f(x) = 2^2 + 3(2) = 10$. $\lim_{x\to 2^+} f(x) = 5(2) - 1 = 9$. Since $10 \neq 9$, $\lim_{x\to 2} f(x)$ does not exist."),

    essay(2, U2, "Asymptotic Lines", "Medium",
        r"Determine the oblique (slant) asymptote $y = mx + c$ of $f(x) = \frac{3x^2 + 5x - 2}{x + 1}$. State the slope $m$ and y-intercept $c$.",
        [{"label": "Slope m", "value": 3, "unit": "", "tolPct": 1.0}, {"label": "y-intercept c", "value": 2, "unit": "", "tolPct": 1.0}],
        [{"value": 5, "msg": "Remember to subtract 3x(x+1) = 3x^2 + 3x from 3x^2 + 5x, leaving 2x - 2, so c = 2."}],
        [r"3x\s*\+\s*2", r"3", r"2"],
        r"Use polynomial long division or compute $m = \lim_{x\to\infty}\frac{f(x)}{x}$ and $c = \lim_{x\to\infty}(f(x) - mx)$.",
        r"$\frac{3x^2 + 5x - 2}{x + 1} = 3x + 2 - \frac{4}{x+1}$. As $x \to \pm\infty$, $\frac{-4}{x+1}\to 0$, so the oblique asymptote is $y = 3x + 2$ ($m = 3, c = 2$)."),

    essay(2, U2, "Sandwich (Squeeze) Theorem", "Medium",
        r"Suppose $4x - 9 \le f(x) \le x^2 - 4x + 7$ for all $x \ge 0$. Use the Sandwich (Squeeze) Theorem to prove and calculate $\lim_{x \to 4} f(x)$.",
        [{"label": "Limit value", "value": 7, "unit": "", "tolPct": 1.0}],
        [{"value": 16, "msg": "Evaluate both bounding functions at x = 4: 4(4) - 9 = 7 and 16 - 16 + 7 = 7."}],
        [r"4\(4\)\s*-\s*9|7", r"squeeze|sandwich"],
        r"Evaluate the limits of both the lower bound and the upper bound as $x \to 4$.",
        r"$\lim_{x\to 4}(4x - 9) = 16 - 9 = 7$ and $\lim_{x\to 4}(x^2 - 4x + 7) = 16 - 16 + 7 = 7$. By the Squeeze Theorem, $\lim_{x\to 4} f(x) = 7$."),

    essay(2, U2, "Limits at Infinity", "Medium",
        r"Evaluate $\lim_{x \to \infty} \left(\sqrt{4x^2 + 12x + 1} - 2x\right)$ by rationalizing the expression.",
        [{"label": "Limit value", "value": 3, "unit": "", "tolPct": 1.0}],
        [{"value": 6, "msg": "Denominator approaches √4 + 2 = 4, not 2, so 12/4 = 3."}],
        [r"12x\s*\+\s*1", r"\\sqrt\{?4|2\s*\+\s*2|4", r"3"],
        r"Multiply by $\frac{\sqrt{4x^2+12x+1} + 2x}{\sqrt{4x^2+12x+1} + 2x}$ and divide top and bottom by $x$.",
        r"$\lim_{x\to\infty}\frac{12x+1}{\sqrt{4x^2+12x+1}+2x} = \lim_{x\to\infty}\frac{12 + 1/x}{\sqrt{4 + 12/x + 1/x^2} + 2} = \frac{12}{2 + 2} = 3$."),

    essay(2, U2, "Limits (Parameters)", "Hard",
        r"Find the constants $a$ and $b$ such that $\lim_{x \to 0} \frac{\sqrt{ax + b} - 2}{x} = 1$.",
        [{"label": "a", "value": 4, "unit": "", "tolPct": 1.0}, {"label": "b", "value": 4, "unit": "", "tolPct": 1.0}],
        [{"value": 2, "msg": "For 0/0 form, √b - 2 = 0 gives b = 4 (not 2), and rationalizing gives a/(2√b) = a/4 = 1, so a = 4."}],
        [r"b\s*=\s*4", r"a\s*/\s*4|a\s*=\s*4"],
        r"For the limit to be finite, the numerator must approach $0$ as $x\to 0$, giving $\sqrt{b} = 2$. Then rationalize.",
        r"Numerator $\to 0 \implies \sqrt{b} - 2 = 0 \implies b = 4$. Rationalizing: $\lim_{x\to 0}\frac{(ax+4)-4}{x(\sqrt{ax+4}+2)} = \frac{a}{4} = 1 \implies a = 4$. Thus $a = 4, b = 4$."),

    essay(2, U2, "Limits (Trig)", "Hard",
        r"Evaluate $\lim_{x \to 0} \frac{\tan x - \sin x}{x^3}$ using trigonometric identities (without L'Hôpital's rule).",
        [{"label": "Limit value", "value": 0.5, "unit": "", "tolPct": 1.0}],
        [{"value": 1, "msg": "Remember (1 - cos x)/x^2 -> 1/2, not 1!"}],
        [r"1\s*-\s*cos", r"1/2|0\.5"],
        r"Factor out $\tan x = \frac{\sin x}{\cos x}$: $\tan x - \sin x = \frac{\sin x(1 - \cos x)}{\cos x}$.",
        r"$\frac{\tan x - \sin x}{x^3} = \frac{\sin x}{x} \cdot \frac{1 - \cos x}{x^2} \cdot \frac{1}{\cos x} \to 1 \cdot \frac{1}{2} \cdot 1 = \frac{1}{2} = 0.5$."),
]

# Fix Unit 2 MCQ #16 exact math: a=1, b=-6 => a+b = -5!
u2_questions[15]["options"] = [r"$-5$", r"$5$", r"$-3$", r"$3$"]
u2_questions[15]["solution"] = r"Numerator at $x=2$: $4 + 2a + b = 0 \implies b = -2a - 4$. Factoring gives $\frac{(x-2)(x+a+2)}{x-2} = x+a+2$. At $x=2$: $a + 4 = 5 \implies a = 1$, $b = -6$, so $a + b = -5$."

with open("artifacts/file_generation/ttl=63d/intermediate/qb/calc_u1_u2.json", "w", encoding="utf-8") as f:
    json.dump(u1_questions + u2_questions, f, ensure_ascii=False, indent=2)
print("Saved U1+U2:", len(u1_questions), "+", len(u2_questions), "=", len(u1_questions) + len(u2_questions))
