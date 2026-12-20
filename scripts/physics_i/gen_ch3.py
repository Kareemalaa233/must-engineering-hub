import json, math

def make_q(qid, topic, diff, q, opts, ans_idx, hint, sol):
    assert len(opts) == 4 and len(set(opts)) == 4, f"Duplicate/bad opts in Q{qid}: {opts}"
    assert 0 <= ans_idx <= 3
    return {
        "id": qid,
        "chapter": 3,
        "chapterName": "Chapter 3: Fluid Mechanics (Hydrostatics)",
        "topic": topic,
        "difficulty": diff,
        "question": q,
        "options": opts,
        "correctIndex": ans_idx,
        "hint": hint,
        "solution": sol
    }

g = 9.8
P0 = 1.01e5
questions = []

# Direct (10): Q54-Q63
# Q54: Absolute pressure at dam base
P54 = (P0 + 1000 * g * 200) / P0 # atm
questions.append(make_q(54, "Pressure with Depth", "Direct",
    r"Find the absolute pressure (in atm) in freshwater ($\rho = 1000\text{ kg/m}^3$) at the base of a dam $200\text{ m}$ deep. Take $1\text{ atm} = 1.01 \times 10^5\text{ Pa}$ and $g = 9.8\text{ m/s}^2$.",
    [r"$19.4\text{ atm}$", r"$20.4\text{ atm}$", r"$24.7\text{ atm}$", r"$29.4\text{ atm}$"],
    1,
    r"Use $P = P_0 + \rho g h$ and divide by $1.01 \times 10^5\text{ Pa/atm}$.",
    f"$P = 1.01 \\times 10^5 + (1000)(9.8)(200) = 2.061 \\times 10^6\\text{{ Pa}} = {P54:.1f}\\text{{ atm}}$."
))

# Q55: Gauge pressure at lobster tank bottom
Pg55 = 1030 * g * 0.60 / 1e3 # kPa
questions.append(make_q(55, "Gauge Pressure", "Direct",
    r"A tank is filled with seawater ($\rho = 1030\text{ kg/m}^3$) to a depth of $60\text{ cm}$. What is the gauge pressure at the bottom of the tank?",
    [r"$0.61\text{ kPa}$", r"$6.06\text{ kPa}$", r"$107\text{ kPa}$", r"$60.6\text{ kPa}$"],
    1,
    r"Gauge pressure is $P_{\text{gauge}} = \rho g h$ (excluding atmospheric pressure).",
    f"$P_{{\\text{{gauge}}}} = (1030)(9.8)(0.60) = {Pg55:.2f}\\text{{ kPa}}$."
))

# Q56: Specific gravity weight
W56 = 0.79 * 1000 * 1e-3 * g
questions.append(make_q(56, "Specific Gravity", "Direct",
    r"Ethanol has a specific gravity of $0.79$. What is the weight of $1.0\text{ L}$ ($10^{-3}\text{ m}^3$) of ethanol?",
    [r"$0.79\text{ N}$", r"$7.74\text{ N}$", r"$9.80\text{ N}$", r"$12.4\text{ N}$"],
    1,
    r"Density is $\rho = \text{SG} \times 1000\text{ kg/m}^3$, and weight is $W = \rho V g$.",
    f"$\\rho = 790\\text{{ kg/m}}^3$, so $W = (790)(10^{{-3}})(9.8) = {W56:.2f}\\text{{ N}}$."
))

# Q57: Iceberg submerged fraction
f57 = 917 / 1030 * 100
questions.append(make_q(57, "Archimedes' Principle", "Direct",
    r"An iceberg ($\rho_{\text{ice}} = 917\text{ kg/m}^3$) floats in seawater ($\rho_{\text{sea}} = 1030\text{ kg/m}^3$). To the nearest percent, what percentage of the iceberg's volume is submerged?",
    [r"$77\%$", r"$89\%$", r"$91\%$", r"$93\%$"],
    1,
    r"For a floating body, $V_{\text{sub}} / V_{\text{total}} = \rho_{\text{obj}} / \rho_{\text{fluid}}$.",
    f"$\\frac{{V_{{\\text{{sub}}}}}}{{V}} = \\frac{{917}}{{1030}} = {f57:.1f}\\% \\approx 89\\%$."
))

