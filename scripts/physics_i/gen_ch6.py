import json, math

def make_q(qid, topic, diff, q, opts, ans_idx, hint, sol):
    assert len(opts) == 4 and len(set(opts)) == 4, f"Duplicate/bad opts in Q{qid}: {opts}"
    assert 0 <= ans_idx <= 3
    return {
        "id": qid,
        "chapter": 6,
        "chapterName": "Chapter 6: Sound Waves",
        "topic": topic,
        "difficulty": diff,
        "question": q,
        "options": opts,
        "correctIndex": ans_idx,
        "hint": hint,
        "solution": sol
    }

g = 9.8
I0 = 1.0e-12
questions = []

# Direct (10): Q143-Q152
# Q143: Bulk modulus of seawater (Sheet 6-1 MCQ 7)
B143 = 1030 * (1530**2) / 1e9 # GPa
questions.append(make_q(143, "Speed of Sound in Liquids", "Direct",
    r"The speed of sound in seawater ($\rho = 1.03 \times 10^3\text{ kg/m}^3$) is $1.53 \times 10^3\text{ m/s}$. What is the bulk modulus of seawater?",
    [r"$2.04 \times 10^9\text{ Pa}$", r"$2.19 \times 10^9\text{ Pa}$", r"$2.41 \times 10^9\text{ Pa}$", r"$2.82 \times 10^9\text{ Pa}$"],
    2,
    r"Rearrange $v = \sqrt{B/\rho}$ to $B = \rho v^2$.",
    f"$B = (1.03 \\times 10^3)(1.53 \\times 10^3)^2 = {B143:.2f} \\times 10^9\\text{{ Pa}}$."
))

# Q144: Speed of sound in marble rod (Sheet 6-1 MCQ 8)
v144 = math.sqrt(50e9 / 2700) / 1e3 # km/s
questions.append(make_q(144, "Speed of Sound in Solids", "Direct",
    r"Marble has a Young's modulus of $50 \times 10^9\text{ Pa}$ and a density of $2.7 \times 10^3\text{ kg/m}^3$. What is the speed of sound along a marble rod?",
    [r"$1.8\text{ km/s}$", r"$3.5\text{ km/s}$", r"$4.3\text{ km/s}$", r"$5.1\text{ km/s}$"],
    2,
    r"Use $v = \sqrt{Y/\rho}$.",
    f"$v = \\sqrt{{\\frac{{50 \\times 10^9}}{{2.7 \\times 10^3}}}} = {v144*1e3:.0f}\\text{{ m/s}} = {v144:.1f}\\text{{ km/s}}$."
))

# Q145: Density of aluminum from sound speed (Sheet 6-1 MCQ 9)
rho145 = 7.02e10 / (5100**2) / 1e3 # x 10^3 kg/m^3
questions.append(make_q(145, "Speed of Sound in Solids", "Direct",
    r"Young's modulus for aluminum is $7.02 \times 10^{10}\text{ Pa}$. If the speed of sound in an aluminum rod is $5.10\text{ km/s}$, what is the density of aluminum?",
    [r"$1.40 \times 10^3\text{ kg/m}^3$", r"$2.70 \times 10^3\text{ kg/m}^3$", r"$7.80 \times 10^3\text{ kg/m}^3$", r"$11.3 \times 10^3\text{ kg/m}^3$"],
    1,
    r"Solve $\rho = Y / v^2$ with $v = 5100\text{ m/s}$.",
    f"$\\rho = \\frac{{7.02 \\times 10^{{10}}}}{{(5100)^2}} = {rho145:.2f} \\times 10^3\\text{{ kg/m}}^3$."
))

# Q146: Speed of sound in air vs temperature
v146 = 331 * math.sqrt(1 + 27 / 273)
questions.append(make_q(146, "Sound Speed & Temperature", "Direct",
    r"What is the speed of sound in air at a temperature of $27.0^\circ\text{C}$? Use $v = 331\sqrt{1 + T_C/273}\text{ m/s}$.",
    [r"$331\text{ m/s}$", r"$341\text{ m/s}$", r"$347\text{ m/s}$", r"$356\text{ m/s}$"],
    2,
    r"Substitute $T_C = 27.0^\circ\text{C}$ into $v = 331\sqrt{1 + T_C/273}$.",
    f"$v = 331\\sqrt{{1 + \\frac{{27}}{{273}}}} = 331\\sqrt{{1.0989}} = {v146:.0f}\\text{{ m/s}}$."
))

