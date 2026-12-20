import json, math

def make_q(qid, topic, diff, q, opts, ans_idx, hint, sol):
    assert len(opts) == 4 and len(set(opts)) == 4, f"Duplicate/bad opts in Q{qid}: {opts}"
    assert 0 <= ans_idx <= 3
    return {
        "id": qid,
        "chapter": 1,
        "chapterName": "Chapter 1: Dimensions & Units",
        "topic": topic,
        "difficulty": diff,
        "question": q,
        "options": opts,
        "correctIndex": ans_idx,
        "hint": hint,
        "solution": sol
    }

questions = [
    # Direct (9): Q1-Q9
    make_q(1, "Derived Dimensions", "Direct",
        r"Which physical quantity has the dimensional formula $[M L^{-1} T^{-2}]$?",
        [r"Force", r"Young's modulus", r"Linear momentum", r"Power"],
        1,
        r"Compare $[F/A]$ with $[M L T^{-2}]/[L^2]$.",
        r"Young's modulus is stress divided by dimensionless strain: $[Y] = [F]/[A] = [M L T^{-2}]/[L^2] = [M L^{-1} T^{-2}]$."
    ),
    make_q(2, "Derived Dimensions", "Direct",
        r"What is the dimensional formula of mechanical power $P = W/t$?",
        [r"$[M L^2 T^{-3}]$", r"$[M L^2 T^{-2}]$", r"$[M L T^{-3}]$", r"$[M L^{-1} T^{-3}]$"],
        0,
        r"Divide the dimensions of work $[M L^2 T^{-2}]$ by time $[T]$.",
        r"Work has dimensions $[W] = [F][d] = [M L^2 T^{-2}]$. Therefore $[P] = [W]/[T] = [M L^2 T^{-3}]$."
    ),
    make_q(3, "Unit Conversions", "Direct",
        r"Convert a volume of $8.50\text{ in}^3$ into $\text{m}^3$ given $1\text{ in} = 2.54\text{ cm}$.",
        [r"$1.39 \times 10^{-4}\text{ m}^3$", r"$2.16 \times 10^{-1}\text{ m}^3$", r"$5.48 \times 10^{-3}\text{ m}^3$", r"$1.39 \times 10^{-2}\text{ m}^3$"],
        0,
        r"Cube the linear conversion factor: $1\text{ in}^3 = (2.54 \times 10^{-2}\text{ m})^3$.",
        f"$V = 8.50 \\times (2.54 \\times 10^{{-2}}\text{{ m}})^3 = 8.50 \\times 1.6387 \\times 10^{{-5}} = {8.50*(0.0254**3):.2e}\\text{{ m}}^3$."
    ),
    make_q(4, "Unit Prefixes", "Direct",
        r"Express a bulk modulus of $2.4\text{ GPa}$ in $\text{kPa}$.",
        [r"$2.4 \times 10^3\text{ kPa}$", r"$2.4 \times 10^6\text{ kPa}$", r"$2.4 \times 10^9\text{ kPa}$", r"$2.4 \times 10^{-6}\text{ kPa}$"],
        1,
        r"Use $1\text{ GPa} = 10^9\text{ Pa}$ and $1\text{ kPa} = 10^3\text{ Pa}$.",
        r"$2.4\text{ GPa} = 2.4 \times 10^9\text{ Pa} = 2.4 \times 10^6 \times 10^3\text{ Pa} = 2.4 \times 10^6\text{ kPa}$."
    ),
    make_q(5, "Derived Dimensions", "Direct",
        r"The universal gravitational law is $F = G\frac{m_1 m_2}{r^2}$. What are the dimensions of the gravitational constant $G$?",
        [r"$[M^{-1} L^3 T^{-2}]$", r"$[M L^3 T^{-2}]$", r"$[M^{-1} L^2 T^{-2}]$", r"$[M^{-2} L^3 T^{-1}]$"],
        0,
        r"Rearrange for $G = F r^2 / (m_1 m_2)$ and substitute $[F] = [M L T^{-2}]$.",
        r"$[G] = \frac{[F][r^2]}{[m_1][m_2]} = \frac{[M L T^{-2}][L^2]}{[M^2]} = [M^{-1} L^3 T^{-2}]$."
    ),
    make_q(6, "Unit Conversions", "Direct",
        r"The density of mercury is $13.6\text{ g/cm}^3$. What is this density in SI units ($\text{kg/m}^3$)?",
        [r"$136\text{ kg/m}^3$", r"$1.36 \times 10^3\text{ kg/m}^3$", r"$1.36 \times 10^4\text{ kg/m}^3$", r"$1.36 \times 10^5\text{ kg/m}^3$"],
        2,
        r"Multiply $\text{g/cm}^3$ by $1000$ to convert to $\text{kg/m}^3$.",
        r"$1\text{ g/cm}^3 = 10^{-3}\text{ kg}/(10^{-2}\text{ m})^3 = 10^3\text{ kg/m}^3$, so $13.6\text{ g/cm}^3 = 1.36 \times 10^4\text{ kg/m}^3$."
    ),
    make_q(7, "Polynomial Constants", "Direct",
        r"The position of a particle along the $y$-axis is given by $y = a t - b t^2$, where $y$ is in meters and $t$ is in seconds. What are the dimensions of $a$ and $b$, respectively?",
        [r"$[L T^{-2}],\; [L T^{-1}]$", r"$[L T^{-1}],\; [L T^{-2}]$", r"$[L^2 T^{-1}],\; [L^3 T^{-2}]$", r"$[L T],\; [L T^2]$"],
        1,
        r"Each additive term must have the dimension of length $[L]$.",
        r"Since $[a t] = [L]$, $[a] = [L T^{-1}]$. Since $[b t^2] = [L]$, $[b] = [L T^{-2}]$."
    ),
    make_q(8, "Derived Dimensions", "Direct",
        r"Given Coulomb's law $F = K\frac{q_1 q_2}{r^2}$ where electric charge has dimension $[Q]$, find the dimensional formula of $K$.",
        [r"$[M L^2 T^{-2} Q^{-2}]$", r"$[M L^3 T^{-2} Q^{-1}]$", r"$[M L^3 T^{-2} Q^{-2}]$", r"$[M L^3 T^{-1} Q^{-2}]$"],
        2,
        r"Isolate $K = F r^2 / (q_1 q_2)$.",
        r"$[K] = \frac{[M L T^{-2}][L^2]}{[Q^2]} = [M L^3 T^{-2} Q^{-2}]$."
    ),
    make_q(9, "Unit Conversions", "Direct",
        r"A car travels at $108\text{ km/h}$. What is its speed in $\text{m/s}$?",
        [r"$25.0\text{ m/s}$", r"$30.0\text{ m/s}$", r"$36.0\text{ m/s}$", r"$38.9\text{ m/s}$"],
        1,
        r"Divide $\text{km/h}$ by $3.6$.",
        r"$v = 108 \times \frac{1000\text{ m}}{3600\text{ s}} = 30.0\text{ m/s}$."
    ),

    # Medium (10): Q10-Q19
    make_q(10, "Dimensional Homogeneity", "Medium",
        r"The volume of an expanding chamber is modeled by $V = A t^3 + \frac{B}{t}$, where $V$ is in $\text{m}^3$ and $t$ is in seconds. What are the dimensions of the ratio $B/A$?",
        [r"$[T^4]$", r"$[T^2]$", r"$[L^3 T^{-4}]$", r"$[T^{-4}]$"],
        0,
        r"Find $[A]$ and $[B]$ separately from $[V] = [L^3]$, then divide $[B]/[A]$.",
        r"$[A] = [V]/[T^3] = [L^3 T^{-3}]$ and $[B] = [V][T] = [L^3 T]$. Hence $[B/A] = [L^3 T]/[L^3 T^{-3}] = [T^4]$."
    ),
    make_q(11, "Dimensional Analysis (Exponents)", "Medium",
        r"The speed of sound $v$ in a medium is expressed as $v = (d / E)^x$, where $d$ is density and $E$ is the elastic modulus. What is the value of $x$?",
        [r"$1/2$", r"$-1/2$", r"$1$", r"$-1$"],
        1,
        r"Use $[d] = [M L^{-3}]$ and $[E] = [M L^{-1} T^{-2}]$.",
        r"$[d/E] = [M L^{-3}]/[M L^{-1} T^{-2}] = [L^{-2} T^2] = [v]^{-2}$. Thus $[v] = [d/E]^{-1/2}$, giving $x = -1/2$."
    ),
    make_q(12, "Van der Waals Constants", "Medium",
        r"In the van der Waals equation of state $\left(P + \frac{a}{V^2}\right)(V - b) = R T$, where $P$ is pressure and $V$ is volume, what are the dimensions of the constant $a$?",
        [r"$[M L^5 T^{-2}]$", r"$[M L^{-1} T^{-2}]$", r"$[M L^2 T^{-2}]$", r"$[M L^5 T^{-1}]$"],
        0,
        r"The term $a/V^2$ must have the same dimensions as pressure $P$.",
        r"$[a/V^2] = [P] \implies [a] = [P][V^2] = [M L^{-1} T^{-2}][L^6] = [M L^5 T^{-2}]$."
    ),
    make_q(13, "Dimensional Analysis (Exponents)", "Medium",
        r"The de Broglie wavelength $\lambda$ of a particle depends on its mass $m$, speed $v$, and Planck's constant $h$ (dimensions $[M L^2 T^{-1}]$) as $\lambda = k m^x v^y h^z$. What is the sum $x + y + z$?",
        [r"$1$", r"$0$", r"$-1$", r"$-2$"],
        2,
        r"Match exponents of $M$, $L$, and $T$ on both sides of $[L] = [M]^x [L T^{-1}]^y [M L^2 T^{-1}]^z$.",
        r"From $M$: $x+z=0$; from $T$: $-y-z=0$; from $L$: $y+2z=1$. Solving gives $z=1, y=-1, x=-1$, so $x+y+z = -1$."
    ),
    make_q(14, "Dimensional Analysis (Exponents)", "Medium",
        r"The displacement $s$ under constant acceleration $a$ for time $t$ is written as $s = k a^m t^n$, where $k$ is dimensionless. Find the ordered pair $(m, n)$.",
        [r"$(1, 1)$", r"$(1, 2)$", r"$(2, 1)$", r"$(1/2, 2)$"],
        1,
        r"Substitute $[a] = [L T^{-2}]$ and $[t] = [T]$ into $[L] = [a]^m [t]^n$.",
        r"$[L^1 T^0] = [L^m T^{n-2m}] \implies m = 1$ and $n - 2m = 0 \implies n = 2$. Thus $(m, n) = (1, 2)$."
    ),
    make_q(15, "Unit Conversions (Area/Volume)", "Medium",
        r"A rectangular engineering plate measures $12.0\text{ in} \times 8.0\text{ in}$ and is $0.50\text{ in}$ thick. What is its volume in $\text{cm}^3$? ($1\text{ in} = 2.54\text{ cm}$)",
        [r"$122\text{ cm}^3$", r"$310\text{ cm}^3$", r"$787\text{ cm}^3$", r"$1573\text{ cm}^3$"],
        2,
        r"Compute the volume in $\text{in}^3$ first, then multiply by $(2.54)^3$.",
        f"$V = 12.0 \\times 8.0 \\times 0.50 = 48.0\\text{{ in}}^3$. Converting: $48.0 \\times (2.54)^3 = {48.0*(2.54**3):.1f}\\text{{ cm}}^3 \\approx 787\\text{{ cm}}^3$."
    ),
    make_q(16, "Dimensional Analysis (Period)", "Medium",
        r"Assuming the period $T$ of a simple pendulum depends on length $L$, bob mass $m$, and gravitational acceleration $g$ as $T = k L^a m^b g^c$, find $(a, b, c)$.",
        [r"$(1/2,\; 0,\; -1/2)$", r"$(-1/2,\; 0,\; 1/2)$", r"$(1/2,\; 1/2,\; -1/2)$", r"$(1,\; 0,\; -1)$"],
        0,
        r"Equate powers of $M$, $L$, and $T$ in $[T] = [L]^a [M]^b [L T^{-2}]^c$.",
        r"$M: b=0$; $T: -2c = 1 \implies c = -1/2$; $L: a + c = 0 \implies a = 1/2$. So $(a, b, c) = (1/2, 0, -1/2)$."
    ),
    make_q(17, "Dimensionless Groups", "Medium",
        r"If $P$ is radiation pressure, $Q$ is radiation energy striking unit area per unit time (intensity), and $c$ is the speed of light, which non-zero integers $(x, y, z)$ make $P^x Q^y c^z$ dimensionless?",
        [r"$x=1,\; y=1,\; z=1$", r"$x=1,\; y=-1,\; z=1$", r"$x=-1,\; y=1,\; z=1$", r"$x=1,\; y=-1,\; z=-1$"],
        1,
        r"Note $[P] = [M L^{-1} T^{-2}]$ and $[Q] = [M L^2 T^{-2}]/([L^2][T]) = [M T^{-3}]$.",
        r"$[P^x Q^y c^z] = [M^{x+y} L^{-x+z} T^{-2x-3y-z}] = [M^0 L^0 T^0]$. Setting $x=1$ gives $y=-1$ and $z=1$."
    ),
    make_q(18, "Unit Conversions (Rates)", "Medium",
        r"A pump delivers water at a rate of $36.0\text{ L/min}$. What is this volume flow rate in $\text{cm}^3/\text{s}$?",
        [r"$60.0\text{ cm}^3/\text{s}$", r"$600\text{ cm}^3/\text{s}$", r"$2.16 \times 10^3\text{ cm}^3/\text{s}$", r"$6.00\text{ cm}^3/\text{s}$"],
        1,
        r"Recall $1\text{ L} = 1000\text{ cm}^3$ and $1\text{ min} = 60\text{ s}$.",
        r"$36.0\text{ L/min} = \frac{36.0 \times 1000\text{ cm}^3}{60\text{ s}} = 600\text{ cm}^3/\text{s}$."
    ),
    make_q(19, "Derived Dimensions (Spring & Wave)", "Medium",
        r"In Hooke's law $F = -kx$ and wave speed $v = \sqrt{T/\mu}$ (where $\mu$ is mass per unit length), what are the dimensions of the ratio $k/\mu$?",
        [r"$[L T^{-2}]$", r"$[L^{-1} T^{-2}]$", r"$[L^2 T^{-2}]$", r"$[T^{-2}]$"],
        0,
        r"Find $[k] = [F/L] = [M T^{-2}]$ and $[\mu] = [M L^{-1}]$, then divide.",
        r"$[k] = [M L T^{-2}]/[L] = [M T^{-2}]$ and $[\mu] = [M L^{-1}]$. Thus $[k/\mu] = [M T^{-2}]/[M L^{-1}] = [L T^{-2}]$."
    ),

    # Exam-Hard (6): Q20-Q25
    make_q(20, "Empirical Unit Conversion", "Exam-Hard",
        r"An empirical gas-consumption formula is $V = 1.5 t + 0.0080 t^2$, where $V$ is in millions of $\text{ft}^3$ ($10^6\text{ ft}^3$) and $t$ is in months ($1\text{ month} = 30\text{ days}$). When rewritten in $\text{ft}^3$ and seconds as $V = c_1 t_s + c_2 t_s^2$, what is the coefficient $c_1$?",
        [r"$0.579\text{ ft}^3/\text{s}$", r"$5.79 \times 10^{-7}\text{ ft}^3/\text{s}$", r"$1.74\text{ ft}^3/\text{s}$", r"$0.0193\text{ ft}^3/\text{s}$"],
        0,
        r"Convert $1.5 \times 10^6\text{ ft}^3/\text{month}$ using $1\text{ month} = 30 \times 86400\text{ s}$.",
        f"$1\\text{{ month}} = 30 \\times 24 \\times 3600 = 2.592 \\times 10^6\\text{{ s}}$. Thus $c_1 = \\frac{{1.5 \\times 10^6}}{{2.592 \\times 10^6}} = {1.5e6/2.592e6:.3f}\\text{{ ft}}^3/\\text{{s}}$."
    ),
    make_q(21, "Dimensional Analysis (Wave Power)", "Exam-Hard",
        r"The average power $P$ of a sinusoidal wave on a string depends on linear mass density $\mu$, angular frequency $\omega$, amplitude $A$, and wave speed $v$ as $P = c\,\mu^a \omega^b A^d v^e$. Given $e = 1$, find $(a, b, d)$.",
        [r"$(1,\; 2,\; 2)$", r"$(1,\; 1,\; 2)$", r"$(2,\; 2,\; 1)$", r"$(1,\; 2,\; 1)$"],
        0,
        r"Match $[M L^2 T^{-3}] = [M L^{-1}]^a [T^{-1}]^b [L]^d [L T^{-1}]^1$.",
        r"$M: a=1$. $T: -b - 1 = -3 \implies b = 2$. $L: -a + d + 1 = 2 \implies -1 + d + 1 = 2 \implies d = 2$. Thus $(a,b,d) = (1, 2, 2)$."
    ),
    make_q(22, "Unit Conversion Ratios", "Exam-Hard",
        r"In a custom system of units, the unit of mass is $2\text{ kg}$, the unit of length is $4\text{ m}$, and the unit of time is $2\text{ s}$. How many SI joules ($1\text{ J} = 1\text{ kg}\cdot\text{m}^2/\text{s}^2$) equal $1$ unit of energy in this custom system?",
        [r"$4\text{ J}$", r"$8\text{ J}$", r"$16\text{ J}$", r"$32\text{ J}$"],
        1,
        r"Substitute $M' = 2\text{ kg}$, $L' = 4\text{ m}$, $T' = 2\text{ s}$ into $[E] = [M L^2 T^{-2}]$.",
        f"$1\\text{{ custom energy unit}} = (2\\text{{ kg}})(4\\text{{ m}})^2(2\\text{{ s}})^{{-2}} = 2 \\times 16 / 4 = {2*16//4}\\text{{ J}}$."
    ),
    make_q(23, "Transcendental Arguments", "Exam-Hard",
        r"A displacement wave is described by $y(x,t) = \frac{C}{D}\sin(\alpha x^2 - \beta t^{3/2})$, where $y, x$ are in meters, $t$ is in seconds, and $[C] = [M L^2 T^{-2}]$. What are the dimensions of $\frac{\alpha}{\beta}$?",
        [r"$[L^{-2} T^{3/2}]$", r"$[L^2 T^{-3/2}]$", r"$[L^{-2} T^{-3/2}]$", r"$[L^{-1} T^{3/2}]$"],
        0,
        r"Arguments of trigonometric functions must be dimensionless: $[\alpha x^2] = 1$ and $[\beta t^{3/2}] = 1$.",
        r"$[\alpha] = [L^{-2}]$ and $[\beta] = [T^{-3/2}]$. Therefore $[\alpha/\beta] = [L^{-2}]/[T^{-3/2}] = [L^{-2} T^{3/2}]$."
    ),
    make_q(24, "Fundamental Systems", "Exam-Hard",
        r"If force $F$, velocity $v$, and time $T$ are chosen as fundamental physical quantities instead of $M, L, T$, what is the dimensional formula of density $\rho$?",
        [r"$[F v^{-4} T^{-2}]$", r"$[F v^{-3} T^{-2}]$", r"$[F v^{-4} T^{-1}]$", r"$[F v^{-2} T^{-3}]$"],
        0,
        r"Express $M = F T / v$ and $L = v T$, then substitute into $\rho = M / L^3$.",
        r"Since $F = M L T^{-2} = M v T^{-1}$, we get $[M] = [F v^{-1} T]$ and $[L] = [v T]$. Thus $[\rho] = [M L^{-3}] = [F v^{-1} T][v^{-3} T^{-3}] = [F v^{-4} T^{-2}]$."
    ),
    make_q(25, "Dimensional Ratio", "Exam-Hard",
        r"A steel wire has Young's modulus $Y$ and mass density $\rho$. If $v_{\text{sound}} = \sqrt{Y/\rho}$ and a quantity $Z$ is defined as $Z = \sqrt{Y \rho}$, what are the SI base units of $Z$?",
        [r"$\text{kg}\cdot\text{m}^{-2}\cdot\text{s}^{-1}$", r"$\text{kg}\cdot\text{m}^{-1}\cdot\text{s}^{-2}$", r"$\text{kg}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$", r"$\text{kg}^2\cdot\text{m}^{-4}\cdot\text{s}^{-2}$"],
        0,
        r"Compute $[Y\rho] = [M L^{-1} T^{-2}][M L^{-3}]$ and take the square root.",
        r"$[Y\rho] = [M^2 L^{-4} T^{-2}] \implies [Z] = [\sqrt{Y\rho}] = [M L^{-2} T^{-1}]$, which corresponds to $\text{kg}\cdot\text{m}^{-2}\cdot\text{s}^{-1}$ (acoustic impedance)."
    ),
]

assert len(questions) == 25
with open("artifacts/file_generation/ttl=63d/intermediate/qb/ch1.json", "w") as f:
    json.dump(questions, f, indent=2)
print("Ch 1 OK:", len(questions))