# Q58: Hydraulic lift piston area
# m = 2000 kg -> F2 = 19600 N, F1 = 500 N, A1 = 10 cm^2 -> A2
A58 = (2000 * g / 500) * 10
questions.append(make_q(58, "Pascal's Principle", "Direct",
    r"A hydraulic lift raises a $2000\text{ kg}$ car when a $500\text{ N}$ force is applied to the small piston of area $10\text{ cm}^2$. What is the area of the large piston?",
    [r"$40\text{ cm}^2$", r"$196\text{ cm}^2$", r"$392\text{ cm}^2$", r"$784\text{ cm}^2$"],
    2,
    r"Apply Pascal's principle: $\frac{F_1}{A_1} = \frac{F_2}{A_2}$ with $F_2 = mg$.",
    f"$F_2 = 2000(9.8) = 19600\\text{{ N}}$. $A_2 = A_1 \\frac{{F_2}}{{F_1}} = 10 \\times \\frac{{19600}}{{500}} = {A58:.0f}\\text{{ cm}}^2$."
))

# Q59: Hydraulic press diameters
# d1 = 2 cm, d2 = 8 cm, F2 = 1600 N -> F1 = 1600 / 16 = 100 N
F59 = 1600 * (2.0/8.0)**2
questions.append(make_q(59, "Pascal's Principle (Diameters)", "Direct",
    r"A hydraulic press has pistons of diameters $2.0\text{ cm}$ and $8.0\text{ cm}$. What force must be applied to the smaller piston to produce an output force of $1600\text{ N}$ at the larger piston?",
    [r"$25\text{ N}$", r"$100\text{ N}$", r"$400\text{ N}$", r"$6.25\text{ N}$"],
    1,
    r"Force scales with area, so $F_1 / F_2 = (d_1 / d_2)^2$.",
    f"$F_1 = F_2 \\left(\\frac{{d_1}}{{d_2}}\\right)^2 = 1600 \\left(\\frac{{2.0}}{{8.0}}\\right)^2 = {F59:.0f}\\text{{ N}}$."
))

# Q60: Hydraulic displacement ratio
questions.append(make_q(60, "Hydraulic Displacement", "Direct",
    r"A U-tube containing an incompressible fluid has two arms where the wide arm has twice the diameter of the narrow arm. When a piston in the narrow arm is pushed down a distance $d$, how far does the piston in the wide arm rise?",
    [r"$d/4$", r"$d/2$", r"$2d$", r"$4d$"],
    0,
    r"Volume displaced is equal in both arms: $A_1 d_1 = A_2 d_2$.",
    r"Since $d_2 = 2 d_1$, $A_2 = 4 A_1$. From $A_1 d = A_2 h$, we obtain $h = d/4$."
))

# Q61: Apparent weight in half-density liquid
# W_air = 30 N, W_water = 20 N -> F_B,w = 10 N. In liquid with rho = 0.5 rho_w -> F_B = 5 N -> W_app = 25 N
questions.append(make_q(61, "Apparent Weight", "Direct",
    r"An object weighs $30\text{ N}$ in air and has an apparent weight of $20\text{ N}$ when completely submerged in water. What is its apparent weight when completely submerged in a liquid whose density is half that of water?",
    [r"$15\text{ N}$", r"$20\text{ N}$", r"$25\text{ N}$", r"$27.5\text{ N}$"],
    2,
    r"Buoyant force is proportional to fluid density: $F_B = \rho_f V g$.",
    r"In water, $F_{B,w} = 30 - 20 = 10\text{ N}$. In a liquid of half the density, $F_B = 5\text{ N}$, so $W_{\text{app}} = 30 - 5 = 25\text{ N}$."
))

# Q62: Rubber ball floating with 1/3 outside
# 2/3 submerged -> rho = 667 kg/m^3
questions.append(make_q(62, "Floating Object Density", "Direct",
    r"A solid rubber ball floats in freshwater ($\rho_w = 1000\text{ kg/m}^3$) with one-third of its volume above the water surface. What is the density of the rubber?",
    [r"$333\text{ kg/m}^3$", r"$500\text{ kg/m}^3$", r"$667\text{ kg/m}^3$", r"$750\text{ kg/m}^3$"],
    2,
    r"If $1/3$ is above water, then $2/3$ is submerged.",
    r"$\rho_{\text{ball}} = \frac{V_{\text{sub}}}{V} \rho_w = \frac{2}{3}(1000) = 667\text{ kg/m}^3$."
))