# Q147: Speed ratio steel track vs air (Sheet 6-1 MCQ 10)
r147 = math.sqrt(2.0e11 / 7800) / 340
questions.append(make_q(147, "Sound Speed Ratio", "Direct",
    r"Steel has $Y = 2.0 \times 10^{11}\text{ Pa}$ and $\rho = 7.8 \times 10^3\text{ kg/m}^3$. Approximately how many times faster does sound travel in a steel rail than in air ($v_{\text{air}} = 340\text{ m/s}$)?",
    [r"$5$", r"$10$", r"$15$", r"$25$"],
    2,
    r"Compute $v_{\text{steel}} = \sqrt{Y/\rho}$ and divide by $340\text{ m/s}$.",
    f"$v_{{\\text{{steel}}}} = \\sqrt{{\\frac{{2.0 \\times 10^{{11}}}}{{7800}}}} = 5064\\text{{ m/s}}$. Ratio $= \\frac{{5064}}{{340}} = {r147:.1f} \\approx 15$."
))

# Q148: Point source intensity (Sheet 6-1 Q2a)
I148 = 80.0 / (4 * math.pi * 3.0**2)
questions.append(make_q(148, "Sound Intensity", "Direct",
    r"An isotropic point source emits sound waves with an average power output of $80.0\text{ W}$. What is the sound intensity at a distance of $3.00\text{ m}$ from the source?",
    [r"$0.354\text{ W/m}^2$", r"$0.707\text{ W/m}^2$", r"$2.12\text{ W/m}^2$", r"$8.89\text{ W/m}^2$"],
    1,
    r"Use $I = \frac{P_{\text{avg}}}{4\pi r^2}$.",
    f"$I = \\frac{{80.0}}{{4\\pi(3.00)^2}} = {I148:.3f}\\text{{ W/m}}^2$."
))

# Q149: Intensity ratio from decibel difference (Book Ch6 Q3)
questions.append(make_q(149, "Decibel Intensity Ratio", "Direct",
    r"An $80\text{ dB}$ sound is more intense than a $30\text{ dB}$ sound by what factor, $I_{80}/I_{30}$?",
    [r"$50$", r"$500$", r"$10^5$", r"$10^8$"],
    2,
    r"Use $\beta_2 - \beta_1 = 10\log_{10}(I_2/I_1)$.",
    r"$\Delta\beta = 80 - 30 = 50\text{ dB} = 10\log_{10}(I_2/I_1) \implies I_2/I_1 = 10^5$."
))

# Q150: Decibel level from intensity
b150 = 10 * math.log10(2.0e-7 / I0)
questions.append(make_q(150, "Sound Intensity Level", "Direct",
    r"A machine produces a sound intensity of $2.0 \times 10^{-7}\text{ W/m}^2$ at a worker's ear. What is the sound level in decibels ($I_0 = 1.0 \times 10^{-12}\text{ W/m}^2$)?",
    [r"$50\text{ dB}$", r"$53\text{ dB}$", r"$56\text{ dB}$", r"$63\text{ dB}$"],
    1,
    r"Compute $\beta = 10\log_{10}(I / I_0)$.",
    f"$\\beta = 10\\log_{{10}}\\left(\\frac{{2.0 \\times 10^{{-7}}}}{{1.0 \\times 10^{{-12}}}}\\right) = 10\\log_{{10}}(2.0 \\times 10^5) = {b150:.1f}\\text{{ dB}}$."
))

# Q151: Pressure amplitude in helium (Sheet 6-1 MCQ 11)
dP151 = 0.179 * 972 * (2 * math.pi * 500) * 5.0e-8 * 1e2 # x 10^-2 Pa
questions.append(make_q(151, "Pressure Amplitude", "Direct",
    r"A $500\text{ Hz}$ sound wave travels in helium ($\rho = 0.179\text{ kg/m}^3$, $v = 972\text{ m/s}$) with a displacement amplitude of $5.0 \times 10^{-8}\text{ m}$. What is its pressure amplitude?",
    [r"$1.6 \times 10^{-2}\text{ Pa}$", r"$2.7 \times 10^{-2}\text{ Pa}$", r"$3.5 \times 10^{-2}\text{ Pa}$", r"$4.2 \times 10^{-2}\text{ Pa}$"],
    1,
    r"Use $\Delta P_{\max} = \rho v \omega s_{\max}$ with $\omega = 2\pi f$.",
    f"$\\Delta P_{{\\max}} = (0.179)(972)(2\\pi \\times 500)(5.0 \\times 10^{{-8}}) = {dP151:.2f} \\times 10^{{-2}}\\text{{ Pa}}$."
))

