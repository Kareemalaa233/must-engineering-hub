import json, math

def make_q(qid, topic, diff, q, opts, ans_idx, hint, sol):
    assert len(opts) == 4 and len(set(opts)) == 4, f"Duplicate/bad opts in Q{qid}: {opts}"
    assert 0 <= ans_idx <= 3
    return {
        "id": qid,
        "chapter": 4,
        "chapterName": "Chapter 4: Oscillatory Motion (SHM & Pendulums)",
        "topic": topic,
        "difficulty": diff,
        "question": q,
        "options": opts,
        "correctIndex": ans_idx,
        "hint": hint,
        "solution": sol
    }

g = 9.8
questions = []

# Direct (10): Q83-Q92
# Q83: Frequency of mass-spring system
f83 = (1 / (2 * math.pi)) * math.sqrt(290 / 2.0)
questions.append(make_q(83, "Spring-Mass Frequency", "Direct",
    r"A $2.0\text{ kg}$ block is attached to a horizontal spring of force constant $k = 290\text{ N/m}$ on a frictionless surface. What is its oscillation frequency?",
    [r"$0.52\text{ Hz}$", r"$1.92\text{ Hz}$", r"$3.84\text{ Hz}$", r"$12.0\text{ Hz}$"],
    1,
    r"Use $f = \frac{1}{2\pi}\sqrt{\frac{k}{m}}$.",
    f"$f = \\frac{{1}}{{2\\pi}}\\sqrt{{\\frac{{290}}{{2.0}}}} = \\frac{{12.04}}{{2\\pi}} = {f83:.2f}\\text{{ Hz}}$."
))

# Q84: Spring constant from mass and frequency
k84 = 0.015 * (2 * math.pi * 12)**2
questions.append(make_q(84, "Spring Constant", "Direct",
    r"A $15\text{ g}$ mass oscillates at $12\text{ Hz}$ on the end of an ideal spring. What is the force constant $k$ of the spring?",
    [r"$1.13\text{ N/m}$", r"$13.6\text{ N/m}$", r"$85.3\text{ N/m}$", r"$171\text{ N/m}$"],
    2,
    r"Solve $k = m \omega^2 = m (2\pi f)^2$ with $m = 0.015\text{ kg}$.",
    f"$k = (0.015)(2\\pi \\times 12)^2 = {k84:.1f}\\text{{ N/m}}$."
))

# Q85: Maximum speed from period and amplitude
v85 = (2 * math.pi / 0.40) * 12 # cm/s -> 12 mm = 1.2 cm
v85_cm = (2 * math.pi / 0.40) * 1.2
questions.append(make_q(85, "SHM Maximum Velocity", "Direct",
    r"A particle undergoing SHM has a period of $0.40\text{ s}$ and an amplitude of $12\text{ mm}$. What is its maximum speed?",
    [r"$3.0\text{ cm/s}$", r"$18.8\text{ cm/s}$", r"$37.7\text{ cm/s}$", r"$47.1\text{ cm/s}$"],
    1,
    r"Use $v_{\max} = \omega A = \frac{2\pi}{T} A$.",
    f"$v_{{\\max}} = \\frac{{2\\pi}}{{0.40\\text{{ s}}}}(1.2\\text{{ cm}}) = {v85_cm:.1f}\\text{{ cm/s}}$."
))

# Q86: Total energy ratio when amplitude doubles
questions.append(make_q(86, "SHM Energy Scaling", "Direct",
    r"If the amplitude of a simple harmonic oscillator is doubled while its mass and spring constant remain unchanged, what is the ratio of the new total mechanical energy to the original total energy, $E_{\text{new}} / E_{\text{old}}$?",
    [r"$2$", r"$4$", r"$8$", r"$1/4$"],
    1,
    r"Total mechanical energy is $E = \frac{1}{2}k A^2$.",
    r"$E \propto A^2$, so doubling $A$ multiplies $E$ by $2^2 = 4$."
))