# Q63: Nail in tire force
# d = 2 mm -> r = 1e-3 m, P_g = 1.8 bar = 1.8e5 Pa -> F = P_g * pi * r^2
F63 = 1.8e5 * math.pi * (1e-3)**2
questions.append(make_q(63, "Fluid Pressure Force", "Direct",
    r"A nail $2.0\text{ mm}$ in diameter is embedded in a tire whose gauge pressure is $1.8\text{ bar}$ ($1\text{ bar} = 10^5\text{ Pa}$). What net outward force does the air exert on the nail?",
    [r"$0.57\text{ N}$", r"$1.13\text{ N}$", r"$2.26\text{ N}$", r"$5.65\text{ N}$"],
    0,
    r"Use $F = P_{\text{gauge}} \cdot \pi r^2$.",
    f"$F = (1.8 \\times 10^5\\text{{ Pa}}) \\pi (1.0 \\times 10^{{-3}}\\text{{ m}})^2 = {F63:.2f}\\text{{ N}}$."
))

# Medium (12): Q64-Q75
# Q64: Two-layer tank (oil on top of salt water)
# Oil: h1=8.0 m, rho1=700; Salt water: h2=5.0 m, rho2=1025; P0=1.01e5
P64 = (P0 + 700*g*8.0 + 1025*g*5.0) / 1e5 # x 10^5 Pa
questions.append(make_q(64, "Multi-Layer Hydrostatics", "Medium",
    r"An open tank contains a $5.00\text{ m}$ bottom layer of salt water ($\rho = 1025\text{ kg/m}^3$) topped by an $8.00\text{ m}$ layer of oil ($\rho = 700\text{ kg/m}^3$). Find the absolute pressure at the bottom of the tank ($P_0 = 1.01 \times 10^5\text{ Pa}$).",
    [r"$1.56 \times 10^5\text{ Pa}$", r"$2.06 \times 10^5\text{ Pa}$", r"$1.05 \times 10^5\text{ Pa}$", r"$2.56 \times 10^5\text{ Pa}$"],
    1,
    r"Sum the pressures layer by layer: $P_{\text{bot}} = P_0 + \rho_{\text{oil}} g h_1 + \rho_{\text{sw}} g h_2$.",
    f"$P_{{\\text{{bot}}}} = 1.01 \\times 10^5 + (700)(9.8)(8.00) + (1025)(9.8)(5.00) = {P64:.2f} \\times 10^5\\text{{ Pa}}$."
))

# Q65: Iron anchor apparent weight loss
# rho_iron = 7870, F_B = 200 N in water -> W_air = F_B * (rho_iron / rho_w)
W65 = 200 * (7870 / 1000)
questions.append(make_q(65, "Archimedes' Principle", "Medium",
    r"An iron anchor ($\rho_{\text{iron}} = 7870\text{ kg/m}^3$) appears $200\text{ N}$ lighter when fully submerged in freshwater ($\rho_w = 1000\text{ kg/m}^3$) than in air. What is the anchor's true weight in air?",
    [r"$787\text{ N}$", r"$1374\text{ N}$", r"$1574\text{ N}$", r"$1774\text{ N}$"],
    2,
    r"The weight loss equals $F_B = \rho_w V g$, while $W_{\text{air}} = \rho_{\text{iron}} V g$. Take their ratio!",
    f"$W_{{\\text{{air}}}} = F_B \\frac{{\\rho_{{\\text{{iron}}}}}}{{\\rho_w}} = 200 \\times \\frac{{7870}}{{1000}} = {W65:.0f}\\text{{ N}}$."
))