# Q152: Number of identical sources for +10 dB (Book Ch6 Q4)
questions.append(make_q(152, "Multiple Sound Sources", "Direct",
    r"Ten identical flutes playing together produce a sound level of $55\text{ dB}$. How many identical flutes are needed to produce $65\text{ dB}$ under the same conditions?",
    [r"$20$", r"$50$", r"$100$", r"$200$"],
    2,
    r"An increase of $+10\text{ dB}$ multiplies the total intensity (and number of identical sources) by $10$.",
    r"$\Delta\beta = 10\text{ dB} \implies I_2 / I_1 = 10^1 = 10$. Thus $N_2 = 10 \times 10 = 100$ flutes."
))

# Medium (11): Q153-Q163
# Q153: Displacement amplitude at pain threshold (Sheet 6-1 Q1)
s153 = 28.0 / (1.21 * 343 * 2 * math.pi * 1000) * 1e6 # um
questions.append(make_q(153, "Displacement Amplitude", "Medium",
    r"The maximum pressure amplitude the human ear can tolerate is $\Delta P_{\max} = 28\text{ Pa}$ at $f = 1000\text{ Hz}$ in air ($\rho = 1.21\text{ kg/m}^3$, $v = 343\text{ m/s}$). What is the corresponding displacement amplitude $s_{\max}$?",
    [r"$5.4\;\mu\text{m}$", r"$10.7\;\mu\text{m}$", r"$21.5\;\mu\text{m}$", r"$67.5\;\mu\text{m}$"],
    1,
    r"Rearrange $\Delta P_{\max} = \rho v (2\pi f) s_{\max}$ for $s_{\max}$.",
    f"$s_{{\\max}} = \\frac{{28}}{{(1.21)(343)(2\\pi \\times 1000)}} = {s153:.1f}\\;\\mu\\text{{m}}$."
))

# Q154: Air temperature from frequency & wavelength (Book Ch6 P2)
# f = 700 Hz, lambda = 0.50 m -> v = 350 m/s -> T_C = 273*((350/331)^2 - 1)
TC154 = 273 * ((350/331)**2 - 1)
questions.append(make_q(154, "Sound Speed & Temperature", "Medium",
    r"A $700\text{ Hz}$ sound wave in air has a wavelength of $0.500\text{ m}$. Using $v = 331\sqrt{1 + T_C/273}\text{ m/s}$, find the air temperature $T_C$.",
    [r"$19.0^\circ\text{C}$", r"$25.2^\circ\text{C}$", r"$32.2^\circ\text{C}$", r"$40.1^\circ\text{C}$"],
    2,
    r"Find $v = f\lambda = 350\text{ m/s}$, then solve $T_C = 273\left[(v/331)^2 - 1\right]$.",
    f"$v = (700)(0.500) = 350\\text{{ m/s}}$. $T_C = 273\\left[\\left(\\frac{{350}}{{331}}\\right)^2 - 1\\right] = {TC154:.1f}^\\circ\\text{{C}}$."
))

# Q155: Echo distance from mountain (Book Ch6 P4)
# T = 22 C -> v = 331*sqrt(1 + 22/273) = 344.08 m/s; t_echo = 3.00 s -> d = v*t/2
v155 = 331 * math.sqrt(1 + 22/273)
d155 = v155 * 3.00 / 2
questions.append(make_q(155, "Sound Echo", "Medium",
    r"Hikers hear an echo $3.00\text{ s}$ after shouting when the air temperature is $22.0^\circ\text{C}$. How far away is the reflecting cliff?",
    [r"$258\text{ m}$", r"$516\text{ m}$", r"$1032\text{ m}$", r"$497\text{ m}$"],
    1,
    r"Compute $v$ at $22.0^\circ\text{C}$ and remember the echo travels round-trip ($2d = vt$).",
    f"$v = 331\\sqrt{{1 + 22/273}} = {v155:.1f}\\text{{ m/s}}$. $d = \\frac{{v t}}{{2}} = \\frac{{344.1(3.00)}}{{2}} = {d155:.0f}\\text{{ m}}$."
))