# Q87: Phase at t = 2.0 s
questions.append(make_q(87, "SHM Phase", "Direct",
    r"A particle oscillates according to $x(t) = 5.0\sin\left(\pi t + \frac{\pi}{3}\right)$ (in SI units). What is the phase of the motion (in radians) at $t = 2.0\text{ s}$?",
    [r"$\pi/3$", r"$5\pi/3$", r"$7\pi/3$", r"$2\pi$"],
    2,
    r"The phase is the full argument of the trigonometric function: $\omega t + \phi$.",
    r"At $t = 2.0\text{ s}$, phase $= \pi(2.0) + \frac{\pi}{3} = \frac{7\pi}{3}\text{ rad}$."
))

# Q88: Maximum acceleration from equation
a88 = 5.0 * (math.pi**2)
questions.append(make_q(88, "SHM Acceleration", "Direct",
    r"An object executes SHM described by $x(t) = 5.0\cos(\pi t)$, where $x$ is in meters and $t$ is in seconds. What is the magnitude of its acceleration at $t = 1.0\text{ s}$?",
    [r"$5.0\text{ m/s}^2$", r"$15.7\text{ m/s}^2$", r"$49.3\text{ m/s}^2$", r"$0\text{ m/s}^2$"],
    2,
    r"Use $a(t) = -\omega^2 x(t)$ with $\omega = \pi\text{ rad/s}$.",
    f"$a(1.0) = -\\pi^2 (5.0)\\cos(\\pi) = +5.0\\pi^2 = {a88:.1f}\\text{{ m/s}}^2$."
))

# Q89: Mass change to double period
questions.append(make_q(89, "Period Scaling Ratio", "Direct",
    r"A $20\text{ g}$ mass on a spring oscillates with a period of $3.0\text{ s}$. What mass must replace it to increase the period to $6.0\text{ s}$?",
    [r"$10\text{ g}$", r"$40\text{ g}$", r"$80\text{ g}$", r"$160\text{ g}$"],
    2,
    r"Since $T = 2\pi\sqrt{m/k}$, $m \propto T^2$.",
    r"Doubling the period $T$ requires quadrupling the mass: $m_2 = 20 \times (6/3)^2 = 80\text{ g}$."
))

# Q90: Simple pendulum length from period
L90 = g * (4.0 / (2 * math.pi))**2
questions.append(make_q(90, "Simple Pendulum", "Direct",
    r"A simple pendulum swings back and forth once every $4.0\text{ s}$ where $g = 9.8\text{ m/s}^2$. What is the length of the pendulum?",
    [r"$1.98\text{ m}$", r"$3.97\text{ m}$", r"$6.24\text{ m}$", r"$9.80\text{ m}$"],
    1,
    r"Rearrange $T = 2\pi\sqrt{L/g}$ to solve for $L = \frac{g T^2}{4\pi^2}$.",
    f"$L = \\frac{{(9.8)(4.0)^2}}{{4\\pi^2}} = {L90:.2f}\\text{{ m}}$."
))

# Q91: Amplitude from v_max, m, k
A91 = 5.0 / math.sqrt(500 / 0.20)
questions.append(make_q(91, "SHM Amplitude", "Direct",
    r"A $0.20\text{ kg}$ block attached to a spring ($k = 500\text{ N/m}$) executes SHM with a maximum speed of $5.0\text{ m/s}$. What is the amplitude of oscillation?",
    [r"$0.050\text{ m}$", r"$0.10\text{ m}$", r"$0.20\text{ m}$", r"$0.50\text{ m}$"],
    1,
    r"Use $v_{\max} = A\sqrt{k/m}$ or $\frac{1}{2}k A^2 = \frac{1}{2}m v_{\max}^2$.",
    f"$\\omega = \\sqrt{{500/0.20}} = 50\\text{{ rad/s}}$, so $A = v_{{\\max}}/\\omega = 5.0/50 = {A91:.2f}\\text{{ m}}$."
))