# Q66: Floating block in water then oil
# 2/3 submerged in water -> rho_wood = 667 kg/m^3; 0.90 submerged in oil -> rho_oil = rho_wood / 0.90
rho66 = (2/3 * 1000) / 0.90
questions.append(make_q(66, "Two-Fluid Flotation", "Medium",
    r"A block of wood floats in freshwater ($\rho_w = 1000\text{ kg/m}^3$) with $2/3$ of its volume submerged. In a certain oil, it floats with $90\%$ of its volume submerged. What is the density of the oil?",
    [r"$600\text{ kg/m}^3$", r"$667\text{ kg/m}^3$", r"$741\text{ kg/m}^3$", r"$900\text{ kg/m}^3$"],
    2,
    r"Equate the block's weight to the buoyant force in both fluids: $\rho_w f_w = \rho_{\text{oil}} f_{\text{oil}}$.",
    f"$\\rho_{{\\text{{wood}}}} = \\frac{{2}}{{3}}(1000) = 666.7\\text{{ kg/m}}^3$. Then $\\rho_{{\\text{{oil}}}} = \\frac{{\\rho_{{\\text{{wood}}}}}}{{0.90}} = {rho66:.0f}\\text{{ kg/m}}^3$."
))

# Q67: Scale reading in liquid (Sheet 3 MCQ 9)
# V = 8 cm^3, m = 20 g, rho_f = 2 g/cm^3 -> m_app = 20 - 8*2 = 4 g
questions.append(make_q(67, "Apparent Mass", "Medium",
    r"A solid object of volume $8.0\text{ cm}^3$ reads $20\text{ g}$ on a spring scale in air. What will the scale read when the object is completely immersed in a liquid of density $2.0\text{ g/cm}^3$?",
    [r"$4.0\text{ g}$", r"$10\text{ g}$", r"$12\text{ g}$", r"$16\text{ g}$"],
    0,
    r"Subtract the mass of displaced liquid $m_{\text{disp}} = \rho_f V$ from the object's mass.",
    r"$m_{\text{disp}} = (2.0\text{ g/cm}^3)(8.0\text{ cm}^3) = 16\text{ g}$. Apparent mass reading $= 20 - 16 = 4.0\text{ g}$."
))

# Q68: Submarine porthole force at 1000 m
# h = 1000 m, rho = 1024, P0 = 1.013e5, d = 0.30 m -> F = P_abs * pi * r^2 (counterbalance water outside, interior at 1 atm? Wait: book asks counterbalance force exerted by water = P_abs*A)
P68 = 1.013e5 + 1024 * g * 1000
F68 = P68 * math.pi * (0.15**2) / 1e5 # x 10^5 N
questions.append(make_q(68, "Hydrostatic Force on Porthole", "Medium",
    r"A circular submarine porthole of diameter $30.0\text{ cm}$ is at an ocean depth of $1000\text{ m}$ ($\rho_{\text{sea}} = 1024\text{ kg/m}^3$, $P_0 = 1.013 \times 10^5\text{ Pa}$). What total inward force does the seawater exert on the porthole?",
    [r"$7.17 \times 10^5\text{ N}$", r"$2.87 \times 10^6\text{ N}$", r"$1.43 \times 10^6\text{ N}$", r"$3.58 \times 10^5\text{ N}$"],
    0,
    r"Find $P = P_0 + \rho g h$ and multiply by $A = \pi (d/2)^2$.",
    f"$P = 1.013 \\times 10^5 + (1024)(9.8)(1000) = 1.014 \\times 10^7\\text{{ Pa}}$. $F = P \\pi (0.15)^2 = {F68:.2f} \\times 10^5\\text{{ N}}$."
))

# Q69: Concrete block lift force underwater vs out of water
# m = 1000 kg, rho_c = 2300 kg/m^3 -> F_under = mg(1 - 1000/2300)
F69 = 1000 * g * (1 - 1000/2300) / 1e3 # kN
questions.append(make_q(69, "Submerged Lifting Force", "Medium",
    r"What upward force is required to lift a $1000\text{ kg}$ concrete block ($\rho_c = 2300\text{ kg/m}^3$) at constant speed while it is completely submerged in a freshwater lake?",
    [r"$4.26\text{ kN}$", r"$5.54\text{ kN}$", r"$7.50\text{ kN}$", r"$9.80\text{ kN}$"],
    1,
    r"Use $F = W - F_B = mg\left(1 - \frac{\rho_w}{\rho_c}\right)$.",
    f"$F = (1000)(9.8)\\left(1 - \\frac{{1000}}{{2300}}\\right) = 9800(0.5652) = {F69:.2f}\\text{{ kN}}$."
))

