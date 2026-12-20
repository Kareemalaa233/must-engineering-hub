import json, math

def make_q(qid, topic, diff, q, opts, ans_idx, hint, sol):
    assert len(opts) == 4 and len(set(opts)) == 4, f"Duplicate/bad opts in Q{qid}: {opts}"
    assert 0 <= ans_idx <= 3
    return {
        "id": qid,
        "chapter": 5,
        "chapterName": "Chapter 5: Waves & Standing Waves",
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

# Direct (10): Q113-Q122
# Q113: Frequency from wave function (Sheet 5-1 MCQ 1)
questions.append(make_q(113, "Traveling Wave Frequency", "Direct",
    r"A traveling wave is described by $y(x,t) = 0.02\sin(30 x - 400 t)$ in SI units. What is the frequency of the wave?",
    [r"$15/\pi\text{ Hz}$", r"$200/\pi\text{ Hz}$", r"$400\text{ Hz}$", r"$800\pi\text{ Hz}$"],
    1,
    r"Compare with $y = A\sin(kx - \omega t)$ and use $f = \omega / (2\pi)$.",
    r"Here $\omega = 400\text{ rad/s}$, so $f = \frac{400}{2\pi} = \frac{200}{\pi}\text{ Hz}$."
))

# Q114: Wavelength from wave function
questions.append(make_q(114, "Traveling Wave Wavelength", "Direct",
    r"For the wave $y(x,t) = 0.02\sin(30 x - 400 t)$ in SI units, what is its wavelength?",
    [r"$\pi/15\text{ m}$", r"$15/\pi\text{ m}$", r"$60\pi\text{ m}$", r"$\pi/30\text{ m}$"],
    0,
    r"Use $\lambda = 2\pi / k$ with $k = 30\text{ rad/m}$.",
    r"$\lambda = \frac{2\pi}{30} = \frac{\pi}{15}\text{ m}$."
))

# Q115: Wave speed from wave function
questions.append(make_q(115, "Traveling Wave Speed", "Direct",
    r"What is the propagation speed of the wave $y(x,t) = 0.02\sin(30 x - 400 t)$ (SI units)?",
    [r"$3/40\text{ m/s}$", r"$40/3\text{ m/s}$", r"$200/3\text{ m/s}$", r"$12.0\text{ m/s}$"],
    1,
    r"Compute $v = \omega / k$.",
    r"$v = \frac{\omega}{k} = \frac{400}{30} = \frac{40}{3}\text{ m/s} \approx 13.3\text{ m/s}$."
))

# Q116: Speed of wave on string
v116 = math.sqrt(600 / 0.0015) # 0.015 g/cm = 0.0015 kg/m
questions.append(make_q(116, "Wave Speed on a String", "Direct",
    r"A string has a linear mass density of $0.015\text{ g/cm}$ and is under a tension of $600\text{ N}$. What is the speed of transverse waves on this string?",
    [r"$200\text{ m/s}$", r"$400\text{ m/s}$", r"$632\text{ m/s}$", r"$2000\text{ m/s}$"],
    2,
    r"Convert $\mu = 0.015\text{ g/cm} = 1.5 \times 10^{-3}\text{ kg/m}$ and use $v = \sqrt{T/\mu}$.",
    f"$\\mu = 0.015 \\times \\frac{{10^{{-3}}\\text{{ kg}}}}{{10^{{-2}}\\text{{ m}}}} = 1.5 \\times 10^{{-3}}\\text{{ kg/m}}$. $v = \\sqrt{{\\frac{{600}}{{1.5 \\times 10^{{-3}}}}}} = \\sqrt{{4 \\times 10^5}} = {v116:.0f}\\text{{ m/s}}$."
))

# Q117: Standing wave wavelength (Sheet 5-2 MCQ 8)
questions.append(make_q(117, "Standing Wave Equation", "Direct",
    r"A standing wave on a string is described by $y(x,t) = 3.0\sin(2.0 x)\cos(5.0 t)$ in SI units. What is the wavelength of the interfering traveling waves?",
    [r"$1.00\text{ m}$", r"$2.00\text{ m}$", r"$3.14\text{ m}$", r"$6.28\text{ m}$"],
    2,
    r"Identify $k = 2.0\text{ rad/m}$ from $y = (2A\sin kx)\cos\omega t$ and use $\lambda = 2\pi/k$.",
    r"$\lambda = \frac{2\pi}{2.0} = \pi \approx 3.14\text{ m}$."
))

# Q118: Standing wave antinode spacing (Sheet 5-2 MCQ 11)
questions.append(make_q(118, "Antinode Spacing", "Direct",
    r"A standing wave is given by $y(x,t) = 2.0\sin(\pi x)\cos(3\pi t)$ (SI units). What is the distance between two adjacent antinodes?",
    [r"$0.50\text{ m}$", r"$1.00\text{ m}$", r"$2.00\text{ m}$", r"$3.00\text{ m}$"],
    1,
    r"Adjacent antinodes are separated by $\lambda/2 = \pi/k$.",
    r"$k = \pi\text{ rad/m} \implies \lambda = 2.00\text{ m}$. Distance between adjacent antinodes $= \lambda/2 = 1.00\text{ m}$."
))

# Q119: Fundamental frequency from 3rd harmonic (Sheet 5-2 MCQ 14)
questions.append(make_q(119, "String Harmonics", "Direct",
    r"A stretched string fixed at both ends vibrates in $3$ equal segments (loops) when driven at $480\text{ Hz}$. What is its fundamental frequency?",
    [r"$120\text{ Hz}$", r"$160\text{ Hz}$", r"$240\text{ Hz}$", r"$320\text{ Hz}$"],
    1,
    r"$3$ loops correspond to the $n = 3$ harmonic: $f_3 = 3 f_1$.",
    r"$f_1 = f_3 / 3 = 480 / 3 = 160\text{ Hz}$."
))

# Q120: Tension scaling for wave speed (Book Ch5 P8)
# v1 = 20 m/s at T1 = 6.0 N -> T2 for v2 = 30 m/s: T2 = 6*(30/20)^2 = 13.5 N
T120 = 6.0 * (30/20)**2
questions.append(make_q(120, "Tension-Speed Scaling", "Direct",
    r"Transverse waves travel at $20.0\text{ m/s}$ on a string under a tension of $6.00\text{ N}$. What tension is required to increase the wave speed to $30.0\text{ m/s}$?",
    [r"$9.00\text{ N}$", r"$13.5\text{ N}$", r"$18.0\text{ N}$", r"$27.0\text{ N}$"],
    1,
    r"Since $v = \sqrt{T/\mu}$, $T \propto v^2$.",
    f"$T_2 = T_1 \\left(\\frac{{v_2}}{{v_1}}\\right)^2 = 6.00 \\left(\\frac{{30.0}}{{20.0}}\\right)^2 = {T120:.1f}\\text{{ N}}$."
))

# Q121: Open-open pipe fundamental frequency
# L = 1.70 m, v = 340 m/s -> f1 = v/(2L) = 100 Hz
questions.append(make_q(121, "Open Air Column", "Direct",
    r"An organ pipe open at both ends has a length of $1.70\text{ m}$. Taking the speed of sound in air as $340\text{ m/s}$, what is its fundamental frequency?",
    [r"$50.0\text{ Hz}$", r"$100\text{ Hz}$", r"$200\text{ Hz}$", r"$300\text{ Hz}$"],
    1,
    r"For an open-open pipe, $f_1 = \frac{v}{2L}$.",
    r"$f_1 = \frac{340}{2(1.70)} = 100\text{ Hz}$."
))

# Q122: Closed-open pipe shortest resonance length (Book Ch5 Q17)
# f = 768 Hz, v = 325 m/s -> L = v/(4f) = 0.1058 m = 10.6 cm
L122 = 325 / (4 * 768) * 100
questions.append(make_q(122, "Closed Air Column", "Direct",
    r"A standing wave is generated in an air column closed at one end by a $768\text{ Hz}$ source when the speed of sound is $325\text{ m/s}$. What is the shortest column length that resonates?",
    [r"$10.6\text{ cm}$", r"$21.2\text{ cm}$", r"$31.7\text{ cm}$", r"$42.3\text{ cm}$"],
    0,
    r"The shortest resonating closed-open column has $L = \lambda/4 = \frac{v}{4f}$.",
    f"$L = \\frac{{325}}{{4(768)}} = 0.1058\\text{{ m}} = {L122:.1f}\\text{{ cm}}$."
))

# Medium (12): Q123-Q134
# Q123: Transmitted power on string (Sheet 5-1 MCQ 4)
# y = 0.02 sin(30x - 400t), mu = 0.005 kg/m -> v = 40/3 m/s -> P = 0.5 * mu * omega^2 * A^2 * v
P123 = 0.5 * 0.005 * (400**2) * (0.02**2) * (400/30)
questions.append(make_q(123, "Wave Power on a String", "Medium",
    r"A sinusoidal wave $y(x,t) = 0.020\sin(30 x - 400 t)$ (SI units) travels along a string of linear mass density $0.0050\text{ kg/m}$. What is the average power transmitted by the wave?",
    [r"$1.07\text{ W}$", r"$2.13\text{ W}$", r"$4.27\text{ W}$", r"$5.33\text{ W}$"],
    1,
    r"Compute $v = \omega/k$, then $P_{\text{avg}} = \frac{1}{2}\mu\omega^2 A^2 v$.",
    f"$v = 400/30 = 13.33\\text{{ m/s}}$. $P_{{\\text{{avg}}}} = \\frac{{1}}{{2}}(0.0050)(400)^2(0.020)^2(13.33) = {P123:.2f}\\text{{ W}}$."
))

# Q124: Superposition resultant amplitude (Sheet 5-2 Q1 style)
# y1 = 3.0 sin(kx - wt), y2 = 3.0 sin(kx - wt + 2.0 rad) -> A_res = 2*3*cos(1.0 rad)
A124 = 2 * 3.0 * abs(math.cos(1.0))
questions.append(make_q(124, "Superposition of Waves", "Medium",
    r"Two sinusoidal waves of identical frequency and wavelength, $y_1 = (3.0\text{ m})\sin(kx - \omega t)$ and $y_2 = (3.0\text{ m})\sin(kx - \omega t + 2.0\text{ rad})$, interfere. What is the amplitude of the resultant wave?",
    [r"$3.00\text{ m}$", r"$3.24\text{ m}$", r"$4.32\text{ m}$", r"$6.00\text{ m}$"],
    1,
    r"Use $A_{\text{res}} = |2 A \cos(\phi/2)|$ with $\phi = 2.0\text{ rad}$ (in radians, not degrees!).",
    f"$A_{{\\text{{res}}}} = 2(3.0)\\cos(1.0\\text{{ rad}}) = 6.0(0.5403) = {A124:.2f}\\text{{ m}}$."
))

# Q125: Tension ratio of piano strings (Sheet 5-2 Q19)
# f_C = 262 Hz, f_A = 440 Hz, same L and mu -> T_A / T_C = (440/262)^2
r125 = (440 / 262)**2
questions.append(make_q(125, "String Harmonic Tension Ratio", "Medium",
    r"Two piano strings of identical length and linear mass density have fundamental frequencies $f_C = 262\text{ Hz}$ and $f_A = 440\text{ Hz}$. What is the ratio of their tensions, $T_A / T_C$?",
    [r"$1.68$", r"$2.82$", r"$0.35$", r"$3.36$"],
    1,
    r"Since $f_1 = \frac{1}{2L}\sqrt{T/\mu}$, $T_A/T_C = (f_A/f_C)^2$.",
    f"$\\frac{{T_A}}{{T_C}} = \\left(\\frac{{440}}{{262}}\\right)^2 = {r125:.2f}$."
))

# Q126: Hanging mass over pulley pulse travel time (Sheet 5-1 Q14)
# m_s = 0.300 kg, L_total = 6.00 m -> mu = 0.050 kg/m; hanging mass = 2.00 kg -> T = 19.6 N; v = sqrt(19.6/0.05) = 19.8 m/s; horizontal length = 5.00 m -> t
v126 = math.sqrt((2.0 * g) / (0.300 / 6.00))
t126 = 5.00 / v126
questions.append(make_q(126, "Pulley-String Pulse Time", "Medium",
    r"A uniform string of total length $6.00\text{ m}$ and mass $0.300\text{ kg}$ passes over a frictionless pulley and supports a hanging $2.00\text{ kg}$ block. If the horizontal section from wall to pulley is $5.00\text{ m}$ long, how long does a pulse take to travel from the wall to the pulley?",
    [r"$0.126\text{ s}$", r"$0.253\text{ s}$", r"$0.303\text{ s}$", r"$0.505\text{ s}$"],
    1,
    r"Find $\mu = m_s/L_{\text{total}}$, $T = M g$, $v = \sqrt{T/\mu}$, then $t = d/v$.",
    f"$\\mu = 0.300/6.00 = 0.050\\text{{ kg/m}}$, $T = 2.00(9.8) = 19.6\\text{{ N}}$, $v = \\sqrt{{19.6/0.050}} = {v126:.2f}\\text{{ m/s}}$. $t = 5.00/19.80 = {t126:.3f}\\text{{ s}}$."
))

# Q127: Phone cord 4 round trips (Book Ch5 P1)
# L = 4.00 m, m = 0.200 kg -> mu = 0.050 kg/m; 4 trips down and back = 8*4 = 32 m in 0.800 s -> v = 40 m/s -> T = mu*v^2
T127 = (0.200 / 4.00) * (32.0 / 0.800)**2
questions.append(make_q(127, "Wave Speed & Tension", "Medium",
    r"A $4.00\text{ m}$ cord of mass $0.200\text{ kg}$ is plucked at one end. The pulse makes $4$ complete trips down and back along the cord in $0.800\text{ s}$. What is the tension in the cord?",
    [r"$20.0\text{ N}$", r"$40.0\text{ N}$", r"$80.0\text{ N}$", r"$160\text{ N}$"],
    2,
    r"Each round trip is $2L = 8.00\text{ m}$, so total distance is $32.0\text{ m}$. Find $v = d/t$, then $T = \mu v^2$.",
    f"$v = \\frac{{4 \\times 2(4.00)}}{{0.800}} = 40.0\\text{{ m/s}}$, $\\mu = 0.200/4.00 = 0.050\\text{{ kg/m}}$. $T = (0.050)(40.0)^2 = {T127:.1f}\\text{{ N}}$."
))

# Q128: Max transverse speed on string (Book Ch5 P10)
# y = 6.0 sin(0.020 pi x + 4.0 pi t) cm -> v_y,max = omega * A = 4*pi * 6.0 cm/s
vy128 = 4.0 * math.pi * 6.0
questions.append(make_q(128, "Transverse Particle Speed", "Medium",
    r"A transverse wave on a string is given by $y(x,t) = 6.0\sin(0.020\pi x + 4.0\pi t)$, where $x$ and $y$ are in $\text{cm}$ and $t$ is in seconds. What is the maximum transverse speed of a particle on the string?",
    [r"$24.0\text{ cm/s}$", r"$75.4\text{ cm/s}$", r"$200\text{ cm/s}$", r"$37.7\text{ cm/s}$"],
    1,
    r"Differentiate with respect to $t$: $v_{y,\max} = \omega A$.",
    f"$v_{{y,\\max}} = \\omega A = (4.0\\pi\\text{{ rad/s}})(6.0\\text{{ cm}}) = {vy128:.1f}\\text{{ cm/s}}$."
))

# Q129: Phase difference by distance (Book Ch5 P9a)
# f = 500 Hz, v = 350 m/s -> lambda = 0.70 m; dphi = pi/3 -> dx = (dphi / 2pi)*lambda = lambda/6
dx129 = (350 / 500) / 6 * 100 # cm
questions.append(make_q(129, "Phase Difference", "Medium",
    r"A sinusoidal wave of frequency $500\text{ Hz}$ travels at $350\text{ m/s}$. How far apart are two points along the wave that differ in phase by $\pi/3\text{ rad}$ at the same instant?",
    [r"$5.83\text{ cm}$", r"$11.7\text{ cm}$", r"$23.3\text{ cm}$", r"$35.0\text{ cm}$"],
    1,
    r"Use $\Delta\phi = \frac{2\pi}{\lambda}\Delta x$ with $\lambda = v/f$.",
    f"$\\lambda = 350/500 = 0.700\\text{{ m}}$. $\\Delta x = \\frac{{\\Delta\\phi}}{{2\\pi}}\\lambda = \\frac{{1}}{{6}}(70.0\\text{{ cm}}) = {dx129:.1f}\\text{{ cm}}$."
))

# Q130: Fundamental frequency of string fixed at both ends (Sheet 5-2 MCQ 13)
# L = 2.0 m, mu = 0.0015 kg/m, T = 600 N -> f1 = v/(2L) = 632.45 / 4 = 158.1 Hz
f130 = math.sqrt(600 / 0.0015) / (2 * 2.0)
questions.append(make_q(130, "String Fundamental Frequency", "Medium",
    r"A string fixed at both ends is $200\text{ cm}$ long, has linear mass density $0.015\text{ g/cm}$, and is under a tension of $600\text{ N}$. What is its fundamental frequency?",
    [r"$79.1\text{ Hz}$", r"$158\text{ Hz}$", r"$316\text{ Hz}$", r"$632\text{ Hz}$"],
    1,
    r"Use $f_1 = \frac{1}{2L}\sqrt{\frac{T}{\mu}}$ in SI units.",
    f"$v = \\sqrt{{600 / 1.5 \\times 10^{{-3}}}} = 632.5\\text{{ m/s}}$. $f_1 = \\frac{{632.5}}{{2(2.00)}} = {f130:.0f}\\text{{ Hz}}$."
))

# Q131: Piano wire transmitted power (Sheet 5-1 MCQ 9)
# L = 1.5 m = lambda/2 -> lambda = 3.0 m; f = 65 Hz -> v = 195 m/s; A = 3.0e-3 m, mu = 0.015 kg/m
P131 = 0.5 * 0.015 * ((2*math.pi*65)**2) * (3.0e-3**2) * (3.0 * 65)
questions.append(make_q(131, "Wave Power & Harmonics", "Medium",
    r"A $1.50\text{ m}$ wire ($\mu = 15\text{ g/m}$) vibrates in its fundamental mode ($\lambda = 2L$) at $65.0\text{ Hz}$ with amplitude $3.0\text{ mm}$. How much average power is carried by one of the traveling waves on the wire?",
    [r"$1.10\text{ W}$", r"$2.20\text{ W}$", r"$4.39\text{ W}$", r"$8.78\text{ W}$"],
    1,
    r"Find $v = \lambda f = (2L)f$, then compute $P = \frac{1}{2}\mu (2\pi f)^2 A^2 v$.",
    f"$v = (3.00)(65.0) = 195\\text{{ m/s}}$. $P = \\frac{{1}}{{2}}(0.015)(2\\pi \\times 65)^2(3.0 \\times 10^{{-3}})^2(195) = {P131:.2f}\\text{{ W}}$."
))

# Q132: Second-order constructive interference wavelength (Book Ch5 Q18)
# Path difference = 8.0 - 6.8 = 1.2 cm = 2*lambda -> lambda = 0.60 cm
questions.append(make_q(132, "Path-Difference Interference", "Medium",
    r"Two identical in-phase point sources generate waves in a tank. A point on the second-order constructive interference maximum ($m = 2$) is $8.0\text{ cm}$ from one source and $6.8\text{ cm}$ from the other. What is the wavelength?",
    [r"$0.40\text{ cm}$", r"$0.60\text{ cm}$", r"$1.20\text{ cm}$", r"$2.40\text{ cm}$"],
    1,
    r"For $m$-th order constructive interference, $\Delta r = m\lambda$.",
    r"$\Delta r = 8.0 - 6.8 = 1.2\text{ cm} = 2\lambda \implies \lambda = 0.60\text{ cm}$."
))

# Q133: Standing wave displacement at (x,t)
# y = 6.0 sin(pi x / 4) cos(2 pi t) cm at x = 2.0 cm, t = 1/6 s -> 6 * sin(pi/2) * cos(pi/3) = 3.0 cm
questions.append(make_q(133, "Standing Wave Evaluation", "Medium",
    r"A standing wave is described by $y(x,t) = (6.0\text{ cm})\sin\left(\frac{\pi x}{4}\right)\cos(2\pi t)$, where $x$ is in $\text{cm}$ and $t$ is in seconds. What is the displacement $y$ at $x = 2.0\text{ cm}$ and $t = \frac{1}{6}\text{ s}$?",
    [r"$1.50\text{ cm}$", r"$3.00\text{ cm}$", r"$5.20\text{ cm}$", r"$6.00\text{ cm}$"],
    1,
    r"Evaluate $\sin(\pi/2)$ and $\cos(\pi/3)$ directly.",
    r"$y = 6.0\sin\left(\frac{\pi}{2}\right)\cos\left(\frac{\pi}{3}\right) = 6.0(1)(0.5) = 3.00\text{ cm}$."
))

# Q134: Wave speed ratio on two strings
# Same L, same T, m2 = m1 / 2 -> v2 / v1 = sqrt(2)
v134 = 5.00 * math.sqrt(2)
questions.append(make_q(134, "Wave Speed Ratio", "Medium",
    r"A transverse wave travels at $5.00\text{ m/s}$ along a string of length $50.0\text{ cm}$ and mass $3.00\text{ g}$. A second string of the same length has half the mass and is held at the same tension. What is the wave speed on the second string?",
    [r"$2.50\text{ m/s}$", r"$3.54\text{ m/s}$", r"$7.07\text{ m/s}$", r"$10.0\text{ m/s}$"],
    2,
    r"With identical $L$ and $T$, $v \propto 1/\sqrt{m}$.",
    f"$v_2 = v_1 \\sqrt{{\\frac{{m_1}}{{m_2}}}} = 5.00\\sqrt{{2}} = {v134:.2f}\\text{{ m/s}}$."
))

# Exam-Hard (8): Q135-Q142
# Q135: Maximum transverse wave speed before elastic limit (Book Ch5 P7)
# sigma_el = 2.70e9 Pa, rho = 7860 kg/m^3 -> v_max = sqrt(T_max/mu) = sqrt((sigma*A)/(rho*A)) = sqrt(sigma/rho)
v135 = math.sqrt(2.70e9 / 7860)
questions.append(make_q(135, "Elastic Limit Wave Speed", "Exam-Hard",
    r"The elastic limit of a steel wire is $2.70 \times 10^9\text{ Pa}$ and its volumetric density is $7.86 \times 10^3\text{ kg/m}^3$. What is the maximum speed at which transverse waves can travel on this wire without exceeding its elastic limit?",
    [r"$415\text{ m/s}$", r"$586\text{ m/s}$", r"$829\text{ m/s}$", r"$1172\text{ m/s}$"],
    1,
    r"Substitute $T_{\max} = \sigma_{\max} A$ and $\mu = \rho A$ into $v = \sqrt{T/\mu}$; the area $A$ cancels!",
    f"$v_{{\\max}} = \\sqrt{{\\frac{{\\sigma_{{\\max}} A}}{{\\rho A}}}} = \\sqrt{{\\frac{{2.70 \\times 10^9}}{{7860}}}} = {v135:.0f}\\text{{ m/s}}$."
))

# Q136: Closed-open pipe adjacent resonant frequencies
# Two consecutive resonant frequencies of a pipe closed at one end are 425 Hz and 595 Hz (v = 340 m/s)
# Difference = 2 f1 = 170 Hz -> f1 = 85 Hz -> L = v / (4 f1) = 340 / 340 = 1.00 m
questions.append(make_q(136, "Closed Pipe Adjacent Harmonics", "Exam-Hard",
    r"Two consecutive resonant frequencies of an air column closed at one end are $425\text{ Hz}$ and $595\text{ Hz}$. Taking the speed of sound as $340\text{ m/s}$, what is the length of the pipe?",
    [r"$0.50\text{ m}$", r"$1.00\text{ m}$", r"$1.50\text{ m}$", r"$2.00\text{ m}$"],
    1,
    r"For a closed-open pipe, consecutive odd harmonics differ by $2 f_1 = \frac{v}{2L}$.",
    r"$f_{n+2} - f_n = 2 f_1 = 595 - 425 = 170\text{ Hz} \implies f_1 = 85\text{ Hz}$. Since $f_1 = \frac{v}{4L}$, $L = \frac{340}{4(85)} = 1.00\text{ m}$."
))

# Q137: Open-open vs Closed-open frequency ratio
# Same length L and same air temperature -> ratio of 3rd harmonic of open pipe to 1st overtone (3rd harmonic) of closed pipe
# Open 3rd harmonic = 3 v/(2L); Closed 1st overtone = 3 v/(4L) -> ratio = 2
questions.append(make_q(137, "Air Column Frequency Ratio", "Exam-Hard",
    r"Pipe A is open at both ends and Pipe B is closed at one end; both have identical length $L$ and contain air at the same temperature. What is the ratio of the $3^{\text{rd}}$ harmonic frequency of Pipe A to the first overtone ($n=3$) frequency of Pipe B?",
    [r"$1/2$", r"$1$", r"$2$", r"$4$"],
    2,
    r"Compare $f_{3,\text{open}} = \frac{3v}{2L}$ with $f_{3,\text{closed}} = \frac{3v}{4L}$.",
    r"$\frac{f_{3,A}}{f_{3,B}} = \frac{3v/(2L)}{3v/(4L)} = 2$."
))

# Q138: Wave power ratio when amplitude, frequency, and tension change
# P = 0.5 * mu * (2 pi f)^2 * A^2 * sqrt(T/mu) -> P propto f^2 * A^2 * sqrt(T)
# If A doubles (x4), f halves (x1/4), T quadruples (x2) -> P_new / P_old = 4 * (1/4) * 2 = 2
questions.append(make_q(138, "Wave Power Scaling Ratio", "Exam-Hard",
    r"A sinusoidal wave carries average power $P_1$ along a taut string. If the wave amplitude is doubled, the frequency is halved, and the string tension is quadrupled, what is the ratio $P_2 / P_1$?",
    [r"$1/2$", r"$1$", r"$2$", r"$4$"],
    2,
    r"Use $P \propto f^2 A^2 v$ and $v \propto \sqrt{T}$.",
    r"$\frac{P_2}{P_1} = \left(\frac{f_2}{f_1}\right)^2 \left(\frac{A_2}{A_1}\right)^2 \sqrt{\frac{T_2}{T_1}} = \left(\frac{1}{2}\right)^2 (2)^2 \sqrt{4} = \frac{1}{4} \cdot 4 \cdot 2 = 2$."
))

# Q139: Time between y = +2 mm and y = -2 mm (Book Ch5 P5)
# A = 6.0 mm, omega = 600 rad/s -> sin(theta) = 2/6 = 1/3 -> theta = arcsin(1/3) = 0.3398 rad -> dt = 2*theta / omega
dt139 = 2 * math.asin(1/3) / 600 * 1e3 # ms
questions.append(make_q(139, "Wave Element Timing", "Exam-Hard",
    r"A string wave is described by $y(x,t) = (6.0\text{ mm})\sin(kx + 600 t + \phi)$ (with $t$ in seconds). What is the shortest time for a point on the string to move from $y = +2.0\text{ mm}$ to $y = -2.0\text{ mm}$?",
    [r"$0.57\text{ ms}$", r"$1.13\text{ ms}$", r"$2.27\text{ ms}$", r"$3.40\text{ ms}$"],
    1,
    r"The phase changes from $+\arcsin(1/3)$ to $-\arcsin(1/3)$, so $\Delta t = \frac{2\arcsin(1/3)}{\omega}$.",
    f"$\\theta = \\arcsin(2.0/6.0) = 0.3398\\text{{ rad}}$. $\\Delta t = \\frac{{2(0.3398)}}{{600}} = 1.133 \\times 10^{{-3}}\\text{{ s}} = {dt139:.2f}\\text{{ ms}}$."
))

# Q140: Two consecutive standing wave frequencies on string -> find tension
# L = 0.80 m, mu = 0.004 kg/m, consecutive harmonics 300 Hz and 360 Hz -> f1 = 60 Hz -> v = 2*0.80*60 = 96 m/s -> T = mu * v^2
T140 = 0.004 * (2 * 0.80 * 60)**2
questions.append(make_q(140, "String Resonance & Tension", "Exam-Hard",
    r"A $0.80\text{ m}$ string fixed at both ends ($\mu = 4.0\text{ g/m}$) has consecutive resonant frequencies of $300\text{ Hz}$ and $360\text{ Hz}$. What is the tension in the string?",
    [r"$18.4\text{ N}$", r"$36.9\text{ N}$", r"$73.7\text{ N}$", r"$9.22\text{ N}$"],
    1,
    r"For a fixed-fixed string, adjacent harmonics differ by $f_1 = \frac{v}{2L}$. Solve for $v$, then $T = \mu v^2$.",
    f"$f_1 = 360 - 300 = 60\\text{{ Hz}}$. $v = 2 L f_1 = 2(0.80)(60) = 96\\text{{ m/s}}$. $T = (0.0040)(96)^2 = {T140:.1f}\\text{{ N}}$."
))

# Q141: Phase difference required for resultant amplitude = 1.5 A
# 2 A cos(phi/2) = 1.5 A -> cos(phi/2) = 0.75 -> phi = 2 arccos(0.75) in degrees
phi141 = 2 * math.degrees(math.acos(0.75))
questions.append(make_q(141, "Interference Phase Difference", "Exam-Hard",
    r"Two identical sinusoidal waves of amplitude $A$ travel in the same direction along a string. What phase difference $\phi$ (between $0^\circ$ and $180^\circ$) produces a resultant wave of amplitude $1.50 A$?",
    [r"$41.4^\circ$", r"$60.0^\circ$", r"$82.8^\circ$", r"$120^\circ$"],
    2,
    r"Set $2A\cos(\phi/2) = 1.50 A$ and solve for $\phi$.",
    f"$\\cos(\\phi/2) = 0.75 \\implies \\phi/2 = 41.41^\\circ \\implies \\phi = {phi141:.1f}^\\circ$."
))

# Q142: Standing wave on wire with hanging mass -> number of loops
# L = 1.20 m, mu = 0.0020 kg/m, hanging mass M = 3.2 kg -> T = 31.36 N -> v = sqrt(31.36/0.002) = 125.22 m/s
# f1 = v/(2L) = 52.17 Hz -> driven at f = 261 Hz -> n = 5 loops!
v142 = math.sqrt((3.2 * g) / 0.0020)
f1_142 = v142 / (2 * 1.20)
n142 = round(261 / f1_142)
questions.append(make_q(142, "Standing Wave Mode Number", "Exam-Hard",
    r"A $1.20\text{ m}$ string ($\mu = 2.00\text{ g/m}$) is held taut by a hanging $3.20\text{ kg}$ mass over a pulley and driven by a $261\text{ Hz}$ vibrator. How many loops (antinodes) appear in the standing wave pattern ($g = 9.80\text{ m/s}^2$)?",
    [r"$3$", r"$4$", r"$5$", r"$6$"],
    2,
    r"Compute $T = Mg$, $v = \sqrt{T/\mu}$, and $n = \frac{2 L f}{v}$.",
    f"$T = 3.20(9.80) = 31.36\\text{{ N}}$, $v = \\sqrt{{31.36/0.0020}} = {v142:.1f}\\text{{ m/s}}$. $n = \\frac{{2(1.20)(261)}}{{125.2}} = {n142}$ loops."
))

assert len(questions) == 30
with open("artifacts/file_generation/ttl=63d/intermediate/qb/ch5.json", "w") as f:
    json.dump(questions, f, indent=2)
print("Ch 5 OK:", len(questions))