# Q156: Distance for target intensity (Sheet 6-1 Q2b)
# P = 80.0 W, I = 1.0e-8 W/m^2 -> r = sqrt(80 / (4*pi*1e-8))
r156 = math.sqrt(80.0 / (4 * math.pi * 1.0e-8)) / 1e3 # km
questions.append(make_q(156, "Inverse-Square Law", "Medium",
    r"At what distance from an $80.0\text{ W}$ isotropic point sound source does the sound intensity drop to $1.00 \times 10^{-8}\text{ W/m}^2$?",
    [r"$12.6\text{ km}$", r"$25.2\text{ km}$", r"$50.5\text{ km}$", r"$6.37\text{ km}$"],
    1,
    r"Solve $r = \sqrt{\frac{P_{\text{avg}}}{4\pi I}}$.",
    f"$r = \\sqrt{{\\frac{{80.0}}{{4\\pi(1.00 \\times 10^{{-8}})}}}} = {r156:.1f}\\text{{ km}}$."
))

# Q157: Intensity from 77 dB (Sheet 6-1 Q4c)
I157 = I0 * (10**7.7) * 1e5 # x 10^-5 W/m^2
questions.append(make_q(157, "Decibels to Intensity", "Medium",
    r"Several identical machines operating together in a workshop produce a sound intensity level of $77.0\text{ dB}$. What is the total sound intensity in $\text{W/m}^2$?",
    [r"$5.01 \times 10^{-5}\text{ W/m}^2$", r"$7.70 \times 10^{-5}\text{ W/m}^2$", r"$5.01 \times 10^{-6}\text{ W/m}^2$", r"$2.00 \times 10^{-5}\text{ W/m}^2$"],
    0,
    r"Invert the decibel formula: $I = I_0 \cdot 10^{\beta/10}$.",
    f"$I = (1.00 \\times 10^{{-12}}) \\cdot 10^{{7.7}} = {I157:.2f} \\times 10^{{-5}}\\text{{ W/m}}^2$."
))

# Q158: Distance-decibel drop (Book Ch6 P8)
# 103 dB at r1 = 5.0 m -> beta2 at r2 = 10 km = 10000 m -> beta2 = 103 - 20*log10(10000/5)
b158 = 103 - 20 * math.log10(10000 / 5.0)
questions.append(make_q(158, "Decibel Distance Law", "Medium",
    r"An isotropic low-frequency sound measures $103\text{ dB}$ at a distance of $5.0\text{ m}$ from the source. Neglecting absorption, what is its intensity level at a distance of $10.0\text{ km}$?",
    [r"$37.0\text{ dB}$", r"$51.5\text{ dB}$", r"$70.0\text{ dB}$", r"$17.0\text{ dB}$"],
    0,
    r"Use $\beta_2 = \beta_1 - 20\log_{10}(r_2 / r_1)$.",
    f"$\\beta_2 = 103 - 20\\log_{{10}}\\left(\\frac{{10000}}{{5.0}}\\right) = 103 - 20(3.301) = {b158:.1f}\\text{{ dB}}$."
))

# Q159: Adding 80 dB + 75 dB (Book Ch6 P11)
I159 = I0 * (10**8.0 + 10**7.5)
b159 = 10 * math.log10(I159 / I0)
questions.append(make_q(159, "Combining Different Decibel Levels", "Medium",
    r"In an arena, music plays at $80.0\text{ dB}$ while a nearby source emits $75.0\text{ dB}$. What is the combined sound intensity level?",
    [r"$81.2\text{ dB}$", r"$82.5\text{ dB}$", r"$85.0\text{ dB}$", r"$155\text{ dB}$"],
    0,
    r"Convert each decibel level to intensity $I$, add the intensities, then convert back to dB.",
    f"$I_{{\\text{{tot}}}} = 10^{{-4}} + 3.162 \\times 10^{{-5}} = 1.316 \\times 10^{{-4}}\\text{{ W/m}}^2$. $\\beta = 10\\log_{{10}}(1.316 \\times 10^8) = {b159:.1f}\\text{{ dB}}$."
))