# Q92: Displacement where K = U
questions.append(make_q(92, "SHM Energy Partition", "Direct",
    r"A mass-spring oscillator vibrates with amplitude $A$. At what displacement magnitude $|x|$ is its kinetic energy equal to its elastic potential energy?",
    [r"$A/4$", r"$A/2$", r"$A/\sqrt{2}$", r"$A\sqrt{3}/2$"],
    2,
    r"Set $U = \frac{1}{2}E$, i.e. $\frac{1}{2}kx^2 = \frac{1}{2}\left(\frac{1}{2}kA^2\right)$.",
    r"When $K = U$, $U = E/2 \implies \frac{1}{2}kx^2 = \frac{1}{4}kA^2 \implies |x| = A/\sqrt{2}$."
))

# Medium (12): Q93-Q104
# Q93: Vertical spring static stretch + additional pull
# m = 5.0 kg stretches 10 cm -> omega = sqrt(g/0.10) = 9.9 rad/s; pulled down 5 cm -> A = 0.05 m
om93 = math.sqrt(g / 0.10)
questions.append(make_q(93, "Vertical Spring SHM", "Medium",
    r"A $5.0\text{ kg}$ block hung from a vertical spring stretches it by $10\text{ cm}$ at equilibrium. The block is then pulled downward an additional $5.0\text{ cm}$ and released from rest at $t = 0$. Taking upward as $+y$ from equilibrium, what is $y(t)$?",
    [r"$y = -0.10\cos(9.9 t)$", r"$y = -0.05\cos(9.9 t)$", r"$y = 0.05\sin(9.9 t)$", r"$y = -0.05\cos(14.0 t)$"],
    1,
    r"At equilibrium $k/m = g/\Delta y_0$, and the amplitude is only the additional displacement from equilibrium.",
    f"$\\omega = \\sqrt{{k/m}} = \\sqrt{{g/\\Delta y_0}} = \\sqrt{{9.8/0.10}} = {om93:.1f}\\text{{ rad/s}}$. Released from $y(0) = -0.05\\text{{ m}}$ at rest gives $y(t) = -0.05\\cos(9.9t)$."
))

# Q94: Velocity at t = 1.0 s
v94 = 5.0 * math.pi * math.cos(math.pi + math.pi/3)
questions.append(make_q(94, "SHM Velocity Function", "Medium",
    r"A particle moves in SHM according to $x(t) = 5.0\sin\left(\pi t + \frac{\pi}{3}\right)$ (SI units). What is its velocity at $t = 1.0\text{ s}$?",
    [r"$+7.85\text{ m/s}$", r"$-7.85\text{ m/s}$", r"$-13.6\text{ m/s}$", r"$+13.6\text{ m/s}$"],
    1,
    r"Differentiate: $v(t) = \omega A \cos(\omega t + \phi)$.",
    f"$v(1.0) = 5.0\\pi\\cos(4\\pi/3) = 5.0\\pi(-0.5) = {v94:.2f}\\text{{ m/s}}$."
))

# Q95: Earliest time when K = U for x = 10 sin(pi t)
questions.append(make_q(95, "SHM Energy Timing", "Medium",
    r"The position of a mass on a spring is $x(t) = 10\sin(\pi t)$ (with $x$ in cm and $t$ in s). What is the earliest positive time $t$ at which its potential energy equals its kinetic energy?",
    [r"$0.125\text{ s}$", r"$0.250\text{ s}$", r"$0.500\text{ s}$", r"$0.750\text{ s}$"],
    1,
    r"Set $|\sin(\pi t)| = 1/\sqrt{2}$, so the smallest positive angle is $\pi t = \pi/4$.",
    r"$K = U \implies |x| = A/\sqrt{2} \implies \sin(\pi t) = \frac{1}{\sqrt{2}} \implies \pi t = \frac{\pi}{4} \implies t = 0.250\text{ s}$."
))

# Q96: Ratio K/U at x = A/3
# K/U = (A^2 - x^2)/x^2 = (1 - 1/9)/(1/9) = 8
questions.append(make_q(96, "SHM Energy Ratio", "Medium",
    r"A simple harmonic oscillator moves with amplitude $A$. When the oscillator is at $x = A/3$, what is the ratio of its kinetic energy to its potential energy, $K/U$?",
    [r"$3$", r"$8$", r"$9$", r"$8/9$"],
    1,
    r"Compute $K/U = \frac{A^2 - x^2}{x^2}$.",
    r"$\frac{K}{U} = \frac{\frac{1}{2}k(A^2 - x^2)}{\frac{1}{2}kx^2} = \frac{A^2 - A^2/9}{A^2/9} = 8$."
))

