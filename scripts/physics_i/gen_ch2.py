import json, math

def make_q(qid, topic, diff, q, opts, ans_idx, hint, sol):
    assert len(opts) == 4 and len(set(opts)) == 4, f"Duplicate/bad opts in Q{qid}: {opts}"
    assert 0 <= ans_idx <= 3
    return {
        "id": qid,
        "chapter": 2,
        "chapterName": "Chapter 2: Elastic Properties of Solids",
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

# Q26 (Direct): Young's modulus elongation
# F = 80*9.8 = 784 N, L = 5.0 m, d = 4.0 mm -> A = pi*(2e-3)^2, dL = 2.6 mm -> Y
Y26 = (80*g * 5.0) / (math.pi*(2e-3)**2 * 2.6e-3)
questions.append(make_q(26, "Young's Modulus", "Direct",
    r"A wire $5.0\text{ m}$ long and $4.0\text{ mm}$ in diameter supports a $80\text{ kg}$ load and stretches by $2.6\text{ mm}$. Find Young's modulus of the wire ($g = 9.8\text{ m/s}^2$).",
    [r"$1.20 \times 10^{11}\text{ Pa}$", r"$2.40 \times 10^{11}\text{ Pa}$", r"$3.00 \times 10^{10}\text{ Pa}$", r"$4.80 \times 10^{11}\text{ Pa}$"],
    0,
    r"Use $Y = \frac{F L_0}{A \Delta L}$ with $A = \pi (d/2)^2$ and $F = mg$.",
    f"$F = 80(9.8) = 784\\text{{ N}}$, $A = \\pi(2.0 \\times 10^{{-3}})^2 = 1.257 \\times 10^{{-5}}\\text{{ m}}^2$. $Y = \\frac{{784 \\times 5.0}}{{1.257 \\times 10^{{-5}} \\times 2.6 \\times 10^{{-3}}}} = {Y26:.2e}\\text{{ Pa}}$."
))

# Q27 (Direct): Compression of lead cube
# edge = 20 mm -> A = 4e-4 m^2, L0 = 0.02 m, F = 3000 N, Y = 1.6e10 Pa
dL27 = (3000 * 0.02) / (4e-4 * 1.6e10) * 1e6 # in um
questions.append(make_q(27, "Compressive Strain", "Direct",
    r"A lead cube $20\text{ mm}$ on each edge is compressed by a force of $3.0\text{ kN}$. Given $Y_{\text{lead}} = 1.6 \times 10^{10}\text{ Pa}$, by how much is the cube compressed?",
    [r"$9.38\;\mu\text{m}$", r"$18.8\;\mu\text{m}$", r"$4.69\;\mu\text{m}$", r"$93.8\;\mu\text{m}$"],
    0,
    r"Calculate $\Delta L = \frac{F L_0}{A Y}$ with $A = L_0^2$.",
    f"$A = (0.020)^2 = 4.0 \\times 10^{{-4}}\\text{{ m}}^2$. $\\Delta L = \\frac{{(3000)(0.020)}}{{(4.0 \\times 10^{{-4}})(1.6 \\times 10^{{10}})}} = {dL27:.2f}\\;\\mu\\text{{m}}$."
))

# Q28 (Direct): Ultimate tensile strength max load
# sigma = 5e8 Pa, d = 25 mm -> F = sigma * pi*(0.0125)^2
F28 = 5e8 * math.pi * (0.0125**2) / 1e3 # kN
questions.append(make_q(28, "Ultimate Strength", "Direct",
    r"The ultimate tensile strength of a steel rod is $5.0 \times 10^8\text{ Pa}$. What is the maximum tension a rod of diameter $25\text{ mm}$ can withstand?",
    [r"$123\text{ kN}$", r"$245\text{ kN}$", r"$491\text{ kN}$", r"$982\text{ kN}$"],
    1,
    r"Use $F_{\max} = \sigma_{\text{ult}} A = \sigma_{\text{ult}} \frac{\pi d^2}{4}$.",
    f"$A = \\pi(0.0125)^2 = 4.909 \\times 10^{{-4}}\\text{{ m}}^2$. $F_{{\\max}} = (5.0 \\times 10^8)(4.909 \\times 10^{{-4}}) = {F28:.0f}\\text{{ kN}}$."
))

# Q29 (Direct): Elongation ratio when length and diameter change
questions.append(make_q(29, "Elastic Scaling Ratios", "Direct",
    r"A load causes a wire to stretch by an amount $s$. If the same load is applied to a second wire of the same material with twice the length and twice the diameter, by how much does the second wire stretch?",
    [r"$s/4$", r"$s/2$", r"$s$", r"$2s$"],
    1,
    r"Recall $\Delta L \propto \frac{L}{d^2}$ for the same force and material.",
    r"$\frac{\Delta L_2}{\Delta L_1} = \frac{L_2}{L_1}\left(\frac{d_1}{d_2}\right)^2 = 2 \cdot \left(\frac{1}{2}\right)^2 = \frac{1}{2}$, so $\Delta L_2 = s/2$."
))

# Q30 (Direct): Elastic limit load ratio
questions.append(make_q(30, "Elastic Limit Ratios", "Direct",
    r"Wire 1 (length $L$, diameter $d$) can support a maximum load $F$ at its elastic limit. Wire 2, made of the same material, has length $3L$ and diameter $2d$. What maximum load can Wire 2 support at its elastic limit?",
    [r"$2F$", r"$4F$", r"$4F/3$", r"$F/4$"],
    1,
    r"The maximum load at the elastic limit depends only on cross-sectional area ($F_{\max} = \sigma_{\text{el}} A$), not length.",
    r"Since $F_{\max} = \sigma_{\text{el}} \frac{\pi d^2}{4}$ is independent of $L$, doubling $d$ quadruples the area: $F_2 = 4F$."
))

# Q31 (Direct): Shear displacement
# F = 50 N, h = 10 m, A = 1e-5 m^2, S = 2.5e10 Pa -> dx = F*h/(A*S)
dx31 = (50 * 10) / (1e-5 * 2.5e10) * 1e3 # mm
questions.append(make_q(31, "Shear Modulus", "Direct",
    r"A shearing force of $50\text{ N}$ is applied to an aluminum rod of length $10\text{ m}$, cross-sectional area $1.0 \times 10^{-5}\text{ m}^2$, and shear modulus $S = 2.5 \times 10^{10}\text{ Pa}$. What is the shear displacement $\Delta x$?",
    [r"$0.20\text{ mm}$", r"$2.0\text{ mm}$", r"$20\text{ mm}$", r"$0.50\text{ mm}$"],
    1,
    r"Use $S = \frac{F/A}{\Delta x / h} \implies \Delta x = \frac{F h}{A S}$.",
    f"$\\Delta x = \\frac{{(50)(10)}}{{(1.0 \\times 10^{{-5}})(2.5 \\times 10^{{10}})}} = 2.0 \\times 10^{{-3}}\\text{{ m}} = {dx31:.1f}\\text{{ mm}}$."
))

# Q32 (Direct): Bulk modulus volume decrease
# B = 1.3 GPa, dP = 1.8 MPa, V0 = 1.0 L = 1000 mL -> dV = V0 * dP / B
dV32 = 1000 * 1.8e6 / 1.3e9
questions.append(make_q(32, "Bulk Modulus", "Direct",
    r"The bulk modulus of kerosene is $1.3\text{ GPa}$. When a uniform pressure of $1.8\text{ MPa}$ is applied to $1.0\text{ L}$ of kerosene, by how much does its volume decrease?",
    [r"$0.72\text{ mL}$", r"$1.38\text{ mL}$", r"$2.34\text{ mL}$", r"$13.8\text{ mL}$"],
    1,
    r"Use $|\Delta V| = V_0 \frac{\Delta P}{B}$.",
    f"$|\\Delta V| = (1000\\text{{ mL}})\\frac{{1.8 \\times 10^6\\text{{ Pa}}}}{{1.3 \\times 10^9\\text{{ Pa}}}} = {dV32:.2f}\\text{{ mL}}$."
))

# Q33 (Direct): Concrete pillar max height
# weight density = 5e4 N/m^3, sigma_c = 1.7e7 Pa -> h = sigma / (rho g)
h33 = 1.7e7 / 5e4
questions.append(make_q(33, "Compressive Strength", "Direct",
    r"If $1.0\text{ m}^3$ of concrete weighs $5.0 \times 10^4\text{ N}$ and its compressive strength is $1.7 \times 10^7\text{ Pa}$, what is the tallest cylindrical concrete pillar that will not collapse under its own weight?",
    [r"$170\text{ m}$", r"$294\text{ m}$", r"$340\text{ m}$", r"$680\text{ m}$"],
    2,
    r"Stress at the base is $\sigma = \frac{W}{A} = (\rho g) h$.",
    f"$h_{{\\max}} = \\frac{{\\sigma_c}}{{\\rho g}} = \\frac{{1.7 \\times 10^7\\text{{ N/m}}^2}}{{5.0 \\times 10^4\\text{{ N/m}}^3}} = {h33:.0f}\\text{{ m}}$."
))

# Q34 (Direct): Work done stretching a wire
# F = 1.2 kN, dL = 2.5 mm -> W = 0.5 * F * dL
W34 = 0.5 * 1200 * 2.5e-3
questions.append(make_q(34, "Elastic Potential Energy", "Direct",
    r"A metal wire stretches elastically by $2.5\text{ mm}$ when a tensile force increases linearly from $0$ to $1.2\text{ kN}$. How much elastic work is done in stretching the wire?",
    [r"$0.75\text{ J}$", r"$1.50\text{ J}$", r"$3.00\text{ J}$", r"$6.00\text{ J}$"],
    1,
    r"Within the elastic limit, $W = \frac{1}{2} F \Delta L$.",
    f"$W = \\frac{{1}}{{2}} F \\Delta L = \\frac{{1}}{{2}}(1200\\text{{ N}})(2.5 \\times 10^{{-3}}\\text{{ m}}) = {W34:.2f}\\text{{ J}}$."
))

# Q35 (Direct): Poisson's ratio direct
# longitudinal strain = 2.0e-3, lateral strain = -6.0e-4 -> nu = 0.30
questions.append(make_q(35, "Poisson's Ratio", "Direct",
    r"A cylindrical brass rod of original length $1.50\text{ m}$ and diameter $20.0\text{ mm}$ stretches by $3.00\text{ mm}$ under tension while its diameter shrinks by $0.0120\text{ mm}$. What is Poisson's ratio $\nu$ for this brass?",
    [r"$0.15$", r"$0.25$", r"$0.30$", r"$0.40$"],
    2,
    r"Use $\nu = -\frac{\Delta d / d_0}{\Delta L / L_0}$.",
    r"$\epsilon_{\text{long}} = \frac{3.00\text{ mm}}{1500\text{ mm}} = 2.00 \times 10^{-3}$, $\epsilon_{\text{lat}} = \frac{-0.0120\text{ mm}}{20.0\text{ mm}} = -6.00 \times 10^{-4}$. Thus $\nu = -\frac{-6.00 \times 10^{-4}}{2.00 \times 10^{-3}} = 0.30$."
))

# Medium (11): Q36-Q46
# Q36: Minimum diameter of steel wire
# L = 18 m, dL = 9 mm, m = 380 kg, Y = 2.0e11 Pa -> d
A36 = (380 * g * 18) / (2.0e11 * 9e-3)
d36 = 2 * math.sqrt(A36 / math.pi) * 1e3 # mm
questions.append(make_q(36, "Young's Modulus Design", "Medium",
    r"Find the minimum diameter of an $18.0\text{ m}$ steel wire ($Y = 2.0 \times 10^{11}\text{ Pa}$) that will stretch no more than $9.0\text{ mm}$ when supporting a $380\text{ kg}$ load ($g = 9.8\text{ m/s}^2$).",
    [r"$3.45\text{ mm}$", r"$6.89\text{ mm}$", r"$9.75\text{ mm}$", r"$13.8\text{ mm}$"],
    1,
    r"Solve $A_{\min} = \frac{m g L_0}{Y \Delta L_{\max}}$, then $d = 2\sqrt{A/\pi}$.",
    f"$A_{{\\min}} = \\frac{{380(9.8)(18.0)}}{{(2.0 \\times 10^{{11}})(9.0 \\times 10^{{-3}})}} = 3.724 \\times 10^{{-5}}\\text{{ m}}^2$. $d = \\sqrt{{4A/\\pi}} = {d36:.2f}\\text{{ mm}}$."
))

# Q37: Maximum mass without exceeding elastic limit
# sigma = 1.8e8 Pa, d = 1.5 mm -> m = sigma * pi*(0.75e-3)^2 / 9.8
m37 = 1.8e8 * math.pi * (0.75e-3)**2 / g
questions.append(make_q(37, "Elastic Limit", "Medium",
    r"The elastic limit of aluminum is $1.8 \times 10^8\text{ Pa}$. What is the maximum mass that an aluminum wire of diameter $1.5\text{ mm}$ and length $50\text{ cm}$ can support without exceeding its elastic limit?",
    [r"$32.5\text{ kg}$", r"$64.9\text{ kg}$", r"$130\text{ kg}$", r"$16.2\text{ kg}$"],
    0,
    r"Set $m g / A = \sigma_{\text{el}}$ and solve for $m$.",
    f"$A = \\pi(0.75 \\times 10^{{-3}})^2 = 1.767 \\times 10^{{-6}}\\text{{ m}}^2$. $m_{{\\max}} = \\frac{{(1.8 \\times 10^8)(1.767 \\times 10^{{-6}})}}{{9.8}} = {m37:.1f}\\text{{ kg}}$."
))

# Q38: Punching square hole in steel sheet
# thickness t = 2.5 mm, side s = 6.0 mm -> shear area = 4*s*t, shear strength = 3.0e8 Pa
F38 = 3.0e8 * (4 * 6.0e-3 * 2.5e-3) / 1e3 # kN
questions.append(make_q(38, "Shear Strength (Punching)", "Medium",
    r"The shear strength of a $2.5\text{ mm}$ thick steel sheet is $3.0 \times 10^8\text{ Pa}$. What force is required to punch a $6.0\text{ mm} \times 6.0\text{ mm}$ square hole through the sheet?",
    [r"$7.2\text{ kN}$", r"$18\text{ kN}$", r"$27\text{ kN}$", r"$36\text{ kN}$"],
    1,
    r"The sheared area is the perimeter of the hole times the sheet thickness: $A_{\text{shear}} = 4 s t$.",
    f"$A_{{\\text{{shear}}}} = 4(6.0 \\times 10^{{-3}})(2.5 \\times 10^{{-3}}) = 6.0 \\times 10^{{-5}}\\text{{ m}}^2$. $F = (3.0 \\times 10^8)(6.0 \\times 10^{{-5}}) = {F38:.0f}\\text{{ kN}}$."
))

# Q39: Cube new volume under pressure
# edge = 2.0 cm -> V0 = 8.0 cm^3, B = 3.5e9 Pa, dP = 3.0e5 Pa -> V_final
dV39 = 8.0 * (3.0e5 / 3.5e9)
V39 = 8.0 - dV39
questions.append(make_q(39, "Bulk Modulus", "Medium",
    r"A cube with edges of exact length $2.00\text{ cm}$ is made of a material with bulk modulus $B = 3.5 \times 10^9\text{ Pa}$. When subjected to a hydrostatic pressure of $3.0 \times 10^5\text{ Pa}$, what is its new volume?",
    [r"$7.31\text{ cm}^3$", r"$7.99931\text{ cm}^3$", r"$8.00069\text{ cm}^3$", r"$7.9931\text{ cm}^3$"],
    1,
    r"Compute $\Delta V = -V_0 \Delta P / B$ and add to $V_0 = 8.0\text{ cm}^3$.",
    f"$\\Delta V = -8.0 \\times \\frac{{3.0 \\times 10^5}}{{3.5 \\times 10^9}} = -{dV39:.5f}\\text{{ cm}}^3$, so $V = 8.0 - 0.000686 = {V39:.5f}\\text{{ cm}}^3$."
))

# Q40: Rivets shear stress
# 8 rivets, d = 10 mm, F = 55 kN -> stress = F / (8 * pi*(5e-3)^2)
sig40 = 55e3 / (8 * math.pi * (5e-3)**2) / 1e6 # MPa
questions.append(make_q(40, "Shear Stress (Rivets)", "Medium",
    r"Two steel beams are joined by $8$ identical rivets, each $10\text{ mm}$ in diameter. If a tensile load of $55\text{ kN}$ is shared equally among the rivets in single shear, what is the shearing stress on each rivet?",
    [r"$43.8\text{ MPa}$", r"$87.5\text{ MPa}$", r"$175\text{ MPa}$", r"$700\text{ MPa}$"],
    1,
    r"Divide the total force by the combined cross-sectional area of all $8$ rivets.",
    f"$A_{{\\text{{total}}}} = 8 \\times \\pi(5.0 \\times 10^{{-3}})^2 = 6.283 \\times 10^{{-4}}\\text{{ m}}^2$. $\\tau = \\frac{{55 \\times 10^3}}{{6.283 \\times 10^{{-4}}}} = {sig40:.1f}\\text{{ MPa}}$."
))

# Q41: Work ratio for two wires
# Same F, same material, same L, d2 = 4 d1 -> W2 / W1 = dL2 / dL1 = 1/16
questions.append(make_q(41, "Elastic Work Ratio", "Medium",
    r"Wire A stretches by $1.0\text{ mm}$ under a force of $1.0\text{ kN}$. Wire B has the same material and length as Wire A, but $4$ times its diameter, and is subjected to the same $1.0\text{ kN}$ force. What is the ratio of elastic work $W_A / W_B$?",
    [r"$4$", r"$8$", r"$16$", r"$64$"],
    2,
    r"Since $W = \frac{1}{2} F \Delta L$ and $F$ is the same, $W_A/W_B = \Delta L_A / \Delta L_B = (d_B / d_A)^2$.",
    r"$\Delta L \propto 1/d^2$, so $\Delta L_B = \Delta L_A / 16$. Since $W = \frac{1}{2} F \Delta L$, $W_A / W_B = 16$."
))

# Q42: Pressure when water freezes in engine block
# dV/V = 0.09, B_ice = 2.0e9 Pa -> dP = B * 0.09 = 1.8e8 Pa
dP42 = 2.0e9 * 0.09 / 1e6 # MPa
questions.append(make_q(42, "Bulk Stress", "Medium",
    r"Water expands by $9.0\%$ in volume when it freezes. Taking the bulk modulus of ice as $2.0 \times 10^9\text{ Pa}$, what pressure increase would develop inside a rigid engine block if trapped water froze inside it?",
    [r"$18\text{ MPa}$", r"$180\text{ MPa}$", r"$222\text{ MPa}$", r"$1.8\text{ GPa}$"],
    1,
    r"Use $\Delta P = B |\Delta V / V_0|$ with $|\Delta V / V_0| = 0.090$.",
    f"$\\Delta P = (2.0 \\times 10^9\\text{{ Pa}})(0.090) = 1.8 \\times 10^8\\text{{ Pa}} = {dP42:.0f}\\text{{ MPa}}$."
))

# Q43: Cube edge length after compression
# edge = 2.0 cm, B = 4.7e5 Pa, dP = 2.0e5 Pa -> V_f = V0*(1 - dP/B), L_f = V_f^(1/3)
Vf43 = 8.0 * (1 - 2.0e5 / 4.7e5)
Lf43 = Vf43 ** (1/3)
questions.append(make_q(43, "Bulk Modulus & Geometry", "Medium",
    r"A rubber cube with $2.00\text{ cm}$ sides has bulk modulus $B = 4.7 \times 10^5\text{ Pa}$. When subjected to a uniform pressure of $2.0 \times 10^5\text{ Pa}$, what is the new length of each side?",
    [r"$1.15\text{ cm}$", r"$1.66\text{ cm}$", r"$1.85\text{ cm}$", r"$1.42\text{ cm}$"],
    1,
    r"Find $V_f = V_0 (1 - \Delta P / B)$ first, then take the cube root $L_f = V_f^{1/3}$.",
    f"$V_f = 8.0\\left(1 - \\frac{{2.0}}{{4.7}}\\right) = {Vf43:.3f}\\text{{ cm}}^3$. Thus $L_f = ({Vf43:.3f})^{{1/3}} = {Lf43:.2f}\\text{{ cm}}$."
))

# Q44: Thermal stress in clamped wire
# Y = 2.0e11 Pa, alpha = 1.2e-5 /C, A = 1e-6 m^2, dT = 15 C -> dF = Y*A*alpha*dT
dF44 = 2.0e11 * 1e-6 * 1.2e-5 * 15
questions.append(make_q(44, "Thermal Stress", "Medium",
    r"A steel wire ($Y = 2.0 \times 10^{11}\text{ Pa}$, $\alpha = 1.2 \times 10^{-5}\;^\circ\text{C}^{-1}$) of cross-sectional area $1.0 \times 10^{-6}\text{ m}^2$ is held taut between rigid supports. What is the change in tension if its temperature drops by $15^\circ\text{C}$?",
    [r"$18.0\text{ N}$", r"$24.0\text{ N}$", r"$36.0\text{ N}$", r"$72.0\text{ N}$"],
    2,
    r"Thermal strain is $\Delta L/L_0 = \alpha \Delta T$, so $\Delta F = Y A \alpha \Delta T$.",
    f"$\\Delta F = (2.0 \\times 10^{{11}})(1.0 \\times 10^{{-6}})(1.2 \\times 10^{{-5}})(15) = {dF44:.1f}\\text{{ N}}$."
))

# Q45: Circular hole punching vs bolt shearing ratio
# Bolt diameter d = 1.0 cm, plate thickness t = 0.50 cm -> F_punch / F_bolt = (pi*d*t) / (pi*d^2/4) = 4t/d = 2.0
questions.append(make_q(45, "Shear Force Ratio", "Medium",
    r"The same steel alloy is used for a cylindrical bolt of diameter $d = 1.00\text{ cm}$ and a plate of thickness $t = 0.50\text{ cm}$. What is the ratio of the force needed to punch a $1.00\text{ cm}$-diameter hole in the plate to the force needed to shear the bolt across its cross-section?",
    [r"$0.50$", r"$1.00$", r"$2.00$", r"$4.00$"],
    2,
    r"Compare the punch shear area $\pi d t$ with the bolt cross-sectional area $\frac{\pi d^2}{4}$.",
    r"$\frac{F_{\text{punch}}}{F_{\text{bolt}}} = \frac{\pi d t}{\pi d^2 / 4} = \frac{4t}{d} = \frac{4(0.50)}{1.00} = 2.00$."
))

# Q46: Maximum thickness for punch press
# F = 20 kN, square hole 1 cm -> perimeter = 4 cm = 0.04 m, tau = 70 MPa -> t = F / (tau * P)
t46 = 20e3 / (70e6 * 0.04) * 1e3 # mm
questions.append(make_q(46, "Shear Strength Design", "Medium",
    r"A punch press exerting $20\text{ kN}$ punches $1.0\text{ cm} \times 1.0\text{ cm}$ square holes in aluminum sheet (shear strength $70\text{ MPa}$). What is the maximum sheet thickness the press can punch?",
    [r"$3.57\text{ mm}$", r"$7.14\text{ mm}$", r"$14.3\text{ mm}$", r"$28.6\text{ mm}$"],
    1,
    r"Set $F = \tau_{\max} (4 s t)$ and solve for $t$.",
    f"$t_{{\\max}} = \\frac{{F}}{{4 s \\tau_{{\\max}}}} = \\frac{{20 \\times 10^3}}{{4(0.010)(70 \\times 10^6)}} = {t46:.2f}\\text{{ mm}}$."
))

# Exam-Hard (7): Q47-Q53
# Q47: Elevator cable max upward acceleration
# A = 2.5 cm^2 = 2.5e-4 m^2, m = 1000 kg, sigma_el = 3e8 Pa, max stress = 20% = 6e7 Pa
# T_max = 6e7 * 2.5e-4 = 15000 N; a = (T_max - mg)/m
T47 = 0.20 * 3e8 * 2.5e-4
a47 = (T47 - 1000 * g) / 1000
questions.append(make_q(47, "Dynamic Tensile Stress", "Exam-Hard",
    r"A steel cable of cross-sectional area $2.5\text{ cm}^2$ supports a $1000\text{ kg}$ elevator. The elastic limit of steel is $3.0 \times 10^8\text{ Pa}$. If the cable stress must not exceed $20\%$ of the elastic limit, what is the maximum upward acceleration of the elevator ($g = 9.8\text{ m/s}^2$)?",
    [r"$5.2\text{ m/s}^2$", r"$15.0\text{ m/s}^2$", r"$24.8\text{ m/s}^2$", r"$9.8\text{ m/s}^2$"],
    0,
    r"Find $T_{\max} = 0.20\,\sigma_{\text{el}} A$, then apply Newton's second law $T_{\max} - mg = ma$.",
    f"$T_{{\\max}} = (0.20)(3.0 \\times 10^8)(2.5 \\times 10^{{-4}}) = 15000\\text{{ N}}$. Then $a_{{\\max}} = \\frac{{T_{{\\max}} - mg}}{{m}} = \\frac{{15000 - 9800}}{{1000}} = {a47:.1f}\\text{{ m/s}}^2$."
))

# Q48: Midpoint pulled sideways (Sheet 2 Q4 style)
# L0 = 2.0 m, A = 1e-6 m^2, Y = 2.0e11 Pa, x = 5.0 mm = 5e-3 m
# dL approx 2*x^2 / L0 = 2*(25e-6)/2.0 = 2.5e-5 m; dF = Y*A*(dL/L0)
dL48 = 2 * (5e-3)**2 / 2.0
dF48 = 2.0e11 * 1e-6 * (dL48 / 2.0)
questions.append(make_q(48, "Geometric Elastic Elongation", "Exam-Hard",
    r"A steel wire of length $L_0 = 2.00\text{ m}$, cross-sectional area $1.0 \times 10^{-6}\text{ m}^2$, and $Y = 2.0 \times 10^{11}\text{ Pa}$ is held between two rigid supports. If its midpoint is pulled sideways by $x = 5.0\text{ mm}$ ($x \ll L_0$), what is the resulting increase in tension?",
    [r"$1.25\text{ N}$", r"$2.50\text{ N}$", r"$5.00\text{ N}$", r"$10.0\text{ N}$"],
    1,
    r"Use the small-deflection approximation $\Delta L \approx \frac{2x^2}{L_0}$ and $\Delta F = Y A \frac{\Delta L}{L_0}$.",
    f"$\\Delta L \\approx \\frac{{2x^2}}{{L_0}} = \\frac{{2(5.0 \\times 10^{{-3}})^2}}{{2.00}} = 2.50 \\times 10^{{-5}}\\text{{ m}}$. $\\Delta F = (2.0 \\times 10^{{11}})(1.0 \\times 10^{{-6}})\\frac{{2.50 \\times 10^{{-5}}}}{{2.00}} = {dF48:.2f}\\text{{ N}}$."
))

# Q49: Series composite wire (steel + copper) total elongation
# Steel: L1=2.0 m, Y1=2.0e11; Copper: L2=1.0 m, Y2=1.0e11; same A = 2.0e-6 m^2, F = 400 N
dL49 = (400 / 2.0e-6) * (2.0/2.0e11 + 1.0/1.0e11) * 1e3 # mm
questions.append(make_q(49, "Composite Wires in Series", "Exam-Hard",
    r"A $2.0\text{ m}$ steel wire ($Y_s = 2.0 \times 10^{11}\text{ Pa}$) is joined end-to-end with a $1.0\text{ m}$ copper wire ($Y_c = 1.0 \times 10^{11}\text{ Pa}$). Both have cross-sectional area $2.0 \times 10^{-6}\text{ m}^2$. When a $400\text{ N}$ load hangs from the bottom, what is the total elongation?",
    [r"$2.0\text{ mm}$", r"$3.0\text{ mm}$", r"$4.0\text{ mm}$", r"$6.0\text{ mm}$"],
    2,
    r"In series, both wires carry the same tension $F$ and total elongation is $\Delta L_s + \Delta L_c$.",
    f"$\\Delta L_s = \\frac{{(400)(2.0)}}{{(2.0 \\times 10^{{-6}})(2.0 \\times 10^{{11}})}} = 2.0\\text{{ mm}}$, $\\Delta L_c = \\frac{{(400)(1.0)}}{{(2.0 \\times 10^{{-6}})(1.0 \\times 10^{{11}})}} = 2.0\\text{{ mm}}$. Total $\\Delta L = {dL49:.1f}\\text{{ mm}}$."
))

# Q50: Parallel composite rods load sharing ratio
# Same length L, same elongation dL -> F1/F2 = (Y1 A1)/(Y2 A2)
# Steel Y=2.0e11, d=2 mm; Al Y=7.0e10, d=4 mm -> ratio = (20/7)*(1/4) = 5/7 = 0.714
r50 = (2.0e11 * (2**2)) / (7.0e10 * (4**2))
questions.append(make_q(50, "Composite Rods in Parallel", "Exam-Hard",
    r"A steel wire ($Y_s = 2.0 \times 10^{11}\text{ Pa}$, diameter $2.0\text{ mm}$) and an aluminum wire ($Y_a = 7.0 \times 10^{10}\text{ Pa}$, diameter $4.0\text{ mm}$) of equal length are connected in parallel so both stretch equally under a shared load. What is the ratio of the tension in steel to the tension in aluminum, $F_s / F_a$?",
    [r"$0.71$", r"$1.43$", r"$2.86$", r"$0.35$"],
    0,
    r"Equal length and equal elongation mean equal strain: $F = Y A \epsilon \implies F_s/F_a = (Y_s d_s^2)/(Y_a d_a^2)$.",
    f"$\\frac{{F_s}}{{F_a}} = \\frac{{Y_s d_s^2}}{{Y_a d_a^2}} = \\frac{{2.0 \\times 10^{{11}} \\times 2^2}}{{7.0 \\times 10^{{10}} \\times 4^2}} = \\frac{{5}}{{7}} \\approx {r50:.2f}$."
))

# Q51: Poisson's ratio + Young's modulus diameter decrease
# F = 10 kN, d0 = 10 mm, Y = 2.0e11 Pa, nu = 0.30 -> strain_long = F/(A*Y), dd = nu*strain_long*d0
A51 = math.pi * (5e-3)**2
eps51 = 10e3 / (A51 * 2.0e11)
dd51 = 0.30 * eps51 * 10e-3 * 1e6 # um
questions.append(make_q(51, "Poisson's Ratio & Stress", "Exam-Hard",
    r"A steel rod of diameter $10.0\text{ mm}$ ($Y = 2.0 \times 10^{11}\text{ Pa}$, Poisson's ratio $\nu = 0.30$) carries an axial tensile load of $10.0\text{ kN}$. By how much does its diameter decrease?",
    [r"$0.95\;\mu\text{m}$", r"$1.91\;\mu\text{m}$", r"$3.82\;\mu\text{m}$", r"$6.37\;\mu\text{m}$"],
    1,
    r"Compute $\epsilon_{\text{long}} = \frac{F}{A Y}$, then $|\Delta d| = \nu \epsilon_{\text{long}} d_0$.",
    f"$A = \\pi(5.0 \\times 10^{{-3}})^2 = 7.854 \\times 10^{{-5}}\\text{{ m}}^2$, $\\epsilon_{{\\text{{long}}}} = \\frac{{10^4}}{{7.854 \\times 10^{{-5}} \\times 2.0 \\times 10^{{11}}}} = 6.366 \\times 10^{{-4}}$. $|\\Delta d| = (0.30)(6.366 \\times 10^{{-4}})(10.0\\text{{ mm}}) = {dd51:.2f}\\;\\mu\\text{{m}}$."
))

# Q52: Elastic energy density ratio
# Energy density u = sigma^2 / (2Y). Same stress -> u1/u2 = Y2/Y1
questions.append(make_q(52, "Elastic Energy Density Ratio", "Exam-Hard",
    r"Two rods of different materials with Young's moduli $Y_1 = 2.1 \times 10^{11}\text{ Pa}$ and $Y_2 = 7.0 \times 10^{10}\text{ Pa}$ are subjected to the same tensile stress $\sigma$. What is the ratio of elastic potential energy stored per unit volume, $u_1 / u_2$?",
    [r"$1/3$", r"$3$", r"$1/9$", r"$9$"],
    0,
    r"Elastic energy per unit volume is $u = \frac{1}{2}\sigma \epsilon = \frac{\sigma^2}{2Y}$.",
    r"For equal stress $\sigma$, $u = \frac{\sigma^2}{2Y} \propto \frac{1}{Y}$. Thus $\frac{u_1}{u_2} = \frac{Y_2}{Y_1} = \frac{7.0 \times 10^{10}}{2.1 \times 10^{11}} = \frac{1}{3}$."
))

# Q53: Self-weight elongation of hanging uniform rod
# dL = (rho g L^2) / (2 Y). L = 200 m, rho = 7800 kg/m^3, Y = 2.0e11 Pa
dL53 = (7800 * g * 200**2) / (2 * 2.0e11) * 1e3 # mm
questions.append(make_q(53, "Self-Weight Elongation", "Exam-Hard",
    r"A uniform vertical steel cable of length $200\text{ m}$, density $7800\text{ kg/m}^3$, and $Y = 2.0 \times 10^{11}\text{ Pa}$ hangs freely under its own weight. Given that the average tension along the cable is half its total weight, find its elongation ($g = 9.8\text{ m/s}^2$).",
    [r"$3.82\text{ mm}$", r"$7.64\text{ mm}$", r"$15.3\text{ mm}$", r"$1.91\text{ mm}$"],
    1,
    r"Use $\Delta L = \frac{F_{\text{avg}} L}{A Y} = \frac{(\frac{1}{2}\rho A L g) L}{A Y} = \frac{\rho g L^2}{2Y}$.",
    f"$\\Delta L = \\frac{{\\rho g L^2}}{{2Y}} = \\frac{{(7800)(9.8)(200)^2}}{{2(2.0 \\times 10^{{11}})}} = {dL53:.2f}\\text{{ mm}}$."
))

assert len(questions) == 28
with open("artifacts/file_generation/ttl=63d/intermediate/qb/ch2.json", "w") as f:
    json.dump(questions, f, indent=2)
print("Ch 2 OK:", len(questions))