# Q160: Pressure amplitude from intensity (Lecture 6-2 example)
# I = 1.00 W/m^2, rho = 1.20 kg/m^3, v = 343 m/s -> dP_max = sqrt(2*rho*v*I)
dP160 = math.sqrt(2 * 1.20 * 343 * 1.00)
questions.append(make_q(160, "Intensity & Pressure Amplitude", "Medium",
    r"At the threshold of pain, a sound wave in air ($\rho = 1.20\text{ kg/m}^3$, $v = 343\text{ m/s}$) has intensity $I = 1.00\text{ W/m}^2$. What is its pressure amplitude $\Delta P_{\max}$?",
    [r"$14.3\text{ Pa}$", r"$20.3\text{ Pa}$", r"$28.7\text{ Pa}$", r"$40.6\text{ Pa}$"],
    2,
    r"Use $I = \frac{(\Delta P_{\max})^2}{2\rho v} \implies \Delta P_{\max} = \sqrt{2\rho v I}$.",
    f"$\\Delta P_{{\\max}} = \\sqrt{{2(1.20)(343)(1.00)}} = {dP160:.1f}\\text{{ Pa}}$."
))

# Q161: Adding identical machines up to 90 dB (Book Ch6 P10)
# 1 machine = 80 dB. 90 dB requires 10 machines total -> can ADD 9 more machines!
questions.append(make_q(161, "Adding Identical Sources", "Medium",
    r"A single factory machine produces $80.0\text{ dB}$ at a workstation. How many *additional* identical machines can be turned on at the same distance without exceeding a $90.0\text{ dB}$ safety limit?",
    [r"$8$", r"$9$", r"$10$", r"$19$"],
    1,
    r"Find the total number of machines allowed for $+10\text{ dB}$, then subtract the $1$ machine already running.",
    r"$+10\text{ dB}$ corresponds to $10$ times the intensity ($10$ machines total). Since $1$ is already running, you can add $10 - 1 = 9$ more machines."
))

# Q162: Displacement wave from pressure wave (Sheet 6-1 Q5 & Q6)
# lambda = 0.100 m -> k = 62.83 rad/m, v = 343 m/s -> omega = 2.155e4 rad/s, dP_max = 0.200 Pa, rho = 1.20 kg/m^3 -> s_max
om162 = 343 * (2 * math.pi / 0.100)
s162 = 0.200 / (1.20 * 343 * om162) * 1e8 # x 10^-8 m
questions.append(make_q(162, "Pressure-Displacement Wave Link", "Medium",
    r"A sinusoidal sound wave in air ($\rho = 1.20\text{ kg/m}^3$, $v = 343\text{ m/s}$) has wavelength $\lambda = 0.100\text{ m}$ and pressure amplitude $\Delta P_{\max} = 0.200\text{ Pa}$. What is its displacement amplitude $s_{\max}$?",
    [r"$1.13 \times 10^{-8}\text{ m}$", r"$2.25 \times 10^{-8}\text{ m}$", r"$4.51 \times 10^{-8}\text{ m}$", r"$9.02 \times 10^{-8}\text{ m}$"],
    1,
    r"Find $\omega = 2\pi v / \lambda$, then $s_{\max} = \frac{\Delta P_{\max}}{\rho v \omega}$.",
    f"$\\omega = \\frac{{2\\pi(343)}}{{0.100}} = 2.155 \\times 10^4\\text{{ rad/s}}$. $s_{{\\max}} = \\frac{{0.200}}{{(1.20)(343)(2.155 \\times 10^4)}} = {s162:.2f} \\times 10^{{-8}}\\text{{ m}}$."
))

# Q163: Intensity ratio when pressure amplitude & frequency change
# I = (dP_max)^2 / (2 rho v) -> independent of frequency! If dP_max triples -> I increases by 9
questions.append(make_q(163, "Sound Intensity Ratio", "Medium",
    r"Two sound waves travel through the same air at the same temperature. Wave B has twice the frequency and three times the pressure amplitude of Wave A. What is the intensity ratio $I_B / I_A$?",
    [r"$6$", r"$9$", r"$18$", r"$36$"],
    1,
    r"Express intensity directly in terms of pressure amplitude: $I = \frac{(\Delta P_{\max})^2}{2\rho v}$.",
    r"Since $I = \frac{(\Delta P_{\max})^2}{2\rho v}$ does not depend explicitly on frequency for fixed $\Delta P_{\max}$, $\frac{I_B}{I_A} = \left(\frac{3}{1}\right)^2 = 9$."
))