# Q97: Speed at x = 0.3 cm (Book 4.6)
# A = 1.0 cm, T = 0.20 s -> omega = 10*pi rad/s; v = omega * sqrt(A^2 - x^2)
v97 = (2 * math.pi / 0.20) * math.sqrt(1.0**2 - 0.3**2) # cm/s
questions.append(make_q(97, "SHM Speed vs Position", "Medium",
    r"An object oscillates in SHM with amplitude $1.00\text{ cm}$ and period $0.200\text{ s}$. What is its speed when its displacement from equilibrium is $0.300\text{ cm}$?",
    [r"$15.0\text{ cm/s}$", r"$30.0\text{ cm/s}$", r"$31.4\text{ cm/s}$", r"$9.42\text{ cm/s}$"],
    1,
    r"Use $v = \omega\sqrt{A^2 - x^2}$ with $\omega = 2\pi/T$.",
    f"$\\omega = \\frac{{2\\pi}}{{0.200}} = 31.42\\text{{ rad/s}}$. $v = 31.42\\sqrt{{1.00^2 - 0.300^2}} = 31.42(0.9539) = {v97:.1f}\\text{{ cm/s}}$."
))

# Q98: Maximum force on compressor piston (Book Ch4 Q11)
# m = 0.40 kg, total travel = 80 mm -> A = 40 mm = 0.04 m, f = 10 Hz -> F_max = m*(2*pi*f)^2*A
F98 = 0.40 * ((2 * math.pi * 10)**2) * 0.04
questions.append(make_q(98, "SHM Maximum Force", "Medium",
    r"A $400\text{ g}$ compressor piston oscillates up and down through a total stroke (peak-to-peak distance) of $80\text{ mm}$ at $10\text{ Hz}$. What is the maximum net force acting on the piston?",
    [r"$6.3\text{ N}$", r"$63.2\text{ N}$", r"$126\text{ N}$", r"$253\text{ N}$"],
    1,
    r"The amplitude is half the total stroke ($A = 40\text{ mm}$), and $F_{\max} = m\omega^2 A$.",
    f"$A = 0.040\\text{{ m}}$, $\\omega = 20\\pi\\text{{ rad/s}}$. $F_{{\\max}} = (0.40)(20\\pi)^2(0.040) = {F98:.1f}\\text{{ N}}$."
))

# Q99: Simple pendulum gravity ratio (Sheet 4-2 MCQ 1)
# T same -> L1/g1 = L2/g2 -> g2 = 9.8 * (0.970/0.993)
g99 = 9.80 * (0.970 / 0.993)
questions.append(make_q(99, "Simple Pendulum Gravity", "Medium",
    r"At a location where $g = 9.80\text{ m/s}^2$, a simple pendulum of period $2.00\text{ s}$ has length $0.993\text{ m}$. At another location, a pendulum with the same $2.00\text{ s}$ period has length $0.970\text{ m}$. What is $g$ at the second location?",
    [r"$9.57\text{ m/s}^2$", r"$10.0\text{ m/s}^2$", r"$9.35\text{ m/s}^2$", r"$9.68\text{ m/s}^2$"],
    0,
    r"For equal periods, $L_1/g_1 = L_2/g_2$.",
    f"$g_2 = g_1 \\frac{{L_2}}{{L_1}} = 9.80 \\times \\frac{{0.970}}{{0.993}} = {g99:.2f}\\text{{ m/s}}^2$."
))