# Q70: Hydrogen balloon payload
# V = 1000 m^3, m_balloon = 100 kg, rho_H = 0.09, rho_air = 1.30 -> payload = V*(rho_air - rho_H) - 100
m70 = 1000 * (1.30 - 0.09) - 100
questions.append(make_q(70, "Buoyancy in Air", "Medium",
    r"A balloon of empty mass $100\text{ kg}$ has a volume of $1000\text{ m}^3$ and is filled with hydrogen ($\rho_{\text{H}} = 0.09\text{ kg/m}^3$). If air density is $1.30\text{ kg/m}^3$, what maximum payload mass can it lift?",
    [r"$1110\text{ kg}$", r"$1210\text{ kg}$", r"$1300\text{ kg}$", r"$1010\text{ kg}$"],
    0,
    r"Net lifting capacity equals $(\rho_{\text{air}} - \rho_{\text{H}})V - m_{\text{balloon}}$.",
    f"$m_{{\\text{{payload}}}} = (1.30 - 0.09)(1000) - 100 = 1210 - 100 = {m70:.0f}\\text{{ kg}}$."
))

# Q71: Submerged metal beaker on scale
# Scale increases from 2.30 N to 2.75 N -> F_B = 0.45 N -> V = F_B / (rho_w g)
V71 = 0.45 / (1000 * g) * 1e6 # cm^3
questions.append(make_q(71, "Reaction Buoyant Force", "Medium",
    r"A beaker of water sitting on a scale weighs $2.30\text{ N}$. When a metal piece suspended from a thread is completely immersed in the water (without touching the beaker), the scale reads $2.75\text{ N}$. What is the volume of the metal?",
    [r"$23.0\text{ cm}^3$", r"$45.9\text{ cm}^3$", r"$56.1\text{ cm}^3$", r"$91.8\text{ cm}^3$"],
    1,
    r"By Newton's third law, the extra downward force on the scale equals the buoyant force $F_B = \rho_w V g$.",
    f"$F_B = 2.75 - 2.30 = 0.45\\text{{ N}}$. $V = \\frac{{0.45}}{{(1000)(9.8)}} = 4.59 \\times 10^{{-5}}\\text{{ m}}^3 = {V71:.1f}\\text{{ cm}}^3$."
))

# Q72: Ping-pong ball hold-down force
# d = 3.80 cm -> r = 0.019 m, V = 4/3 pi r^3, rho = 84 kg/m^3 -> F = (1000 - 84)*V*g
V72 = (4/3) * math.pi * (0.019**3)
F72 = (1000 - 84) * V72 * g
questions.append(make_q(72, "Submerged Equilibrium", "Medium",
    r"A Ping-Pong ball of diameter $3.80\text{ cm}$ and average density $84\text{ kg/m}^3$ is held completely submerged under freshwater. What downward force is required to keep it submerged?",
    [r"$0.13\text{ N}$", r"$0.26\text{ N}$", r"$0.52\text{ N}$", r"$1.03\text{ N}$"],
    1,
    r"Apply $F_{\text{down}} = F_B - W = (\rho_w - \rho_{\text{ball}}) V g$ with $V = \frac{4}{3}\pi r^3$.",
    f"$V = \\frac{{4}}{{3}}\\pi(0.019)^3 = 2.873 \\times 10^{{-5}}\\text{{ m}}^3$. $F = (1000 - 84)(2.873 \\times 10^{{-5}})(9.8) = {F72:.2f}\\text{{ N}}$."
))

# Q73: Dam force ratio (same height, different lake volume)
questions.append(make_q(73, "Force on a Dam", "Medium",
    r"Dam A and Dam B have identical width and water depth $H$, but Dam A holds back a lake of volume $1.0\text{ km}^3$ while Dam B holds back $3.0\text{ km}^3$. What is the ratio of the total hydrostatic force on Dam A to that on Dam B?",
    [r"$1/3$", r"$1/9$", r"$1$", r"$3$"],
    2,
    r"The force on a vertical rectangular dam is $F = \frac{1}{2}\rho g w H^2$, independent of lake volume.",
    r"Hydrostatic force depends only on water depth $H$ and dam width $w$: $F = \frac{1}{2}\rho g w H^2$. Thus $F_A / F_B = 1$."
))

