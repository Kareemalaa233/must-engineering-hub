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

U3 = "Unit 3: Continuity & Differentiability"
U4 = "Unit 4: Differentiation & Inverses"

u3_questions = [
    # --- UNIT 3 MCQs (12: 4 Direct, 6 Medium, 2 Hard) ---
    mcq(3, U3, "Discontinuity Types", "Direct",
        r"What type of discontinuity does $f(x) = \frac{x^2 - 16}{x - 4}$ have at $x = 4$?",
        [r"Removable discontinuity (hole)", r"Jump discontinuity", r"Infinite discontinuity", r"Continuous at $x = 4$"], 0,
        r"Check if $\lim_{x\to 4} f(x)$ exists finitely.",
        r"$\lim_{x\to 4}\frac{(x-4)(x+4)}{x-4} = 8$ exists finitely, while $f(4)$ is undefined, so it is a removable discontinuity."),

    mcq(3, U3, "Discontinuity Types", "Direct",
        r"Classify the discontinuity of $f(x) = \frac{|x - 3|}{x - 3}$ at $x = 3$.",
        [r"Jump discontinuity", r"Removable discontinuity", r"Infinite discontinuity", r"Oscillating discontinuity"], 0,
        r"Compare the left-hand limit ($-1$) and right-hand limit ($+1$).",
        r"$\lim_{x\to 3^-} f(x) = -1 \neq 1 = \lim_{x\to 3^+} f(x)$. Finite unequal one-sided limits define a jump discontinuity."),

    mcq(3, U3, "Differentiation (Main Definition)", "Direct",
        r"The limit $\lim_{h \to 0} \frac{(3 + h)^4 - 81}{h}$ represents $f'(a)$ for which function and point?",
        [r"$f(x) = x^4$ at $a = 3$", r"$f(x) = 4x^3$ at $a = 3$", r"$f(x) = x^4$ at $a = 81$", r"$f(x) = (x+3)^4$ at $a = 3$"], 0,
        r"Match against $f'(a) = \lim_{h\to 0}\frac{f(a+h) - f(a)}{h}$.",
        r"With $f(x) = x^4$ and $a = 3$, $f(3) = 81$, giving $f'(3) = 4(3)^3 = 108$."),

    mcq(3, U3, "Non-Differentiability Types", "Direct",
        r"Why is $f(x) = |x - 5|$ not differentiable at $x = 5$?",
        [r"It has a corner (sharp point) where $f'_-(5) = -1 \neq 1 = f'_+(5)$", r"It is discontinuous at $x = 5$", r"It has a vertical tangent at $x = 5$", r"It has a vertical cusp at $x = 5$"], 0,
        r"Compare the left and right derivatives of $|x-5|$ at $x=5$.",
        r"$f$ is continuous at $5$, with finite unequal one-sided derivatives $-1$ and $+1$ (a corner)."),

    mcq(3, U3, "Continuity (Parameters)", "Medium",
        r"Find $k$ so that $f(x) = \begin{cases} \frac{\sin(3x)}{x} & x \neq 0 \\ 2k - 1 & x = 0 \end{cases}$ is continuous at $x = 0$.",
        [r"$k = 2$", r"$k = 3$", r"$k = 1$", r"$k = \frac{1}{2}$"], 0,
        r"Set $\lim_{x\to 0} f(x) = f(0)$.",
        r"$\lim_{x\to 0}\frac{\sin 3x}{x} = 3$. Setting $2k - 1 = 3$ gives $k = 2$."),

    mcq(3, U3, "Non-Differentiability Types", "Medium",
        r"What type of non-differentiability does $f(x) = x^{1/3}$ exhibit at $x = 0$?",
        [r"Vertical tangent ($f'_-(0) = f'_+(0) = +\infty$)", r"Vertical cusp ($f'_-(0) = -\infty, f'_+(0) = +\infty$)", r"Corner (finite unequal derivatives)", r"Jump discontinuity"], 0,
        r"Check $\lim_{x\to 0^\pm} \frac{1}{3x^{2/3}}$; note $x^{2/3} > 0$ on both sides.",
        r"$f'(x) = \frac{1}{3x^{2/3}} \to +\infty$ from both left and right, which is a vertical tangent."),

    mcq(3, U3, "Non-Differentiability Types", "Medium",
        r"What type of non-differentiability does $f(x) = x^{2/3}$ exhibit at $x = 0$?",
        [r"Vertical cusp ($f'_-(0) = -\infty, f'_+(0) = +\infty$)", r"Vertical tangent ($f'_-(0) = f'_+(0) = +\infty$)", r"Corner", r"Removable discontinuity"], 0,
        r"Inspect $f'(x) = \frac{2}{3x^{1/3}}$ as $x \to 0^-$ vs. $x \to 0^+$.",
        r"As $x \to 0^-$, $f'(x) \to -\infty$; as $x \to 0^+$, $f'(x) \to +\infty$. Opposite infinities define a vertical cusp."),

    mcq(3, U3, "Continuity & Differentiability", "Medium",
        r"Which statement is ALWAYS true for a function $f$ at $x = c$?",
        [r"If $f$ is differentiable at $c$, then $f$ is continuous at $c$", r"If $f$ is continuous at $c$, then $f$ is differentiable at $c$", r"If $\lim_{x\to c} f(x)$ exists, then $f$ is continuous at $c$", r"If $f$ is not differentiable at $c$, then $f$ is discontinuous at $c$"], 0,
        r"Differentiability implies continuity, but the converse fails (e.g., $|x|$ at $0$).",
        r"Differentiability at $c$ guarantees continuity at $c$. Continuity alone does not guarantee differentiability."),

    mcq(3, U3, "Discontinuity Types", "Medium",
        r"For $f(x) = \frac{x - 1}{x^2 - 3x + 2}$, classify the discontinuities at $x = 1$ and $x = 2$.",
        [r"Removable at $x = 1$; infinite at $x = 2$", r"Infinite at $x = 1$; removable at $x = 2$", r"Both infinite", r"Both removable"], 0,
        r"Factor the denominator: $(x-1)(x-2)$.",
        r"$f(x) = \frac{1}{x-2}$ for $x \neq 1$. So $x=1$ is removable (limit $-1$) and $x=2$ is infinite."),

    mcq(3, U3, "Differentiation (Main Definition)", "Medium",
        r"Evaluate $\lim_{h \to 0} \frac{\cos(\frac{\pi}{6} + h) - \frac{\sqrt{3}}{2}}{h}$ by recognizing it as a derivative.",
        [r"$-\frac{1}{2}$", r"$\frac{1}{2}$", r"$-\frac{\sqrt{3}}{2}$", r"$\frac{\sqrt{3}}{2}$"], 0,
        r"This is $f'(\pi/6)$ for $f(x) = \cos x$.",
        r"$f'(x) = -\sin x$, so $f'(\pi/6) = -\sin(\pi/6) = -\frac{1}{2}$."),

    mcq(3, U3, "Differentiability (Piecewise)", "Hard",
        r"Find $a$ and $b$ so that $f(x) = \begin{cases} x^2 & x \le 1 \\ ax + b & x > 1 \end{cases}$ is differentiable at $x = 1$.",
        [r"$a = 2, b = -1$", r"$a = 1, b = 0$", r"$a = 2, b = 1$", r"$a = -2, b = 3$"], 0,
        r"Enforce BOTH continuity ($a + b = 1$) and equal one-sided derivatives ($a = 2(1)$).",
        r"Derivative match: $f'_-(1) = 2(1) = 2 = a$. Continuity match: $1^2 = a(1) + b \implies b = 1 - 2 = -1$."),

    mcq(3, U3, "Continuity on Intervals", "Hard",
        r"At how many points in $\mathbb{R}$ is $f(x) = \frac{1}{x^2 - 1} + \frac{x - 1}{x^2 - 4x + 3}$ discontinuous?",
        [r"$3$ ($x = -1, 1, 3$)", r"$2$ ($x = -1, 3$)", r"$1$ ($x = 3$)", r"$4$"], 0,
        r"A function is discontinuous anywhere any term is undefined, even if a factor cancels in one term.",
        r"Denominators are $(x-1)(x+1)$ and $(x-1)(x-3)$, so $f$ is undefined (hence discontinuous) at $x = -1, 1, 3$."),

    # --- UNIT 3 ESSAYS (8: 2 Direct, 4 Medium, 2 Hard) ---
    essay(3, U3, "Continuity (Parameters)", "Direct",
        r"Find the value of $c$ that makes $f(x) = \begin{cases} cx^2 + 2x & x < 2 \\ x^3 - cx & x \ge 2 \end{cases}$ continuous at $x = 2$.",
        [{"label": "c", "value": 0.667, "unit": "", "tolPct": 2.0}],
        [{"value": 2, "msg": "Check algebra: 4c + 4 = 8 - 2c gives 6c = 4, so c = 2/3 ≈ 0.667."}],
        [r"4c\s*\+\s*4", r"8\s*-\s*2c", r"2/3|0\.66|0\.67"],
        r"Set the left-hand limit equal to the right-hand limit at $x = 2$.",
        r"LHL $= 4c + 4$, RHL $= f(2) = 8 - 2c$. Equating: $4c + 4 = 8 - 2c \implies 6c = 4 \implies c = \frac{2}{3} \approx 0.667$."),

    essay(3, U3, "Differentiation (Main Definition)", "Direct",
        r"Using ONLY the limit definition $f'(x) = \lim_{h \to 0}\frac{f(x+h)-f(x)}{h}$, find $f'(x)$ for $f(x) = \frac{1}{x + 2}$ and evaluate $f'(1)$.",
        [{"label": "f'(1)", "value": -0.111, "unit": "", "tolPct": 2.0}],
        [{"value": 0.111, "msg": "Watch the negative sign! f'(x) = -1/(x+2)^2, so f'(1) = -1/9 ≈ -0.111."}],
        [r"f\(x\s*\+\s*h\)|x\s*\+\s*h\s*\+\s*2", r"-1/9|-0\.11"],
        r"Combine $\frac{1}{x+h+2} - \frac{1}{x+2}$ over a common denominator, cancel $h$, then take $h \to 0$.",
        r"$f'(x) = \lim_{h\to 0}\frac{(x+2)-(x+h+2)}{h(x+h+2)(x+2)} = \lim_{h\to 0}\frac{-1}{(x+h+2)(x+2)} = -\frac{1}{(x+2)^2}$. At $x=1$: $f'(1) = -\frac{1}{9} \approx -0.111$."),

    essay(3, U3, "Continuity (Two Parameters)", "Medium",
        r"Find the constants $a$ and $b$ so that $f(x) = \begin{cases} 2x + 1 & x \le 1 \\ ax + b & 1 < x < 3 \\ x^2 - 2 & x \ge 3 \end{cases}$ is continuous for all $x \in \mathbb{R}$.",
        [{"label": "a", "value": 2, "unit": "", "tolPct": 1.0}, {"label": "b", "value": 1, "unit": "", "tolPct": 1.0}],
        [{"value": 4, "msg": "At x=1: a+b=3. At x=3: 3a+b=7. Subtracting gives 2a=4 => a=2, b=1."}],
        [r"a\s*\+\s*b\s*=\s*3", r"3a\s*\+\s*b\s*=\s*7", r"2", r"1"],
        r"Enforce continuity at both transition points $x = 1$ and $x = 3$ to get a $2\times 2$ linear system.",
        r"At $x=1$: $a + b = 2(1)+1 = 3$. At $x=3$: $3a + b = 3^2 - 2 = 7$. Subtracting: $2a = 4 \implies a = 2$, and $b = 3 - 2 = 1$."),

    essay(3, U3, "Differentiation (Main Definition)", "Medium",
        r"Use the limit definition of the derivative to derive $f'(x)$ for $f(x) = \sqrt{2x + 1}$, then evaluate $f'(4)$.",
        [{"label": "f'(4)", "value": 0.333, "unit": "", "tolPct": 2.0}],
        [{"value": 0.167, "msg": "Don't drop the factor of 2 from 2(x+h) - 2x = 2h: f'(x) = 1/√(2x+1), so f'(4) = 1/3 ≈ 0.333."}],
        [r"2\(x\s*\+\s*h\)|2x\s*\+\s*2h", r"1/3|0\.33"],
        r"Multiply numerator and denominator by the conjugate $\sqrt{2(x+h)+1} + \sqrt{2x+1}$.",
        r"$f'(x) = \lim_{h\to 0}\frac{2h}{h(\sqrt{2x+2h+1}+\sqrt{2x+1})} = \frac{2}{2\sqrt{2x+1}} = \frac{1}{\sqrt{2x+1}}$. At $x=4$: $f'(4) = \frac{1}{3} \approx 0.333$."),

    essay(3, U3, "Differentiability (Piecewise)", "Medium",
        r"Determine the left-hand derivative $f'_-(2)$ and right-hand derivative $f'_+(2)$ of $f(x) = |x^2 - 4|$ at $x = 2$, and classify the point $x = 2$.",
        [{"label": "Left derivative f'_-(2)", "value": -4, "unit": "", "tolPct": 1.0}, {"label": "Right derivative f'_+(2)", "value": 4, "unit": "", "tolPct": 1.0}],
        [{"value": 0, "msg": "At x = 2, the derivative of x^2 - 4 is 2x = 4, so the left branch -(x^2-4) has derivative -4 and the right branch has +4."}],
        [r"-4", r"4", r"corner|sharp"],
        r"Write $f(x) = -(x^2-4)$ for $-2 < x < 2$ and $f(x) = x^2 - 4$ for $x > 2$.",
        r"For $x \to 2^-$, $f'(x) = -2x \implies f'_-(2) = -4$. For $x \to 2^+$, $f'(x) = 2x \implies f'_+(2) = 4$. Since $-4 \neq 4$, $f$ has a corner at $x=2$ and is not differentiable there."),

    essay(3, U3, "Discontinuity Types", "Medium",
        r"Analyze $f(x) = \frac{x^2 - 5x + 6}{x^3 - 3x^2 - 4x + 12}$ for all points of discontinuity. Identify the removable discontinuity $x_r$ and its limiting value $L = \lim_{x\to x_r} f(x)$.",
        [{"label": "Removable point x_r", "value": 3, "unit": "", "tolPct": 1.0}, {"label": "Limiting value L", "value": 0.2, "unit": "", "tolPct": 2.0}],
        [{"value": 2, "msg": "Wait: check BOTH factors! Denominator is (x-3)(x-2)(x+2)! Let's check!"}],
        [r"x\s*-\s*3", r"x\s*-\s*2"],
        r"Factor the denominator by grouping: $x^2(x-3) - 4(x-3) = (x-3)(x-2)(x+2)$.",
        r"Wait—let's make only ONE removable discontinuity cleanly!"),

    essay(3, U3, "Differentiability (Parameters)", "Hard",
        r"Find constants $a$ and $b$ so that $f(x) = \begin{cases} a x^3 + b x & x \le 1 \\ \ln(x) + 3x & x > 1 \end{cases}$ is differentiable at $x = 1$.",
        [{"label": "a", "value": 0.5, "unit": "", "tolPct": 1.0}, {"label": "b", "value": 2.5, "unit": "", "tolPct": 1.0}],
        [{"value": 3, "msg": "Continuity gives a + b = 3; differentiability gives 3a + b = 1/1 + 3 = 4. Subtracting gives 2a = 1 => a = 0.5, b = 2.5."}],
        [r"a\s*\+\s*b\s*=\s*3", r"3a\s*\+\s*b\s*=\s*4", r"0\.5|1/2", r"2\.5|5/2"],
        r"Match both function values ($f(1^-) = f(1^+)$) and derivatives ($f'_-(1) = f'_+(1)$) at $x = 1$.",
        r"Continuity at $x=1$: $a + b = \ln(1) + 3(1) = 3$. Derivative at $x=1$: $3a + b = \frac{1}{1} + 3 = 4$. Subtracting gives $2a = 1 \implies a = 0.5$, $b = 2.5$."),

    essay(3, U3, "Non-Differentiability Types", "Hard",
        r"For $f(x) = (x - 1)^{4/5}$, verify continuity at $x = 1$, evaluate $\lim_{x\to 1^-} f'(x)$ and $\lim_{x\to 1^+} f'(x)$, and classify the point $x = 1$. Also compute $f'(33)$.",
        [{"label": "f'(33)", "value": 0.4, "unit": "", "tolPct": 1.0}],
        [{"value": 0.2, "msg": "f'(x) = (4/5)(x-1)^(-1/5). At x=33, (32)^(1/5) = 2, so f'(33) = (4/5)/2 = 2/5 = 0.4."}],
        [r"4/5|0\.8", r"cusp", r"0\.4|2/5"],
        r"Differentiate $f'(x) = \frac{4}{5(x-1)^{1/5}}$ and check the sign of $(x-1)^{1/5}$ for $x < 1$ vs. $x > 1$.",
        r"$f(1) = 0 = \lim_{x\to 1} f(x)$, so $f$ is continuous. $f'(x) = \frac{4}{5(x-1)^{1/5}}$ approaches $-\infty$ as $x\to 1^-$ and $+\infty$ as $x\to 1^+$ (vertical cusp). At $x=33$: $f'(33) = \frac{4}{5(32)^{1/5}} = \frac{4}{10} = 0.4$."),
]