# Q100: Simple pendulum max KE (Sheet 4-2 Q1)
# m = 0.060 kg, theta(t) = 0.080 cos(4.43 t + phi) -> L = g / 4.43^2 = 0.4994 m; v_max = omega*L*theta_max; K_max
L100 = g / (4.43**2)
vmax100 = 4.43 * L100 * 0.080
K100 = 0.5 * 0.060 * (vmax100**2) * 1e4 # x 10^-4 J
questions.append(make_q(100, "Simple Pendulum Energy", "Medium",
    r"A simple pendulum has a $60.0\text{ g}$ bob and oscillates with $\theta(t) = (0.0800\text{ rad})\cos[(4.43\text{ rad/s})t + \phi]$. What is its maximum kinetic energy ($g = 9.80\text{ m/s}^2$)?",
    [r"$4.70 \times 10^{-4}\text{ J}$", r"$9.40 \times 10^{-4}\text{ J}$", r"$1.88 \times 10^{-3}\text{ J}$", r"$2.35 \times 10^{-4}\text{ J}$"],
    1,
    r"Find $L = g/\omega^2$, then $v_{\max} = \omega L \theta_{\max}$ and $K_{\max} = \frac{1}{2}m v_{\max}^2$.",
    f"$L = 9.80/(4.43)^2 = 0.4994\\text{{ m}}$, $v_{{\\max}} = (4.43)(0.4994)(0.0800) = 0.1770\\text{{ m/s}}$. $K_{{\\max}} = \\frac{{1}}{{2}}(0.060)(0.1770)^2 = {K100:.2f} \\times 10^{{-4}}\\text{{ J}}$."
))

# Q101: Physical pendulum moment of inertia (Sheet 4-2 Q2)
# f = 0.450 Hz -> T = 1/0.450, m = 2.20 kg, d = 0.350 m -> I = m g d / (2 pi f)^2
I101 = (2.20 * g * 0.350) / ((2 * math.pi * 0.450)**2)
questions.append(make_q(101, "Physical Pendulum", "Medium",
    r"A planar physical pendulum of mass $2.20\text{ kg}$ oscillates at $0.450\text{ Hz}$ about a pivot located $0.350\text{ m}$ from its center of mass. What is its moment of inertia about the pivot?",
    [r"$0.472\text{ kg}\cdot\text{m}^2$", r"$0.944\text{ kg}\cdot\text{m}^2$", r"$1.89\text{ kg}\cdot\text{m}^2$", r"$0.236\text{ kg}\cdot\text{m}^2$"],
    1,
    r"Use $T = 2\pi\sqrt{\frac{I}{mgd}} \implies I = \frac{mgd}{(2\pi f)^2}$.",
    f"$I = \\frac{{(2.20)(9.80)(0.350)}}{{(2\\pi \\times 0.450)^2}} = {I101:.3f}\\text{{ kg}}\\cdot\\text{{m}}^2$."
))

# Q102: Physical pendulum uniform rod pivoted at one end
# L = 2.0 m -> T = 2*pi*sqrt(2L/(3g))
T102 = 2 * math.pi * math.sqrt(2 * 2.0 / (3 * g))
questions.append(make_q(102, "Physical Pendulum (Rod)", "Medium",
    r"A uniform thin rod of mass $1.0\text{ kg}$ and length $2.0\text{ m}$ ($I_{\text{end}} = \frac{1}{3}mL^2$) oscillates as a physical pendulum pivoted at one end. What is its period for small oscillations?",
    [r"$1.64\text{ s}$", r"$2.32\text{ s}$", r"$2.84\text{ s}$", r"$4.02\text{ s}$"],
    1,
    r"Substitute $I = \frac{1}{3}mL^2$ and $d = L/2$ into $T = 2\pi\sqrt{\frac{I}{mgd}} = 2\pi\sqrt{\frac{2L}{3g}}$.",
    f"$T = 2\\pi\\sqrt{{\\frac{{2(2.0)}}{{3(9.8)}}}} = {T102:.2f}\\text{{ s}}$."
))