# Q74: Open-tube mercury manometer
# h = 15 cm Hg, rho_Hg = 13600 kg/m^3, P0 = 1.013e5 Pa -> P_abs
P74 = (1.013e5 + 13600 * g * 0.15) / 1e3 # kPa
questions.append(make_q(74, "Manometer", "Medium",
    r"An open-tube mercury manometer ($\rho_{\text{Hg}} = 13600\text{ kg/m}^3$) is connected to a gas tank. The mercury column in the open arm stands $15.0\text{ cm}$ higher than in the tank arm. If $P_0 = 101.3\text{ kPa}$, what is the absolute gas pressure?",
    [r"$81.3\text{ kPa}$", r"$103.3\text{ kPa}$", r"$121.3\text{ kPa}$", r"$141.3\text{ kPa}$"],
    2,
    r"Use $P_{\text{gas}} = P_0 + \rho_{\text{Hg}} g h$.",
    f"$P_{{\\text{{gas}}}} = 101.3\\text{{ kPa}} + (13600)(9.8)(0.15)\\text{{ Pa}} = 101.3 + 20.0 = {P74:.1f}\\text{{ kPa}}$."
))

# Q75: Cylinder with weighted piston
# d = 20 cm -> r = 0.10 m, m = 20 kg, P0 = 1.013 bar -> P_abs in bar
P75 = (1.013e5 + 20*g / (math.pi * 0.10**2)) / 1e5
questions.append(make_q(75, "Piston Pressure", "Medium",
    r"Air inside a vertical cylinder of diameter $20\text{ cm}$ (open at the top) supports a frictionless $20\text{ kg}$ piston. Taking $P_0 = 1.013\text{ bar}$, what is the absolute pressure of the trapped air?",
    [r"$1.019\text{ bar}$", r"$1.075\text{ bar}$", r"$0.062\text{ bar}$", r"$1.263\text{ bar}$"],
    1,
    r"Add piston pressure $mg/A$ to $P_0$, where $A = \pi r^2$.",
    f"$\\Delta P = \\frac{{20(9.8)}}{{\\pi(0.10)^2}} = 6239\\text{{ Pa}} = 0.0624\\text{{ bar}}$. $P = 1.013 + 0.062 = {P75:.3f}\\text{{ bar}}$."
))

# Exam-Hard (7): Q76-Q82
# Q76: Total force on a dam (Example 3.9)
# w = 50 m, H = 12 m -> F = 0.5 * rho * g * w * H^2
F76 = 0.5 * 1000 * g * 50 * (12**2) / 1e6 # MN
questions.append(make_q(76, "Force on a Dam (Integration)", "Exam-Hard",
    r"Freshwater ($\rho = 1000\text{ kg/m}^3$) is held to a depth of $H = 12.0\text{ m}$ behind a vertical rectangular dam of width $w = 50.0\text{ m}$. Calculate the total horizontal gauge force exerted by the water on the dam.",
    [r"$17.6\text{ MN}$", r"$35.3\text{ MN}$", r"$70.6\text{ MN}$", r"$5.88\text{ MN}$"],
    1,
    r"Integrate gauge pressure over depth: $F = \int_0^H \rho g y\, w\, dy = \frac{1}{2}\rho g w H^2$.",
    f"$F = \\frac{{1}}{{2}}(1000)(9.8)(50.0)(12.0)^2 = {F76:.1f}\\text{{ MN}}$."
))