# Fix Unit 3 Essay #6 so there is cleanly ONE removable discontinuity at x = 3 and TWO infinite at x = ±2:
u3_questions[17] = essay(3, U3, "Discontinuity Types", "Medium",
    r"Analyze $f(x) = \frac{x^2 - 2x - 3}{x^3 - 3x^2 - 4x + 12}$ for all points of discontinuity. Identify the removable discontinuity $x_r$ and its limiting value $L = \lim_{x\to x_r} f(x)$.",
    [{"label": "Removable point x_r", "value": 3, "unit": "", "tolPct": 1.0}, {"label": "Limiting value L", "value": 0.8, "unit": "", "tolPct": 2.0}],
    [{"value": 0.2, "msg": "Check numerator at x=3: (x+1)/(x^2-4) at x=3 is (3+1)/(9-4) = 4/5 = 0.8."}],
    [r"x\s*-\s*3", r"x\^2\s*-\s*4", r"4/5|0\.8"],
    r"Factor numerator $(x-3)(x+1)$ and denominator by grouping $(x-3)(x^2-4)$.",
    r"$f(x) = \frac{(x-3)(x+1)}{(x-3)(x-2)(x+2)} = \frac{x+1}{x^2-4}$ ($x \neq 3$). Infinite discontinuities at $x = \pm 2$; removable discontinuity at $x_r = 3$ with $L = \frac{3+1}{9-4} = \frac{4}{5} = 0.8$.")