# Q103: Reference circle phase constant
# R = 3.0 m, omega = 8.0 rad/s, at t=0 x = +2.0 m moving to the right (v > 0) -> phi = -cos^-1(2/3) = -0.841 rad
phi103 = -math.acos(2.0 / 3.0)
questions.append(make_q(103, "SHM & Uniform Circular Motion", "Medium",
    r"A particle rotates counterclockwise on a reference circle of radius $3.00\text{ m}$ at $\omega = 8.00\text{ rad/s}$. At $t = 0$, its $x$-projection is $+2.00\text{ m}$ and moving in the $+x$ direction. What is the phase constant $\phi$ in $x(t) = A\cos(\omega t + \phi)$?",
    [r"$+0.841\text{ rad}$", r"$-0.841\text{ rad}$", r"$+2.30\text{ rad}$", r"$-2.30\text{ rad}$"],
    1,
    r"Solve $\cos\phi = x_0/A = 2/3$ and check the sign of $v_x(0) = -\omega A\sin\phi > 0$.",
    f"$\\cos\\phi = 2/3 \\implies \\phi = \\pm 0.841\\text{{ rad}}$. Since $v_x(0) = -\\omega A\\sin\\phi > 0$, we need $\\sin\\phi < 0$, so $\\phi = {phi103:.3f}\\text{{ rad}}$."
))

# Q104: Torsion pendulum (Book 4.9)
# Solid sphere: m = 24 kg, d = 0.40 m -> r = 0.20 m, I = 2/5 m r^2; tau = 0.5 N m for 10 deg -> kappa = 0.5 / (10*pi/180); T = 2*pi*sqrt(I/kappa)
I104 = 0.4 * 24 * (0.20**2)
kap104 = 0.5 / math.radians(10)
T104 = 2 * math.pi * math.sqrt(I104 / kap104)
questions.append(make_q(104, "Torsion Pendulum", "Medium",
    r"A solid sphere of mass $24\text{ kg}$ and diameter $40\text{ cm}$ ($I = \frac{2}{5}mR^2$) hangs from a torsion wire. A torque of $0.50\text{ N}\cdot\text{m}$ twists the sphere by $10^\circ$. What is its period of torsional oscillation?",
    [r"$1.15\text{ s}$", r"$2.30\text{ s}$", r"$3.64\text{ s}$", r"$4.60\text{ s}$"],
    1,
    r"Convert $10^\circ$ to radians to get $\kappa = \tau/\theta$, then use $T = 2\pi\sqrt{I/\kappa}$.",
    f"$I = \\frac{{2}}{{5}}(24)(0.20)^2 = 0.384\\text{{ kg}}\\cdot\\text{{m}}^2$, $\\kappa = \\frac{{0.50}}{{10\\pi/180}} = 2.865\\text{{ N}}\\cdot\\text{{m/rad}}$. $T = 2\\pi\\sqrt{{0.384/2.865}} = {T104:.2f}\\text{{ s}}$."
))

# Exam-Hard (8): Q105-Q112
# Q105: Physical pendulum off-center pivot (Sheet 4-2 MCQ 5)
# Uniform rod L = 1.0 m, m = 2.0 kg, pivot d = 0.25 m from CM -> I = (1/12)mL^2 + m d^2
# omega = sqrt(m g d / I)
I105 = (1/12)*2.0*(1.0**2) + 2.0*(0.25**2)
om105 = math.sqrt(2.0 * g * 0.25 / I105)
questions.append(make_q(105, "Physical Pendulum (Parallel Axis)", "Exam-Hard",
    r"A uniform rod of length $L = 1.00\text{ m}$ and mass $2.00\text{ kg}$ ($I_{\text{CM}} = \frac{1}{12}mL^2$) is suspended from a pivot located $d = 0.25\text{ m}$ above its center of mass. What is its angular frequency $\omega$ for small oscillations?",
    [r"$2.5\text{ rad/s}$", r"$3.5\text{ rad/s}$", r"$4.1\text{ rad/s}$", r"$5.4\text{ rad/s}$"],
    2,
    r"Apply the parallel-axis theorem $I = \frac{1}{12}mL^2 + m d^2$, then $\omega = \sqrt{\frac{mgd}{I}}$.",
    f"$I = m\\left(\\frac{{1}}{{12}} + \\frac{{1}}{{16}}\\right) = \\frac{{7}}{{48}}m$. Thus $\\omega = \\sqrt{{\\frac{{g(0.25)}}{{7/48}}}} = \\sqrt{{\\frac{{12(9.8)}}{{7}}}} = {om105:.1f}\\text{{ rad/s}}$."
))