# Exam-Hard (7): Q164-Q170
# Q164: Stone dropped in well (Book Ch6 P5)
# T_C = 10.0 C -> v = 331*sqrt(1 + 10/273) = 337.01 m/s; t_total = 2.00 s = sqrt(2h/g) + h/v
# Solve for h: let u = sqrt(h): u^2/v + sqrt(2/g)*u - 2.00 = 0
v164 = 331 * math.sqrt(1 + 10/273)
a_q = 1/v164
b_q = math.sqrt(2/g)
c_q = -2.00
u164 = (-b_q + math.sqrt(b_q**2 - 4*a_q*c_q)) / (2*a_q)
h164 = u164**2
questions.append(make_q(164, "Free Fall & Sound Travel", "Exam-Hard",
    r"A stone is dropped from rest into a deep well, and the splash is heard exactly $2.00\text{ s}$ later. If the air temperature is $10.0^\circ\text{C}$ ($g = 9.80\text{ m/s}^2$), what is the depth of the well?",
    [r"$16.5\text{ m}$", r"$18.5\text{ m}$", r"$19.6\text{ m}$", r"$21.4\text{ m}$"],
    1,
    r"Set $t_{\text{fall}} + t_{\text{sound}} = \sqrt{\frac{2h}{g}} + \frac{h}{v} = 2.00\text{ s}$ and solve the quadratic in $\sqrt{h}$.",
    f"$v = 331\\sqrt{{1 + 10/273}} = {v164:.1f}\\text{{ m/s}}$. Solving $\\frac{{h}}{{337.0}} + \\sqrt{{\\frac{{2h}}{{9.80}}}} = 2.00$ yields $\\sqrt{{h}} = {u164:.3f} \\implies h = {h164:.1f}\\text{{ m}}$."
))

# Q165: Blasting across saltwater inlet (Book Ch6 P6)
# v_air = 343 m/s, v_sea = 1530 m/s, dt = d/v_air - d/v_sea = 4.50 s -> d
d165 = 4.50 / (1/343 - 1/1530) / 1e3 # km
questions.append(make_q(165, "Two-Medium Sound Arrival", "Exam-Hard",
    r"An underwater blast occurs across a saltwater inlet ($v_{\text{sea}} = 1530\text{ m/s}$, $v_{\text{air}} = 343\text{ m/s}$). A diver hears the sound through the water $4.50\text{ s}$ before it arrives through the air. How wide is the inlet?",
    [r"$1.54\text{ km}$", r"$1.99\text{ km}$", r"$2.45\text{ km}$", r"$6.89\text{ km}$"],
    1,
    r"Write $\Delta t = \frac{d}{v_{\text{air}}} - \frac{d}{v_{\text{sea}}}$ and solve for $d$.",
    f"$d = \\frac{{\\Delta t}}{{1/v_{{\\text{{air}}}} - 1/v_{{\\text{{sea}}}}}} = \\frac{{4.50}}{{1/343 - 1/1530}} = {d165*1e3:.0f}\\text{{ m}} = {d165:.2f}\\text{{ km}}$."
))

# Q166: Train horn power from 50 dB at 10 km (Book Ch6 P12a)
# beta = 50 dB -> I = 1e-7 W/m^2 at r = 10000 m -> P = I * 4*pi*r^2
P166 = (1.0e-7) * 4 * math.pi * (10000**2)
questions.append(make_q(166, "Source Power from Decibels", "Exam-Hard",
    r"A train horn (treated as an isotropic point source) is measured at $50.0\text{ dB}$ by an observer $10.0\text{ km}$ away. What average acoustic power is emitted by the horn?",
    [r"$12.6\text{ W}$", r"$62.8\text{ W}$", r"$126\text{ W}$", r"$251\text{ W}$"],
    2,
    r"Convert $50.0\text{ dB}$ to $I = 1.0 \times 10^{-7}\text{ W/m}^2$, then use $P_{\text{avg}} = 4\pi r^2 I$.",
    f"$I = 10^{{-12}} \\times 10^5 = 1.0 \\times 10^{{-7}}\\text{{ W/m}}^2$. $P_{{\\text{{avg}}}} = 4\\pi(1.0 \\times 10^4)^2(1.0 \\times 10^{{-7}}) = {P166:.0f}\\text{{ W}}$."
))