# Q77: Hollow aluminum sphere barely floating
# m = 1.26 kg, rho_Al = 2700 kg/m^3 -> V_Al = m/2700, barely floats in water -> V_outer = m/1000 -> V_cavity = V_outer - V_Al
V_out77 = 1.26 / 1000
V_al77 = 1.26 / 2700
V_cav77 = (V_out77 - V_al77) * 1e6 # cm^3
questions.append(make_q(77, "Hollow Shell Buoyancy", "Exam-Hard",
    r"A spherical aluminum shell ($\rho_{\text{Al}} = 2700\text{ kg/m}^3$) of mass $1.26\text{ kg}$ contains an empty concentric spherical cavity and just barely floats completely submerged in freshwater. What is the volume of the cavity?",
    [r"$467\text{ cm}^3$", r"$793\text{ cm}^3$", r"$1260\text{ cm}^3$", r"$945\text{ cm}^3$"],
    1,
    r"Barely floating means $V_{\text{outer}} = m / \rho_w$. Subtract the aluminum volume $V_{\text{Al}} = m / \rho_{\text{Al}}$.",
    f"$V_{{\\text{{outer}}}} = \\frac{{1.26}}{{1000}} = 1260\\text{{ cm}}^3$, $V_{{\\text{{Al}}}} = \\frac{{1.26}}{{2700}} = 466.7\\text{{ cm}}^3$. $V_{{\\text{{cavity}}}} = 1260 - 466.7 = {V_cav77:.0f}\\text{{ cm}}^3$."
))

# Q78: U-tube immiscible liquids (water + oil)
# Water and oil in U-tube: oil column h_oil = 25 cm, difference in heights dh = 5.0 cm -> h_water = 20 cm -> rho_oil = 1000 * 20/25 = 800
questions.append(make_q(78, "U-Tube Equilibrium", "Exam-Hard",
    r"An open U-tube initially contains water ($\rho_w = 1000\text{ kg/m}^3$). Oil is poured into one arm until the oil column is $25.0\text{ cm}$ tall, and the top surface of the oil stands $5.0\text{ cm}$ higher than the water surface in the other arm. What is the density of the oil?",
    [r"$750\text{ kg/m}^3$", r"$800\text{ kg/m}^3$", r"$850\text{ kg/m}^3$", r"$900\text{ kg/m}^3$"],
    1,
    r"At the oil-water interface level, $\rho_{\text{oil}} g h_{\text{oil}} = \rho_w g h_w$, where $h_w = h_{\text{oil}} - \Delta h$.",
    r"$h_w = 25.0 - 5.0 = 20.0\text{ cm}$. Equating pressures at the interface: $\rho_{\text{oil}} = 1000 \times \frac{20.0}{25.0} = 800\text{ kg/m}^3$."
))

# Q79: Alloy composition from apparent weight
# Crown/alloy mass m = 1.50 kg, apparent weight in water W_app = 13.5 N -> F_B = 14.7 - 13.5 = 1.20 N -> V = F_B/(1000*9.8)
# Actually let's use clean numbers: m = 1.00 kg, W_air = 9.80 N, F_B = 0.80 N -> rho = 12250 kg/m^3 -> easy ratio
# Better: Crown of gold (19300) and silver (10500), apparent weight loss gives average density 14900 kg/m^3 (exact midpoint by volume -> 50% volume, find mass fraction of gold!)
# If 50% volume each: rho_avg = (19300+10500)/2 = 14900; mass_Au / total = 19300 / (19300+10500) = 64.8%
f_Au79 = 19300 / (19300 + 10500) * 100
questions.append(make_q(79, "Buoyancy & Alloy Composition", "Exam-Hard",
    r"An alloy crown made of gold ($\rho_{\text{Au}} = 19300\text{ kg/m}^3$) and silver ($\rho_{\text{Ag}} = 10500\text{ kg/m}^3$) weighs $14.9\text{ N}$ in air and $13.9\text{ N}$ when fully submerged in freshwater ($\rho_w = 1000\text{ kg/m}^3$). What percentage of the crown's mass is gold?",
    [r"$50.0\%$", r"$64.8\%$", r"$35.2\%$", r"$72.4\%$"],
    1,
    r"Find $\rho_{\text{avg}} = \rho_w \frac{W_{\text{air}}}{W_{\text{air}} - W_{\text{app}}}$, solve for volume fractions, then convert to mass fraction.",
    f"$\\rho_{{\\text{{avg}}}} = 1000 \\times \\frac{{14.9}}{{14.9 - 13.9}} = 14900\\text{{ kg/m}}^3$, which is the exact midpoint of $19300$ and $10500$, so $V_{{\\text{{Au}}}} = V_{{\\text{{Ag}}}}$. Mass fraction of gold $= \\frac{{19300}}{{19300 + 10500}} = {f_Au79:.1f}\\%$."
))