# Q106: Center of oscillation & ratio T_rod / T_simple
# Rod of length L pivoted at one end vs simple pendulum of length L: T_rod / T_simple = sqrt(2/3) = 0.816
r106 = math.sqrt(2/3)
questions.append(make_q(106, "Pendulum Period Ratio", "Exam-Hard",
    r"A uniform rod of length $L$ pivoted at one end and a simple pendulum of the same length $L$ oscillate at the same location. What is the ratio of the rod's period to the simple pendulum's period, $T_{\text{rod}} / T_{\text{simple}}$?",
    [r"$\sqrt{2/3}$", r"$\sqrt{3/2}$", r"$2/3$", r"$1/\sqrt{3}$"],
    0,
    r"Compare $T_{\text{rod}} = 2\pi\sqrt{\frac{2L}{3g}}$ with $T_{\text{simple}} = 2\pi\sqrt{\frac{L}{g}}$.",
    r"$\frac{T_{\text{rod}}}{T_{\text{simple}}} = \frac{2\pi\sqrt{2L/(3g)}}{2\pi\sqrt{L/g}} = \sqrt{\frac{2}{3}} \approx 0.816$."
))

# Q107: Mass dropped onto vertical spring (Book 4.1)
# m = 0.50 kg, h = 2.0 m above spring, max compression x = 0.10 m -> mg(h+x) = 0.5 k x^2
k107 = 2 * 0.50 * g * (2.0 + 0.10) / (0.10**2)
questions.append(make_q(107, "Spring Energy Conservation", "Exam-Hard",
    r"A $0.50\text{ kg}$ block is dropped from rest from a height of $2.0\text{ m}$ above the top of an uncompressed vertical spring. If the maximum compression of the spring is $10\text{ cm}$, what is the spring constant $k$?",
    [r"$1960\text{ N/m}$", r"$2058\text{ N/m}$", r"$1029\text{ N/m}$", r"$4116\text{ N/m}$"],
    1,
    r"Include the compression distance in the gravitational potential drop: $mg(h + x) = \frac{1}{2}kx^2$.",
    f"$k = \\frac{{2mg(h + x)}}{{x^2}} = \\frac{{2(0.50)(9.8)(2.0 + 0.10)}}{{(0.10)^2}} = {k107:.0f}\\text{{ N/m}}$."
))

# Q108: Vertical spring weight from period (Book 4.4)
# T = 0.30 s with W1 = 30 N -> k = m1 * (2*pi/T)^2; stretch for W2 = 50 N -> x2 = 50/k
m1_108 = 30 / g
k108 = m1_108 * (2 * math.pi / 0.30)**2
x108 = 50 / k108 * 100 # cm
questions.append(make_q(108, "Vertical Spring Stretch", "Exam-Hard",
    r"A vertical spring oscillates with a period of $0.30\text{ s}$ when a $30\text{ N}$ weight hangs from it. By how much will the spring stretch statically when a $50\text{ N}$ weight replaces the $30\text{ N}$ weight?",
    [r"$2.23\text{ cm}$", r"$3.72\text{ cm}$", r"$5.96\text{ cm}$", r"$7.45\text{ cm}$"],
    1,
    r"Find $k = \frac{W_1}{g}\left(\frac{2\pi}{T}\right)^2$, then compute $\Delta y_2 = W_2 / k$.",
    f"$k = \\frac{{30}}{{9.8}}\\left(\\frac{{2\\pi}}{{0.30}}\\right)^2 = 1343\\text{{ N/m}}$. Then $\\Delta y_2 = \\frac{{50}}{{1343}} = {x108:.2f}\\text{{ cm}}$."
))