# Q167: Distance ratio for 12 dB drop
# beta1 - beta2 = 20 log10(r2/r1) = 12 -> r2/r1 = 10^(12/20) = 10^0.6 = 3.98
r167 = 10**(12/20)
questions.append(make_q(167, "Decibel Distance Ratio", "Exam-Hard",
    r"By what factor $r_2 / r_1$ must your distance from an isotropic point sound source increase so that the sound intensity level drops by exactly $12.0\text{ dB}$?",
    [r"$2.00$", r"$3.98$", r"$6.00$", r"$15.8$"],
    1,
    r"Use $\Delta\beta = 20\log_{10}(r_2 / r_1)$.",
    f"$20\\log_{{10}}(r_2/r_1) = 12.0 \\implies r_2/r_1 = 10^{{0.60}} = {r167:.2f}$."
))

# Q168: Displacement amplitude ratio for two frequencies at same intensity
# I = 0.5 * rho * v * (2 pi f s_max)^2 -> for same I, s_max propto 1/f -> s_2 / s_1 = f_1 / f_2
questions.append(make_q(168, "Amplitude-Frequency Ratio", "Exam-Hard",
    r"Two sound waves in the same air have equal intensity $I$. Wave 1 has frequency $250\text{ Hz}$ and Wave 2 has frequency $1000\text{ Hz}$. What is the ratio of their displacement amplitudes, $s_{\max,1} / s_{\max,2}$?",
    [r"$1/4$", r"$1/2$", r"$2$", r"$4$"],
    3,
    r"From $I = \frac{1}{2}\rho v (2\pi f s_{\max})^2$, constant $I$ implies $f s_{\max} = \text{const}$.",
    r"Since $I \propto (f s_{\max})^2$, equal intensity means $\frac{s_{\max,1}}{s_{\max,2}} = \frac{f_2}{f_1} = \frac{1000}{250} = 4$."
))

# Q169: Sound intensity at 50 m from train horn (Book Ch6 P12b)
# 50 dB at 10 km -> at 50 m: beta2 = 50 + 20*log10(10000/50) = 50 + 20*log10(200)
b169 = 50 + 20 * math.log10(10000 / 50)
questions.append(make_q(169, "Decibel Scaling with Distance", "Exam-Hard",
    r"An isotropic train horn produces $50.0\text{ dB}$ at a distance of $10.0\text{ km}$. What sound intensity level is observed by someone standing $50.0\text{ m}$ from the horn?",
    [r"$73.0\text{ dB}$", r"$86.0\text{ dB}$", r"$96.0\text{ dB}$", r"$106\text{ dB}$"],
    2,
    r"Use $\beta_2 = \beta_1 + 20\log_{10}(r_1 / r_2)$ with $r_1 / r_2 = 200$.",
    f"$\\beta_2 = 50.0 + 20\\log_{{10}}(200) = 50.0 + 46.02 = {b169:.1f}\\text{{ dB}}$."
))

# Q170: Pressure amplitude ratio from decibel difference
# beta2 - beta1 = 20 dB -> I2/I1 = 100 -> dP2/dP1 = sqrt(100) = 10
questions.append(make_q(170, "Decibel & Pressure Ratio", "Exam-Hard",
    r"In the same room, Sound B is $20.0\text{ dB}$ louder than Sound A. What is the ratio of the pressure amplitude of Sound B to that of Sound A, $\Delta P_{\max,B} / \Delta P_{\max,A}$?",
    [r"$2$", r"$10$", r"$20$", r"$100$"],
    1,
    r"Recall $I \propto (\Delta P_{\max})^2$, so $\Delta\beta = 20\log_{10}(\Delta P_B / \Delta P_A)$.",
    r"$\Delta\beta = 20.0\text{ dB} \implies I_B/I_A = 10^2 = 100$. Since $I \propto (\Delta P_{\max})^2$, $\frac{\Delta P_B}{\Delta P_A} = \sqrt{100} = 10$."
))

assert len(questions) == 28
with open("artifacts/file_generation/ttl=63d/intermediate/qb/ch6.json", "w") as f:
    json.dump(questions, f, indent=2)
print("Ch 6 OK:", len(questions))