# Q80: Object floating at interface between oil and water
# rho_oil = 800, rho_water = 1000, block rho_b = 920 -> fraction in water f_w: 1000*f_w + 800*(1-f_w) = 920 -> 200 f_w = 120 -> f_w = 0.60
questions.append(make_q(80, "Interface Flotation", "Exam-Hard",
    r"A solid block of density $920\text{ kg/m}^3$ floats at the interface between a layer of oil ($\rho_{\text{oil}} = 800\text{ kg/m}^3$) and freshwater ($\rho_w = 1000\text{ kg/m}^3$), completely covered by the two liquids. What fraction of the block's volume is submerged in the water?",
    [r"$40\%$", r"$50\%$", r"$60\%$", r"$80\%$"],
    2,
    r"Set total buoyant force equal to block weight: $\rho_w f_w + \rho_{\text{oil}}(1 - f_w) = \rho_{\text{block}}$.",
    r"$1000 f_w + 800(1 - f_w) = 920 \implies 200 f_w = 120 \implies f_w = 0.60 = 60\%$."
))

# Q81: Hydraulic lift with different piston elevations
# Small piston d1=4 cm is h=2.0 m ABOVE large piston d2=20 cm, oil rho=850 kg/m^3, car W2=15000 N
# P1 + rho*g*h = P2 -> F1/A1 + rho*g*h = F2/A2
A1_81 = math.pi * (0.02)**2
A2_81 = math.pi * (0.10)**2
P2_81 = 15000 / A2_81
F1_81 = (P2_81 - 850 * g * 2.0) * A1_81
questions.append(make_q(81, "Elevated Hydraulic Lift", "Exam-Hard",
    r"In a hydraulic lift filled with oil ($\rho = 850\text{ kg/m}^3$), the small piston (diameter $4.0\text{ cm}$) is $2.0\text{ m}$ higher than the large piston (diameter $20\text{ cm}$). What force on the small piston supports a $15000\text{ N}$ car on the large piston?",
    [r"$579\text{ N}$", r"$600\text{ N}$", r"$621\text{ N}$", r"$540\text{ N}$"],
    0,
    r"Account for hydrostatic head: $\frac{F_1}{A_1} + \rho g h = \frac{F_2}{A_2}$.",
    f"$P_2 = \\frac{{15000}}{{\\pi(0.10)^2}} = 4.775 \\times 10^5\\text{{ Pa}}$, $\\rho g h = (850)(9.8)(2.0) = 1.666 \\times 10^4\\text{{ Pa}}$. Thus $F_1 = (P_2 - \\rho g h)A_1 = (4.608 \\times 10^5)\\pi(0.02)^2 = {F1_81:.0f}\\text{{ N}}$."
))

# Q82: Block tethered to bottom of tank (tension in string)
# Cube side 0.20 m -> V = 8e-3 m^3, rho_block = 650 kg/m^3, freshwater -> T = (1000 - 650)*V*g
T82 = (1000 - 650) * (0.20**3) * g
questions.append(make_q(82, "Submerged Tether Tension", "Exam-Hard",
    r"A wooden cube of side $20.0\text{ cm}$ and density $650\text{ kg/m}^3$ is completely submerged in freshwater and held down by a vertical string tied to the tank floor. What is the tension in the string?",
    [r"$27.4\text{ N}$", r"$51.0\text{ N}$", r"$78.4\text{ N}$", r"$13.7\text{ N}$"],
    0,
    r"For vertical equilibrium, $T + W = F_B \implies T = (\rho_w - \rho_{\text{wood}}) V g$.",
    f"$V = (0.20)^3 = 8.0 \\times 10^{{-3}}\\text{{ m}}^3$. $T = (1000 - 650)(8.0 \\times 10^{{-3}})(9.8) = {T82:.1f}\\text{{ N}}$."
))

assert len(questions) == 29
with open("artifacts/file_generation/ttl=63d/intermediate/qb/ch3.json", "w") as f:
    json.dump(questions, f, indent=2)
print("Ch 3 OK:", len(questions))