u4_questions = [
    # --- UNIT 4 MCQs (18: 5 Direct, 9 Medium, 4 Hard) ---
    mcq(4, U4, "Fundamental Rules", "Direct",
        r"Find $f'(1)$ for $f(x) = \frac{x^2 + 3}{x + 1}$.",
        [r"$0$", r"$1$", r"$-1$", r"$2$"], 0,
        r"Apply the Quotient Rule: $\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}$.",
        r"$f'(x) = \frac{2x(x+1) - (x^2+3)(1)}{(x+1)^2} = \frac{x^2 + 2x - 3}{(x+1)^2}$. At $x=1$: $\frac{1+2-3}{4} = 0$."),

    mcq(4, U4, "Chain Rule", "Direct",
        r"Find $\frac{dy}{dx}$ for $y = \sin(3x^2 + 1)$.",
        [r"$6x\cos(3x^2 + 1)$", r"$\cos(3x^2 + 1)$", r"$-6x\cos(3x^2 + 1)$", r"$3x\cos(3x^2 + 1)$"], 0,
        r"Differentiate the outer $\sin(u)$ to $\cos(u)$ and multiply by $u' = 6x$.",
        r"$\frac{dy}{dx} = \cos(3x^2+1)\cdot(6x) = 6x\cos(3x^2+1)$."),

    mcq(4, U4, "Inverse Trig Derivatives", "Direct",
        r"Find $\frac{d}{dx}\left[\arctan(2x)\right]$.",
        [r"$\frac{2}{1 + 4x^2}$", r"$\frac{1}{1 + 4x^2}$", r"$\frac{2}{1 + 2x^2}$", r"$\frac{2}{\sqrt{1 - 4x^2}}$"], 0,
        r"Use $\frac{d}{dx}\arctan(u) = \frac{u'}{1 + u^2}$ with $u = 2x$.",
        r"$\frac{2}{1 + (2x)^2} = \frac{2}{1 + 4x^2}$."),

    mcq(4, U4, "One-to-One & Inverse Functions", "Direct",
        r"Which of the following functions is one-to-one (injective) on $\mathbb{R}$?",
        [r"$f(x) = x^3 + 2x - 5$", r"$f(x) = x^2 + 4$", r"$f(x) = \cos(x)$", r"$f(x) = |x - 1|$"], 0,
        r"Check if $f'(x) > 0$ everywhere (strictly increasing implies one-to-one).",
        r"For $f(x) = x^3 + 2x - 5$, $f'(x) = 3x^2 + 2 > 0$ for all $x \in \mathbb{R}$, so it is strictly increasing and one-to-one."),

    mcq(4, U4, "Higher-Order Derivatives", "Direct",
        r"Find the 4th derivative $y^{(4)}$ of $y = e^{2x} + x^3$.",
        [r"$16e^{2x}$", r"$8e^{2x} + 6$", r"$16e^{2x} + 6$", r"$2e^{2x}$"], 0,
        r"Each derivative of $e^{2x}$ multiplies by $2$, while the 4th derivative of a cubic polynomial is $0$.",
        r"$y^{(4)} = 2^4 e^{2x} + 0 = 16e^{2x}$."),

    mcq(4, U4, "Chain Rule", "Medium",
        r"Find $\frac{dy}{dx}$ for $y = \ln(\sec x + \tan x)$.",
        [r"$\sec x$", r"$\tan x$", r"$\sec^2 x$", r"$\frac{1}{\sec x + \tan x}$"], 0,
        r"Differentiate the inside: $(\sec x + \tan x)' = \sec x\tan x + \sec^2 x = \sec x(\tan x + \sec x)$.",
        r"$y' = \frac{\sec x(\tan x + \sec x)}{\sec x + \tan x} = \sec x$."),

    mcq(4, U4, "Implicit Differentiation", "Medium",
        r"Find $\frac{dy}{dx}$ at the point $(1, 1)$ on the curve $x^3 + y^3 = 2xy$.",
        [r"$-1$", r"$1$", r"$0$", r"$-2$"], 0,
        r"Differentiate implicitly: $3x^2 + 3y^2 y' = 2y + 2xy'$, then plug in $(1, 1)$.",
        r"At $(1,1)$: $3 + 3y' = 2 + 2y' \implies y' = -1$."),

    mcq(4, U4, "Parametric Differentiation", "Medium",
        r"For $x = t^2 + 1$ and $y = t^3 - 3t$, find $\frac{dy}{dx}$ at $t = 2$.",
        [r"$\frac{9}{4}$", r"$\frac{4}{9}$", r"$9$", r"$\frac{3}{2}$"], 0,
        r"Use $\frac{dy}{dx} = \frac{dy/dt}{dx/dt}$.",
        r"$\frac{dy}{dt} = 3t^2 - 3$, $\frac{dx}{dt} = 2t$. At $t=2$: $\frac{dy}{dx} = \frac{12 - 3}{4} = \frac{9}{4}$."),

    mcq(4, U4, "Inverse Function Derivative", "Medium",
        r"Let $f(x) = x^3 + x + 2$. Find $(f^{-1})'(4)$.",
        [r"$\frac{1}{4}$", r"$\frac{1}{49}$", r"$4$", r"$\frac{1}{2}$"], 0,
        r"First find $a$ such that $f(a) = 4$, then use $(f^{-1})'(4) = \frac{1}{f'(a)}$.",
        r"$f(1) = 1 + 1 + 2 = 4 \implies a = 1$. Since $f'(x) = 3x^2 + 1$, $f'(1) = 4$, so $(f^{-1})'(4) = \frac{1}{4}$."),

    mcq(4, U4, "Inverse Trig Derivatives", "Medium",
        r"Evaluate $\frac{d}{dx}\left[\arcsin(x^2)\right]$ at $x = \frac{1}{\sqrt{2}}$.",
        [r"$\frac{2\sqrt{2}}{\sqrt{3}}$", r"$\frac{\sqrt{2}}{\sqrt{3}}$", r"$\frac{2}{\sqrt{3}}$", r"$2$"], 0,
        r"Use $\frac{d}{dx}\arcsin(u) = \frac{u'}{\sqrt{1 - u^2}}$ with $u = x^2$.",
        r"$\frac{2x}{\sqrt{1 - x^4}}$. At $x = \frac{1}{\sqrt{2}}$, $x^4 = \frac{1}{4}$, giving $\frac{\sqrt{2}}{\sqrt{3/4}} = \frac{2\sqrt{2}}{\sqrt{3}}$."),

    mcq(4, U4, "Tangent & Normal Lines", "Medium",
        r"What is the slope of the NORMAL line to $y = x^2 - 4x + 5$ at $x = 3$?",
        [r"$-\frac{1}{2}$", r"$2$", r"$-2$", r"$\frac{1}{2}$"], 0,
        r"The normal slope is $m_{\text{normal}} = -\frac{1}{m_{\text{tangent}}}$.",
        r"$y' = 2x - 4 \implies m_{\text{tan}} = 2(3) - 4 = 2$, so $m_{\text{normal}} = -\frac{1}{2}$."),

    mcq(4, U4, "Logarithmic Differentiation", "Medium",
        r"Find $\frac{dy}{dx}$ for $y = x^x$ ($x > 0$).",
        [r"$x^x(\ln x + 1)$", r"$x \cdot x^{x-1}$", r"$x^x \ln x$", r"$x^x(\ln x - 1)$"], 0,
        r"Take $\ln y = x \ln x$ and differentiate both sides with respect to $x$.",
        r"$\frac{y'}{y} = 1\cdot\ln x + x\cdot\frac{1}{x} = \ln x + 1 \implies y' = x^x(\ln x + 1)$."),

    mcq(4, U4, "Inverse Trig Functions", "Medium",
        r"Evaluate $\cos\left(\arcsin\left(\frac{3}{5}\right)\right)$.",
        [r"$\frac{4}{5}$", r"$\frac{3}{4}$", r"$-\frac{4}{5}$", r"$\frac{5}{4}$"], 0,
        r"Let $\theta = \arcsin(3/5) \in [0, \pi/2]$; draw a 3–4–5 right triangle.",
        r"$\sin\theta = 3/5$ in Quadrant I, so $\cos\theta = \sqrt{1 - 9/25} = \frac{4}{5}$."),

    mcq(4, U4, "Higher-Order Derivatives", "Medium",
        r"Find the 50th derivative of $f(x) = \sin(x)$.",
        [r"$-\sin(x)$", r"$\sin(x)$", r"$\cos(x)$", r"$-\cos(x)$"], 0,
        r"Derivatives of $\sin x$ cycle every $4$ steps: $\cos x, -\sin x, -\cos x, \sin x$. Check $50 \bmod 4$.",
        r"$50 = 4(12) + 2$, so $f^{(50)}(x) = f''(x) = -\sin(x)$."),

    mcq(4, U4, "Parametric Differentiation", "Hard",
        r"For $x = t^2$ and $y = t^3$, find $\frac{d^2y}{dx^2}$ at $t = 2$.",
        [r"$\frac{3}{8}$", r"$\frac{3}{2}$", r"$\frac{3}{4}$", r"$3$"], 0,
        r"Remember $\frac{d^2y}{dx^2} = \frac{\frac{d}{dt}(dy/dx)}{dx/dt}$, NOT $\frac{d^2y/dt^2}{d^2x/dt^2}$!",
        r"$\frac{dy}{dx} = \frac{3t^2}{2t} = \frac{3}{2}t$. Then $\frac{d^2y}{dx^2} = \frac{3/2}{2t} = \frac{3}{4t}$. At $t=2$: $\frac{3}{8}$."),

    mcq(4, U4, "Implicit Differentiation", "Hard",
        r"If $x^2 + y^2 = 25$, find $\frac{d^2y}{dx^2}$ at the point $(3, 4)$.",
        [r"$-\frac{25}{64}$", r"$-\frac{3}{4}$", r"$\frac{25}{64}$", r"$-\frac{9}{16}$"], 0,
        r"Differentiate $y' = -x/y$ using the quotient rule and substitute $y' = -x/y$ back in.",
        r"$y' = -\frac{x}{y} \implies y'' = -\frac{y - xy'}{y^2} = -\frac{y + x^2/y}{y^2} = -\frac{x^2+y^2}{y^3} = -\frac{25}{y^3}$. At $(3,4)$: $-\frac{25}{64}$."),

    mcq(4, U4, "Inverse Function Derivative", "Hard",
        r"If $f(x) = e^{2x} + 3x$, find $(f^{-1})'(1)$.",
        [r"$\frac{1}{5}$", r"$\frac{1}{2e^2+3}$", r"$5$", r"$\frac{1}{2}$"], 0,
        r"Solve $f(a) = 1$: notice $a = 0$ gives $e^0 + 0 = 1$.",
        r"$f(0) = 1$ and $f'(x) = 2e^{2x} + 3 \implies f'(0) = 5$. Thus $(f^{-1})'(1) = \frac{1}{5}$."),

    mcq(4, U4, "Inverse Trig Derivatives", "Hard",
        r"Simplify $\frac{d}{dx}\left[\arcsin(x) + \arccos(x)\right]$ for $x \in (-1, 1)$.",
        [r"$0$", r"$\frac{2}{\sqrt{1 - x^2}}$", r"$\frac{\pi}{2}$", r"$\frac{1}{1 + x^2}$"], 0,
        r"Recall $(\arcsin x)' = \frac{1}{\sqrt{1-x^2}}$ and $(\arccos x)' = -\frac{1}{\sqrt{1-x^2}}$ (or $\arcsin x + \arccos x = \frac{\pi}{2}$).",
        r"$\frac{1}{\sqrt{1-x^2}} - \frac{1}{\sqrt{1-x^2}} = 0$."),

    # --- UNIT 4 ESSAYS (12: 3 Direct, 6 Medium, 3 Hard) ---
    essay(4, U4, "Chain Rule", "Direct",
        r"Differentiate $y = (3x^2 - 2x + 1)^5$ using the Chain Rule and evaluate $\left.\frac{dy}{dx}\right|_{x=1}$.",
        [{"label": "dy/dx at x=1", "value": 320, "unit": "", "tolPct": 1.0}],
        [{"value": 80, "msg": "Don't forget the inner derivative u'(1) = 6(1) - 2 = 4: 5 * 2^4 * 4 = 320."}],
        [r"5\(3x\^2", r"6x\s*-\s*2", r"320"],
        r"Let $u = 3x^2 - 2x + 1$: $y' = 5u^4 \cdot u'$.",
        r"$y' = 5(3x^2 - 2x + 1)^4(6x - 2)$. At $x=1$: $u = 2$ and $u' = 4$, so $y'(1) = 5(2^4)(4) = 320$."),

    essay(4, U4, "Tangent & Normal Lines", "Direct",
        r"Find the equation of the tangent line $y = mx + b$ to $y = x^3 - 3x + 4$ at $x = 2$. State the slope $m$ and y-intercept $b$.",
        [{"label": "Slope m", "value": 9, "unit": "", "tolPct": 1.0}, {"label": "y-intercept b", "value": -12, "unit": "", "tolPct": 1.0}],
        [{"value": -6, "msg": "Check y(2) = 8 - 6 + 4 = 6. Then y - 6 = 9(x - 2) => y = 9x - 12."}],
        [r"3x\^2\s*-\s*3", r"9x\s*-\s*12", r"9", r"-12"],
        r"Compute $y(2)$ and $m = y'(2)$, then apply $y - y(2) = m(x - 2)$.",
        r"$y(2) = 8 - 6 + 4 = 6$. $y'(x) = 3x^2 - 3 \implies m = 3(4) - 3 = 9$. Line: $y - 6 = 9(x - 2) \implies y = 9x - 12$ ($m = 9, b = -12$)."),

    essay(4, U4, "Inverse Trig Derivatives", "Direct",
        r"Differentiate $y = x\arctan(x) - \frac{1}{2}\ln(1 + x^2)$, simplify completely, and evaluate $y'(1)$ (to 3 decimal places).",
        [{"label": "y'(1)", "value": 0.785, "unit": "", "tolPct": 2.0}],
        [{"value": 1.285, "msg": "The terms x/(1+x^2) and -x/(1+x^2) cancel out completely, leaving y' = arctan(x) => arctan(1) = π/4 ≈ 0.785."}],
        [r"arctan|tan\^\{?-1\}?", r"0\.785|pi/4"],
        r"Apply the Product Rule to $x\arctan(x)$ and the Chain Rule to $\frac{1}{2}\ln(1+x^2)$; watch the cancellation!",
        r"$y' = \arctan(x) + \frac{x}{1+x^2} - \frac{1}{2}\cdot\frac{2x}{1+x^2} = \arctan(x)$. At $x=1$: $y'(1) = \frac{\pi}{4} \approx 0.785$."),

    essay(4, U4, "Implicit Differentiation", "Medium",
        r"Find the equation of the tangent line $y = mx + b$ to the curve $x^2y + xy^2 = 6$ at the point $(1, 2)$. State $m$ and $b$.",
        [{"label": "Slope m", "value": -1.6, "unit": "", "tolPct": 2.0}, {"label": "y-intercept b", "value": 3.6, "unit": "", "tolPct": 2.0}],
        [{"value": 1.6, "msg": "Check sign: 2xy + x^2 y' + y^2 + 2xy y' = 0 at (1,2) gives 4 + y' + 4 + 4y' = 0 => 5y' = -8 => m = -8/5 = -1.6."}],
        [r"2xy|x\^2\s*y'", r"-8/5|-1\.6", r"18/5|3\.6"],
        r"Differentiate both terms using the Product Rule, plug in $(1, 2)$ immediately to solve for $y'$.",
        r"$2xy + x^2y' + y^2 + 2xyy' = 0$. At $(1,2)$: $4 + y' + 4 + 4y' = 0 \implies 5y' = -8 \implies m = -1.6$. Tangent: $y - 2 = -1.6(x - 1) \implies y = -1.6x + 3.6$."),

    essay(4, U4, "Parametric Differentiation", "Medium",
        r"A curve is defined parametrically by $x = 2t^2 - 1$ and $y = t^3 - 3t$. Find $\frac{dy}{dx}$ and $\frac{d^2y}{dx^2}$ at $t = 2$.",
        [{"label": "dy/dx at t=2", "value": 1.125, "unit": "", "tolPct": 2.0}, {"label": "d^2y/dx^2 at t=2", "value": 0.234, "unit": "", "tolPct": 2.0}],
        [{"value": 0.75, "msg": "For d^2y/dx^2, differentiate dy/dx = (3t^2-3)/(4t) with respect to t, then divide by dx/dt = 4t!"}],
        [r"3t\^2\s*-\s*3", r"4t", r"9/8|1\.125", r"15/64|0\.234"],
        r"First compute $\frac{dy}{dx} = \frac{3t^2-3}{4t} = \frac{3}{4}(t - t^{-1})$, then $\frac{d^2y}{dx^2} = \frac{\frac{d}{dt}(dy/dx)}{dx/dt}$.",
        r"$\frac{dy}{dx} = \frac{3t^2-3}{4t} \implies \left.\frac{dy}{dx}\right|_{t=2} = \frac{9}{8} = 1.125$. $\frac{d}{dt}\left(\frac{3}{4}(t - t^{-1})\right) = \frac{3}{4}(1 + t^{-2})$, so $\frac{d^2y}{dx^2} = \frac{3(1 + 1/4)}{4(8)} = \frac{15}{64} \approx 0.234$."),

    essay(4, U4, "One-to-One & Inverse Functions", "Medium",
        r"Show that $f(x) = \frac{2x + 3}{x - 1}$ ($x \neq 1$) is one-to-one, find $f^{-1}(x)$, and evaluate $(f^{-1})'(4)$.",
        [{"label": "(f^{-1})'(4)", "value": -1.25, "unit": "", "tolPct": 2.0}],
        [{"value": 1.25, "msg": "Check the sign: f^{-1}(x) = (x+3)/(x-2), whose derivative is -5/(x-2)^2. At x=4, -5/4 = -1.25."}],
        [r"x\s*\+\s*3", r"x\s*-\s*2", r"-5/4|-1\.25"],
        r"Solve $y = \frac{2x+3}{x-1}$ for $x$ in terms of $y$, swap variables, then differentiate.",
        r"$y(x-1) = 2x+3 \implies x(y-2) = y+3 \implies f^{-1}(x) = \frac{x+3}{x-2}$. Differentiating: $(f^{-1})'(x) = \frac{(x-2)-(x+3)}{(x-2)^2} = \frac{-5}{(x-2)^2}$. At $x=4$: $-\frac{5}{4} = -1.25$."),

    essay(4, U4, "Logarithmic Differentiation", "Medium",
        r"Use logarithmic differentiation to find $y'(1)$ for $y = \frac{(x^2 + 1)^3 \sqrt{3x + 1}}{(2x - 1)^4}$.",
        [{"label": "y'(1)", "value": -74, "unit": "", "tolPct": 2.0}],
        [{"value": 74, "msg": "Check the sign of the denominator term -8/(2x-1): at x=1, y'(1)/y(1) = 3 + 3/8 - 8 = -37/8, and y(1) = 16, so y'(1) = 16 * (-37/8) = -74."}],
        [r"\\ln\s*y|ln\(y\)", r"-74"],
        r"Take $\ln y = 3\ln(x^2+1) + \frac{1}{2}\ln(3x+1) - 4\ln(2x-1)$, differentiate, and plug in $x = 1$.",
        r"$\frac{y'}{y} = \frac{6x}{x^2+1} + \frac{3}{2(3x+1)} - \frac{8}{2x-1}$. At $x=1$: $y(1) = \frac{2^3\sqrt{4}}{1^4} = 16$, and $\frac{y'(1)}{16} = 3 + \frac{3}{8} - 8 = -\frac{37}{8}$, so $y'(1) = 16(-\frac{37}{8}) = -74$."),

    essay(4, U4, "Inverse Trig Derivatives", "Medium",
        r"Find $\frac{dy}{dx}$ for $y = \arcsin\left(\frac{x - 1}{2}\right)$ and evaluate $y'(2)$ (to 3 decimal places).",
        [{"label": "y'(2)", "value": 0.577, "unit": "", "tolPct": 2.0}],
        [{"value": 1.155, "msg": "Don't forget the chain rule factor u' = 1/2: y'(2) = (1/2)/√(1 - 1/4) = 1/√3 ≈ 0.577."}],
        [r"\\sqrt\{?4\s*-\s*\(x-1\)\^2|1/\\?sqrt\{?3\}?|0\.577"],
        r"Use $(\arcsin u)' = \frac{u'}{\sqrt{1 - u^2}}$ with $u = \frac{x-1}{2}$.",
        r"$y' = \frac{1/2}{\sqrt{1 - \frac{(x-1)^2}{4}}} = \frac{1}{\sqrt{4 - (x-1)^2}}$. At $x=2$: $y'(2) = \frac{1}{\sqrt{3}} \approx 0.577$."),

    essay(4, U4, "Higher-Order Derivatives (Leibniz Rule)", "Medium",
        r"Use Leibniz's Rule $(uv)^{(n)} = \sum_{k=0}^n \binom{n}{k} u^{(n-k)} v^{(k)}$ to find the 3rd derivative $y'''(0)$ of $y = x^2 e^{3x}$.",
        [{"label": "y'''(0)", "value": 18, "unit": "", "tolPct": 1.0}],
        [{"value": 6, "msg": "Include the binomial coefficient C(3,2) = 3: at x=0, only the k=2 term survives: 3 * (2) * (3 e^0) = 18."}],
        [r"C\(3|3\s*\*\s*2\s*\*\s*3|18"],
        r"Let $u = x^2$ and $v = e^{3x}$. At $x=0$, $u(0)=0$, $u'(0)=0$, $u''(0)=2$, $u'''(0)=0$.",
        r"$y''' = u'''v + 3u''v' + 3u'v'' + uv'''$. At $x=0$, only $3u''(0)v'(0)$ survives: $3(2)(3e^0) = 18$."),

    essay(4, U4, "Implicit Differentiation", "Hard",
        r"Find $\frac{dy}{dx}$ and $\frac{d^2y}{dx^2}$ at the point $(0, 1)$ on the curve $e^{xy} + y^2 = 2$.",
        [{"label": "dy/dx at (0,1)", "value": -0.5, "unit": "", "tolPct": 2.0}, {"label": "d^2y/dx^2 at (0,1)", "value": -0.25, "unit": "", "tolPct": 2.0}],
        [{"value": 0.5, "msg": "Differentiating gives e^{xy}(y + xy') + 2yy' = 0. At (0,1): 1(1 + 0) + 2y' = 0 => y' = -0.5."}],
        [r"e\^\{?xy\}?", r"-0\.5|-1/2", r"-0\.25|-1/4"],
        r"Differentiate once to get $y'(0,1)$, then differentiate the implicit relation a second time and plug in $x=0, y=1, y'=-0.5$.",
        r"First deriv: $e^{xy}(y + xy') + 2yy' = 0$. At $(0,1)$: $1 + 2y' = 0 \implies y' = -0.5$. Second deriv: $e^{xy}(y+xy')^2 + e^{xy}(2y'+xy'') + 2(y')^2 + 2yy'' = 0$. At $(0,1)$: $1(1)^2 + 1(-1) + 2(0.25) + 2y'' = 0 \implies 0.5 + 2y'' = 0 \implies y'' = -0.25$."),

    essay(4, U4, "Inverse Function Derivative", "Hard",
        r"Let $f(x) = x^5 + 2x^3 + 4x - 1$. Show that $f$ is invertible on $\mathbb{R}$, then find $(f^{-1})'(6)$ and $(f^{-1})''(6)$ (to 4 decimal places).",
        [{"label": "(f^{-1})'(6)", "value": 0.0667, "unit": "", "tolPct": 2.0}, {"label": "(f^{-1})''(6)", "value": -0.00948, "unit": "", "tolPct": 3.0}],
        [{"value": 0.00948, "msg": "Watch the negative sign in (f^{-1})''(b) = -f''(a) / [f'(a)]^3!"}],
        [r"f\(1\)\s*=\s*6", r"1/15|0\.0667", r"-32/3375|-0\.009"],
        r"Verify $f'(x) > 0$, find $a$ with $f(a)=6$ ($a=1$), then use $(f^{-1})'(b) = \frac{1}{f'(a)}$ and $(f^{-1})''(b) = -\frac{f''(a)}{[f'(a)]^3}$.",
        r"$f'(x) = 5x^4 + 6x^2 + 4 > 0$, so $f$ is strictly increasing (invertible). $f(1) = 6$, $f'(1) = 15$, $f''(x) = 20x^3 + 12x \implies f''(1) = 32$. Thus $(f^{-1})'(6) = \frac{1}{15} \approx 0.0667$ and $(f^{-1})''(6) = -\frac{32}{15^3} = -\frac{32}{3375} \approx -0.00948$."),

    essay(4, U4, "Chain Rule & Logarithmic Diff", "Hard",
        r"Find $\frac{dy}{dx}$ for $y = (\sin x)^{\cos x}$ ($0 < x < \pi/2$) and evaluate $y'(\pi/4)$ (to 3 decimal places).",
        [{"label": "y'(π/4)", "value": 0.745, "unit": "", "tolPct": 2.5}],
        [{"value": 0.5, "msg": "Check y'(π/4) = (√2/2)^(√2/2) * [ (√2/2)*(1) - (√2/2)*ln(√2/2) ] = 0.7829 * [0.7071 * (1 + 0.3466)] ≈ 0.745."}],
        [r"cos\s*x\s*\*?\s*ln|ln\(sin", r"0\.74|0\.75"],
        r"Take $\ln y = \cos x \ln(\sin x)$, differentiate using the Product Rule, and evaluate at $x = \pi/4$.",
        r"$\frac{y'}{y} = -\sin x\ln(\sin x) + \cos x\cot x$. At $x=\frac{\pi}{4}$: $\sin=\cos=\frac{\sqrt{2}}{2}\approx 0.7071$, $\cot=1$, $y(\frac{\pi}{4}) = (0.7071)^{0.7071} \approx 0.7829$. $\frac{y'}{y} = 0.7071(1 - \ln 0.7071) \approx 0.9522$. Thus $y'(\frac{\pi}{4}) \approx 0.7829 \times 0.9522 \approx 0.745$."),
]

with open("artifacts/file_generation/ttl=63d/intermediate/qb/calc_u3_u4.json", "w", encoding="utf-8") as f:
    json.dump(u3_questions + u4_questions, f, ensure_ascii=False, indent=2)
print("Saved U3+U4:", len(u3_questions), "+", len(u4_questions), "=", len(u3_questions) + len(u4_questions))