# Q109: Finding amplitude and phase from x0 and v0
# omega = 4.0 rad/s, x0 = 3.0 cm, v0 = -16.0 cm/s -> A = sqrt(x0^2 + (v0/omega)^2) = sqrt(9 + 16) = 5.0 cm
questions.append(make_q(109, "SHM Initial Conditions", "Exam-Hard",
    r"A mass-spring system with angular frequency $\omega = 4.0\text{ rad/s}$ is at $x_0 = +3.0\text{ cm}$ with velocity $v_0 = -16.0\text{ cm/s}$ at $t = 0$. What is the amplitude of the oscillation?",
    [r"$4.0\text{ cm}$", r"$5.0\text{ cm}$", r"$7.0\text{ cm}$", r"$16.3\text{ cm}$"],
    1,
    r"Use the energy relation $A = \sqrt{x_0^2 + (v_0/\omega)^2}$.",
    r"$A = \sqrt{(3.0)^2 + (-16.0/4.0)^2} = \sqrt{9 + 16} = 5.0\text{ cm}$."
))

# Q110: Shortest time from x = 0 to x = A/2
# x = A sin(omega t) = A/2 -> omega t = pi/6 -> t = T/12. For T = 2.4 s -> t = 0.20 s
questions.append(make_q(110, "SHM Fractional Travel Time", "Exam-Hard",
    r"A particle executes SHM with a period of $2.40\text{ s}$. What is the shortest time required for the particle to move from the equilibrium position ($x = 0$) to half its amplitude ($x = A/2$)?",
    [r"$0.20\text{ s}$", r"$0.30\text{ s}$", r"$0.40\text{ s}$", r"$0.60\text{ s}$"],
    0,
    r"Set $x(t) = A\sin\left(\frac{2\pi t}{T}\right) = \frac{A}{2}$ and solve for the smallest positive $t$.",
    r"$\sin\left(\frac{2\pi t}{T}\right) = \frac{1}{2} \implies \frac{2\pi t}{T} = \frac{\pi}{6} \implies t = \frac{T}{12} = \frac{2.40}{12} = 0.20\text{ s}$."
))

# Q111: Cutting a spring in half (frequency ratio)
# Cutting spring in half doubles k -> f_new / f_old = sqrt(2)
questions.append(make_q(111, "Spring Constant Scaling", "Exam-Hard",
    r"An ideal spring of stiffness $k$ and mass $m$ oscillates at frequency $f_1$. The spring is cut into two equal halves, and the same mass $m$ is attached to one half. What is the ratio $f_2 / f_1$?",
    [r"$1/\sqrt{2}$", r"$\sqrt{2}$", r"$2$", r"$1/2$"],
    1,
    r"Halving the length of a uniform spring doubles its spring constant ($k_2 = 2k$).",
    r"Since $k \propto 1/L$, each half has $k_2 = 2k$. Thus $\frac{f_2}{f_1} = \sqrt{\frac{k_2}{k}} = \sqrt{2}$."
))

# Q112: Horizontal spring with constant pulling force (Book 4.11a)
# m = 1.50 kg, k = 19.6 N/m, F = 20.0 N, x = 0.300 m -> F*x = 0.5*k*x^2 + 0.5*m*v^2
v112 = math.sqrt((2 * (20.0 * 0.300 - 0.5 * 19.6 * 0.300**2)) / 1.50)
questions.append(make_q(112, "Work-Energy in Spring System", "Exam-Hard",
    r"A $1.50\text{ kg}$ block at rest on a frictionless table is attached to an unstretched horizontal spring ($k = 19.6\text{ N/m}$). A constant horizontal force of $20.0\text{ N}$ pulls the block. What is the block's speed after moving $0.300\text{ m}$?",
    [r"$1.85\text{ m/s}$", r"$2.61\text{ m/s}$", r"$2.83\text{ m/s}$", r"$3.42\text{ m/s}$"],
    1,
    r"Apply work-energy: $F x = \frac{1}{2}kx^2 + \frac{1}{2}mv^2$.",
    f"$W_F = (20.0)(0.300) = 6.00\\text{{ J}}$, $U_s = \\frac{{1}}{{2}}(19.6)(0.300)^2 = 0.882\\text{{ J}}$. $v = \\sqrt{{\\frac{{2(6.00 - 0.882)}}{{1.50}}}} = {v112:.2f}\\text{{ m/s}}$."
))

assert len(questions) == 30
with open("artifacts/file_generation/ttl=63d/intermediate/qb/ch4.json", "w") as f:
    json.dump(questions, f, indent=2)
print("Ch 4 OK:", len(questions))
