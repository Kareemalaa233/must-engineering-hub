import json, math

def make_essay(qid, topic, diff, q, expected, traps, formula_hints, hint, sol):
    return {
        "id": qid,
        "topic": topic,
        "difficulty": diff,
        "question": q,
        "expected": expected,       # list of {label, value, unit, tolPct}
        "traps": traps,             # list of {value, msg}
        "formulaHints": formula_hints, # list of regex/keyword groups for method rubric
        "hint": hint,
        "solution": sol
    }

v343 = 343.0
questions = []

# ==========================================
# DIRECT (7): Q1 - Q7
# ==========================================

# Q1: Stationary source, observer approaching (Sheet 6-2 Q6)
f1 = 500 * (343 + 36) / 343
f1_wrong_sign = 500 * (343 - 36) / 343
f1_swap = 500 * 343 / (343 - 36)
questions.append(make_essay(1, "Moving Observer (Approaching)", "Direct",
    r"A car drives at $36.0\text{ m/s}$ directly toward a stationary police cruiser whose siren emits a $500\text{ Hz}$ tone. Taking the speed of sound in air as $v = 343\text{ m/s}$, derive and calculate the frequency $f'$ heard by the driver.",
    [{"label": "Observed frequency f'", "value": round(f1, 1), "unit": "Hz", "tolPct": 2.0}],
    [
        {"value": round(f1_wrong_sign, 1), "msg": "Sign flip: you used (v - v_o) instead of (v + v_o). Moving toward the source increases the observed frequency."},
        {"value": round(f1_swap, 1), "msg": "Variable swap: you treated the car as a moving source v/(v - v_s) instead of a moving observer (v + v_o)/v."}
    ],
    ["v\\s*\\+\\s*v_?o|343\\s*\\+\\s*36|379", "500"],
    r"The observer moves toward a stationary source ($v_s = 0$), so use $f' = f\left(\frac{v + v_o}{v}\right)$.",
    f"Since the source is at rest ($v_s = 0$) and the observer approaches ($+v_o$): $f' = f\\left(\\frac{{v + v_o}}{{v}}\\right) = 500\\left(\\frac{{343 + 36.0}}{{343}}\\right) = {f1:.1f}\\text{{ Hz}}$."
))

# Q2: Moving source approaching stationary observer with temperature-dependent speed (Sheet 6-2 Q1)
v2 = 331 * math.sqrt(1 + 24.0 / 273.0)
f2 = 500 * v2 / (v2 - 40.0)
f2_wrong = 500 * v2 / (v2 + 40.0)
f2_343 = 500 * 343 / (343 - 40.0)
questions.append(make_essay(2, "Moving Source & Air Temperature", "Direct",
    r"A train moving at $40.0\text{ m/s}$ sounds its $500\text{ Hz}$ whistle as it approaches a stationary listener on a day when the air temperature is $24.0^\circ\text{C}$. First find the speed of sound $v$ at $24.0^\circ\text{C}$, then calculate the observed frequency $f'$.",
    [
        {"label": "Speed of sound v", "value": round(v2, 1), "unit": "m/s", "tolPct": 1.5},
        {"label": "Observed frequency f'", "value": round(f2, 1), "unit": "Hz", "tolPct": 2.0}
    ],
    [
        {"value": round(f2_wrong, 1), "msg": "Sign flip: you used (v + v_s) in the denominator instead of (v - v_s) for an approaching source."},
        {"value": round(f2_343, 1), "msg": "Close! You used v = 343 m/s instead of computing v at 24.0°C (v = 345.2 m/s)."}
    ],
    ["331|273|345", "v\\s*-\\s*v_?s|345.*-.*40"],
    r"Compute $v = 331\sqrt{1 + T_C/273}$ first, then apply $f' = f\left(\frac{v}{v - v_s}\right)$.",
    f"1) Speed of sound: $v = 331\\sqrt{{1 + 24.0/273}} = {v2:.1f}\\text{{ m/s}}$. 2) Approaching source: $f' = 500\\left(\\frac{{{v2:.1f}}}{{{v2:.1f} - 40.0}}\\right) = {f2:.1f}\\text{{ Hz}}$."
))

# Q3: Moving source receding from stationary observer
f3 = 600 * 343 / (343 + 28.0)
f3_wrong = 600 * 343 / (343 - 28.0)
questions.append(make_essay(3, "Moving Source (Receding)", "Direct",
    r"A fire truck moving away from a stationary pedestrian at $28.0\text{ m/s}$ sounds a $600\text{ Hz}$ siren. Assuming $v = 343\text{ m/s}$, determine the frequency heard by the pedestrian.",
    [{"label": "Observed frequency f'", "value": round(f3, 1), "unit": "Hz", "tolPct": 2.0}],
    [
        {"value": round(f3_wrong, 1), "msg": "Sign flip: a receding source lengthens the wavelength, requiring (v + v_s) in the denominator so f' < f."}
    ],
    ["v\\s*\\+\\s*v_?s|343\\s*\\+\\s*28|371", "600"],
    r"For a receding source ($v_o = 0$), use $f' = f\left(\frac{v}{v + v_s}\right)$.",
    f"$f' = f\\left(\\frac{{v}}{{v + v_s}}\\right) = 600\\left(\\frac{{343}}{{343 + 28.0}}\\right) = {f3:.1f}\\text{{ Hz}}$."
))

# Q4: Stationary source, observer receding
f4 = 800 * (343 - 25.0) / 343
f4_wrong = 800 * (343 + 25.0) / 343
questions.append(make_essay(4, "Moving Observer (Receding)", "Direct",
    r"A cyclist rides directly away from a stationary factory horn ($f = 800\text{ Hz}$) at $25.0\text{ m/s}$. Taking $v = 343\text{ m/s}$, find the frequency detected by the cyclist.",
    [{"label": "Observed frequency f'", "value": round(f4, 1), "unit": "Hz", "tolPct": 2.0}],
    [
        {"value": round(f4_wrong, 1), "msg": "Sign flip: moving away from the source reduces the relative wave speed to (v - v_o), lowering f'."}
    ],
    ["v\\s*-\\s*v_?o|343\\s*-\\s*25|318", "800"],
    r"For an observer receding from a stationary source, $f' = f\left(\frac{v - v_o}{v}\right)$.",
    f"$f' = 800\\left(\\frac{{343 - 25.0}}{{343}}\\right) = {f4:.1f}\\text{{ Hz}}$."
))

# Q5: Airplane at half speed of sound (Book Ch6 P14)
f5a = 5.00 * 344 / (344 - 172) # 10.0 kHz
f5b = 5.00 * 344 / (344 + 172) # 3.33 kHz
questions.append(make_essay(5, "Approach & Recede Pair", "Direct",
    r"An airplane flying at half the speed of sound ($v_s = v/2 = 172\text{ m/s}$, where $v = 344\text{ m/s}$) emits a $5.00\text{ kHz}$ sound. Calculate the frequency heard by a stationary ground listener (a) as the plane approaches and (b) after it passes and recedes.",
    [
        {"label": "(a) Approaching f'_app", "value": 10.0, "unit": "kHz", "tolPct": 2.0},
        {"label": "(b) Receding f'_rec", "value": 3.33, "unit": "kHz", "tolPct": 2.0}
    ],
    [
        {"value": 7.5, "msg": "Check the moving-source formula: f' = f / (1 ± v_s/v), not f(1 ± v_s/v)."},
        {"value": 2.5, "msg": "You used the moving-observer formula f(1 - 0.5) instead of the moving-source formula f/(1 + 0.5)."}
    ],
    ["1\\s*-\\s*0\\.5|v\\s*-\\s*v_?s|172", "1\\s*\\+\\s*0\\.5|v\\s*\\+\\s*v_?s|516"],
    r"Use $f'_{\text{app}} = \frac{f}{1 - v_s/v}$ and $f'_{\text{rec}} = \frac{f}{1 + v_s/v}$ with $v_s/v = 0.5$.",
    r"(a) Approaching: $f'_{\text{app}} = \frac{5.00\text{ kHz}}{1 - 0.5} = 10.0\text{ kHz}$ ($10000\text{ Hz}$). (b) Receding: $f'_{\text{rec}} = \frac{5.00\text{ kHz}}{1 + 0.5} = 3.33\text{ kHz}$ ($3333\text{ Hz}$)."
))

# Q6: Perceived wavelength in front of and behind moving source
lam6a = (343 - 40.0) / 320.0
lam6b = (343 + 40.0) / 320.0
questions.append(make_essay(6, "Doppler Wavelength Shift", "Direct",
    r"A train moves at $40.0\text{ m/s}$ while sounding a $320\text{ Hz}$ horn ($v = 343\text{ m/s}$). Calculate the wavelength of the sound waves (a) directly in front of the train and (b) directly behind the train.",
    [
        {"label": "(a) Wavelength in front λ_front", "value": round(lam6a, 3), "unit": "m", "tolPct": 2.0},
        {"label": "(b) Wavelength behind λ_behind", "value": round(lam6b, 3), "unit": "m", "tolPct": 2.0}
    ],
    [
        {"value": round(343/320, 3), "msg": "That is the unshifted wavelength v/f. Account for the source displacement v_s T during each period."}
    ],
    ["v\\s*-\\s*v_?s|303", "v\\s*\\+\\s*v_?s|383"],
    r"In front of a moving source $\lambda_{\text{front}} = \frac{v - v_s}{f}$; behind it $\lambda_{\text{behind}} = \frac{v + v_s}{f}$.",
    f"(a) In front: $\\lambda_{{\\text{{front}}}} = \\frac{{343 - 40.0}}{{320}} = {lam6a:.3f}\\text{{ m}}$. (b) Behind: $\\lambda_{{\\text{{behind}}}} = \\frac{{343 + 40.0}}{{320}} = {lam6b:.3f}\\text{{ m}}$."
))

# Q7: Finding source speed from single approaching observation
# f = 400 Hz, f' = 440 Hz, v = 343 m/s -> v_s = v*(1 - f/f')
vs7 = 343 * (1 - 400 / 440)
vs7_wrong = 343 * (440 / 400 - 1)
questions.append(make_essay(7, "Solving for Source Speed", "Direct",
    r"A stationary listener hears a frequency of $440\text{ Hz}$ from an approaching emergency vehicle whose siren has a rest frequency of $400\text{ Hz}$. Taking $v = 343\text{ m/s}$, calculate the speed of the vehicle.",
    [{"label": "Source speed v_s", "value": round(vs7, 1), "unit": "m/s", "tolPct": 2.0}],
    [
        {"value": round(vs7_wrong, 1), "msg": "Algebra/formula error: you solved v_s = v(f'/f - 1) (moving observer) instead of v_s = v(1 - f/f') (moving source)."}
    ],
    ["v\\s*-\\s*v_?s|1\\s*-\\s*f/f'|400/440"],
    r"Rearrange $f' = f\frac{v}{v - v_s}$ to isolate $v_s = v\left(1 - \frac{f}{f'}\right)$.",
    f"From $440 = 400\\left(\\frac{{343}}{{343 - v_s}}\\right)$, we get $343 - v_s = 343\\left(\\frac{{400}}{{440}}\\right) = 311.8\\text{{ m/s}}$, so $v_s = {vs7:.1f}\\text{{ m/s}}$."
))

# ==========================================
# MEDIUM (13): Q8 - Q20
# ==========================================

# Q8: Ambulance and car approaching & receding (Sheet 6-2 Q2)
f8a = 400 * (345 + 24.6) / (345 - 33.5)
f8b = 400 * (345 - 24.6) / (345 + 33.5)
questions.append(make_essay(8, "Both Moving (Opposite Directions)", "Medium",
    r"An ambulance travels at $33.5\text{ m/s}$ with a $400\text{ Hz}$ siren while a car approaches it in the opposite lane at $24.6\text{ m/s}$. Taking $v = 345\text{ m/s}$, find the frequency heard by the car's passenger (a) as they approach each other and (b) after they pass and move away from each other.",
    [
        {"label": "(a) Approaching f'", "value": round(f8a, 1), "unit": "Hz", "tolPct": 2.0},
        {"label": "(b) Receding f''", "value": round(f8b, 1), "unit": "Hz", "tolPct": 2.0}
    ],
    [
        {"value": round(400*(345+33.5)/(345-24.6), 1), "msg": "Variable swap: you placed the ambulance speed in the numerator (v_o) and the car speed in the denominator (v_s)."}
    ],
    ["345\\s*\\+\\s*24\\.6|369\\.6", "345\\s*-\\s*33\\.5|311\\.5"],
    r"Apply the general Doppler formula $f' = f\frac{v \pm v_o}{v \mp v_s}$ with $v_s = 33.5\text{ m/s}$ and $v_o = 24.6\text{ m/s}$.",
    f"(a) Approaching: $f' = 400\\left(\\frac{{345 + 24.6}}{{345 - 33.5}}\\right) = {f8a:.1f}\\text{{ Hz}}$. (b) Receding: $f'' = 400\\left(\\frac{{345 - 24.6}}{{345 + 33.5}}\\right) = {f8b:.1f}\\text{{ Hz}}$."
))

# Q9: Two trains in km/h approaching (Book Ch6 P17)
vo9 = 130 / 3.6
vs9 = 90.0 / 3.6
f9 = 500 * (343 + vo9) / (343 - vs9)
f9_no_conv = 500 * (343 + 130) / (343 - 90)
questions.append(make_essay(9, "Unit Conversion & Both Moving", "Medium",
    r"Two trains on parallel tracks move directly toward each other: Train 1 moves at $130\text{ km/h}$ and Train 2 moves at $90.0\text{ km/h}$. Train 2 sounds its $500\text{ Hz}$ horn. Taking $v = 343\text{ m/s}$, calculate the frequency heard by the engineer on Train 1.",
    [{"label": "Observed frequency f'", "value": round(f9, 1), "unit": "Hz", "tolPct": 2.0}],
    [
        {"value": round(f9_no_conv, 1), "msg": "Unit error: you plugged km/h directly into the Doppler formula without converting to m/s (divide by 3.6)."}
    ],
    ["3\\.6|36\\.1|25(\\.0)?", "343\\s*\\+\\s*36\\.1|343\\s*-\\s*25"],
    r"Convert both speeds to $\text{m/s}$ by dividing by $3.6$, then use $f' = f\frac{v + v_o}{v - v_s}$.",
    f"$v_o = 130/3.6 = {vo9:.2f}\\text{{ m/s}}$ and $v_s = 90.0/3.6 = {vs9:.1f}\\text{{ m/s}}$. Thus $f' = 500\\left(\\frac{{343 + 36.11}}{{343 - 25.0}}\\right) = {f9:.1f}\\text{{ Hz}}$."
))

# Q10: Car overtaking train (same direction, Sheet 6-2 Q3)
f10a = 320 * (343 + 40.0) / (343 + 20.0)
f10b = 510 * (343 + 20.0) / (343 + 40.0)
questions.append(make_essay(10, "Same-Direction Overtaking", "Medium",
    r"A train moves at $20.0\text{ m/s}$ parallel to a highway while a car travels in the *same direction* at $40.0\text{ m/s}$. The train's whistle is $320\text{ Hz}$ and the car's horn is $510\text{ Hz}$ ($v = 343\text{ m/s}$). Find (a) the whistle frequency heard by the car driver while the car is behind the train, and (b) the horn frequency heard by a train passenger after the car passes in front.",
    [
        {"label": "(a) Whistle heard by car", "value": round(f10a, 1), "unit": "Hz", "tolPct": 2.0},
        {"label": "(b) Horn heard by train", "value": round(f10b, 1), "unit": "Hz", "tolPct": 2.0}
    ],
    [
        {"value": round(320*(343+40)/(343-20), 1), "msg": "Check the source sign in (a): when the car is behind the train, the train (source) is moving AWAY from the car (+v_s in denominator)."}
    ],
    ["343\\s*\\+\\s*40|383", "343\\s*\\+\\s*20|363"],
    r"In both parts, the trailing vehicle moves *toward* the leading vehicle ($+v_o$), while the leading vehicle moves *away* from the trailing vehicle ($+v_s$).",
    f"(a) Car (observer) moves toward train ($+40$), train (source) moves away ($+20$): $f' = 320\\left(\\frac{{343 + 40}}{{343 + 20}}\\right) = {f10a:.1f}\\text{{ Hz}}$. (b) Train (observer) moves toward car ($+20$), car (source) moves away ($+40$): $f' = 510\\left(\\frac{{343 + 20}}{{343 + 40}}\\right) = {f10b:.1f}\\text{{ Hz}}$."
))

# Q11: Speed of ambulance from approaching & receding frequencies (Sheet 6-2 Q4)
vs11 = 343 * (560 - 480) / (560 + 480)
f0_11 = 560 * (343 - vs11) / 343
questions.append(make_essay(11, "Speed from Two Observations", "Medium",
    r"Standing at a crosswalk ($v = 343\text{ m/s}$), you hear $560\text{ Hz}$ from an approaching ambulance siren and $480\text{ Hz}$ after it passes you. Derive an expression for and calculate (a) the ambulance's speed $v_s$ and (b) the true rest frequency $f$ of the siren.",
    [
        {"label": "(a) Ambulance speed v_s", "value": round(vs11, 1), "unit": "m/s", "tolPct": 2.0},
        {"label": "(b) True siren frequency f", "value": round(f0_11, 1), "unit": "Hz", "tolPct": 2.0}
    ],
    [
        {"value": 520.0, "msg": "Watch out! The true frequency f is the harmonic mean 2 f_1 f_2 / (f_1 + f_2) = 516.9 Hz, not the arithmetic average 520 Hz."}
    ],
    ["560.*480|1040|80", "v_?s\\s*="],
    r"Take the ratio $f_{\text{app}} / f_{\text{rec}} = \frac{v + v_s}{v - v_s}$ to eliminate $f$ and solve for $v_s = v\frac{f_{\text{app}} - f_{\text{rec}}}{f_{\text{app}} + f_{\text{rec}}}$.",
    f"(a) From $\\frac{{f_{{\\text{{app}}}}}}{{f_{{\\text{{rec}}}}}} = \\frac{{v + v_s}}{{v - v_s}}$, solving gives $v_s = v\\frac{{560 - 480}}{{560 + 480}} = 343\\left(\\frac{{80}}{{1040}}\\right) = {vs11:.1f}\\text{{ m/s}}$. (b) $f = f_{{\\text{{app}}}}\\left(1 - \\frac{{v_s}}{{v}}\\right) = {f0_11:.1f}\\text{{ Hz}}$."
))

# Q12: Change in frequency as two vehicles pass (Sheet 6-2 Q8-Q10)
f12a = 500 * (343 + 36) / (343 - 45)
f12b = 500 * (343 - 36) / (343 + 45)
df12 = f12a - f12b
questions.append(make_essay(12, "Total Frequency Drop", "Medium",
    r"A truck moving at $36.0\text{ m/s}$ passes a police car moving at $45.0\text{ m/s}$ in the opposite direction. If the police siren emits $500\text{ Hz}$ and $v = 343\text{ m/s}$, find the total change in frequency $\Delta f = f_{\text{app}} - f_{\text{rec}}$ heard by the truck driver as they pass.",
    [{"label": "Frequency drop Δf", "value": round(df12, 1), "unit": "Hz", "tolPct": 2.5}],
    [
        {"value": round(f12a, 1), "msg": "You found the approaching frequency f_app = 635.9 Hz, but forgot to subtract the receding frequency f_rec = 395.6 Hz."}
    ],
    ["635|636", "395|396"],
    r"Compute both $f_{\text{app}} = f\frac{v+v_o}{v-v_s}$ and $f_{\text{rec}} = f\frac{v-v_o}{v+v_s}$, then take their difference.",
    f"$f_{{\\text{{app}}}} = 500\\left(\\frac{{343+36}}{{343-45}}\\right) = {f12a:.1f}\\text{{ Hz}}$ and $f_{{\\text{{rec}}}} = 500\\left(\\frac{{343-36}}{{343+45}}\\right) = {f12b:.1f}\\text{{ Hz}}$. Thus $\\Delta f = {f12a:.1f} - {f12b:.1f} = {df12:.1f}\\text{{ Hz}}$."
))

# Q13: Underwater submarines Doppler (Lecture 6-2 Submarine example)
f13a = 1400 * (1533 + 9.0) / (1533 - 8.0)
f13b = 1400 * (1533 - 9.0) / (1533 + 8.0)
questions.append(make_essay(13, "Underwater Sonar Doppler", "Medium",
    r"Submarine A (source) travels at $8.00\text{ m/s}$ emitting a $1400\text{ Hz}$ sonar signal in seawater ($v = 1533\text{ m/s}$). Submarine B (observer) travels at $9.00\text{ m/s}$. Calculate the frequency detected by Submarine B (a) as they approach each other head-on and (b) after they pass and recede.",
    [
        {"label": "(a) Approaching f'", "value": round(f13a, 1), "unit": "Hz", "tolPct": 1.0},
        {"label": "(b) Receding f''", "value": round(f13b, 1), "unit": "Hz", "tolPct": 1.0}
    ],
    [
        {"value": round(1400*(343+9)/(343-8), 1), "msg": "Medium error: sound is traveling in seawater (v = 1533 m/s), not air (343 m/s)."}
    ],
    ["1533", "9\\.0|8\\.0"],
    r"Use $v = 1533\text{ m/s}$ in $f' = f\frac{v \pm v_o}{v \mp v_s}$ with $v_s = 8.00\text{ m/s}$ and $v_o = 9.00\text{ m/s}$.",
    f"(a) Approaching: $f' = 1400\\left(\\frac{{1533 + 9.00}}{{1533 - 8.00}}\\right) = {f13a:.1f}\\text{{ Hz}}$. (b) Receding: $f'' = 1400\\left(\\frac{{1533 - 9.00}}{{1533 + 8.00}}\\right) = {f13b:.1f}\\text{{ Hz}}$."
))

# Q14: Commuter train overall frequency change (Book Ch6 P15a)
f14a = 320 * 343 / (343 - 40.0)
f14b = 320 * 343 / (343 + 40.0)
df14 = f14a - f14b
questions.append(make_essay(14, "Stationary Observer Frequency Drop", "Medium",
    r"A commuter train passes a stationary platform at $40.0\text{ m/s}$ while sounding its $320\text{ Hz}$ horn ($v = 343\text{ m/s}$). Calculate the overall change in frequency $\Delta f$ heard by a person on the platform as the train transitions from approaching to receding.",
    [{"label": "Overall change Δf", "value": round(df14, 1), "unit": "Hz", "tolPct": 2.0}],
    [
        {"value": round(f14a, 1), "msg": "That is only the approaching frequency f_app = 362.2 Hz. Subtract f_rec = 286.6 Hz to find the total change."}
    ],
    ["362|286|287", "343"],
    r"Compute $\Delta f = f\left(\frac{v}{v - v_s} - \frac{v}{v + v_s}\right)$.",
    f"$f_{{\\text{{app}}}} = 320\\left(\\frac{{343}}{{303}}\\right) = {f14a:.1f}\\text{{ Hz}}$, $f_{{\\text{{rec}}}} = 320\\left(\\frac{{343}}{{383}}\\right) = {f14b:.1f}\\text{{ Hz}}$. Overall drop: $\\Delta f = {df14:.1f}\\text{{ Hz}}$."
))

# Q15: Stationary wall echo from approaching bat (Book Ch6 P18)
# v_bat = 5.0 m/s, f0 = 40.0 kHz, v = 343 m/s -> f_echo = f0 * (v + v_b)/(v - v_b)
f15 = 40.0 * (343 + 5.0) / (343 - 5.0)
f15_single = 40.0 * 343 / (343 - 5.0)
questions.append(make_essay(15, "Reflected Echo Doppler (Bat)", "Medium",
    r"A bat flies directly toward a stationary cave wall at $5.00\text{ m/s}$ while emitting a $40.0\text{ kHz}$ chirp ($v = 343\text{ m/s}$). Derive the two-step Doppler formula for the reflected wave and calculate the echo frequency received back by the bat.",
    [{"label": "Echo frequency f_echo", "value": round(f15, 2), "unit": "kHz", "tolPct": 1.5}],
    [
        {"value": round(f15_single, 2), "msg": "Single-shift error: you only computed the frequency arriving at the wall (40.59 kHz). The bat also moves toward the reflected echo!"}
    ],
    ["v\\s*\\+\\s*v_?[bo]|348", "v\\s*-\\s*v_?[bs]|338"],
    r"Step 1: wall acts as a stationary observer ($f_w = f\frac{v}{v - v_b}$). Step 2: wall re-emits as a stationary source to the approaching bat ($f_{\text{echo}} = f_w \frac{v + v_b}{v}$).",
    f"Combining both shifts: $f_{{\\text{{echo}}}} = f\\left(\\frac{{v + v_b}}{{v - v_b}}\\right) = 40.0\\left(\\frac{{343 + 5.00}}{{343 - 5.00}}\\right) = {f15:.2f}\\text{{ kHz}}$ ($41.18\\text{{ kHz}} = 41183\\text{{ Hz}}$)."
))

# Q16: Slow train speed from 442 Hz and 441 Hz (Book Ch6 P19)
vs16 = 343 * (442 - 441) / (442 + 441)
questions.append(make_essay(16, "Precision Speed Measurement", "Medium",
    r"A physics student standing beside a track hears a train whistle at $442\text{ Hz}$ as the train approaches and $441\text{ Hz}$ as it recedes ($v = 343\text{ m/s}$). Calculate the speed of the train.",
    [{"label": "Train speed v_s", "value": round(vs16, 3), "unit": "m/s", "tolPct": 3.0}],
    [
        {"value": round(343 * 1 / 442, 3), "msg": "Factor-of-2 error: the total shift from approaching to receding is approximately 2 f (v_s / v), not f (v_s / v)."}
    ],
    ["442\\s*-\\s*441|883", "343"],
    r"Use the exact relation $v_s = v\frac{f_{\text{app}} - f_{\text{rec}}}{f_{\text{app}} + f_{\text{rec}}}$.",
    f"$v_s = 343\\left(\\frac{{442 - 441}}{{442 + 441}}\\right) = \\frac{{343}}{{883}} = {vs16:.3f}\\text{{ m/s}}$."
))

# Q17: Ratio of approaching to receding frequency for source at v/5
# f_app / f_rec = (1 + 1/5) / (1 - 1/5) = (6/5)/(4/5) = 1.50
questions.append(make_essay(17, "Exact Doppler Ratio", "Medium",
    r"A sound source moves past a stationary listener at a constant speed $v_s = 0.20 v$ (one-fifth the speed of sound). Derive and compute the exact ratio of the approaching frequency to the receding frequency, $f_{\text{app}} / f_{\text{rec}}$.",
    [{"label": "Frequency ratio f_app / f_rec", "value": 1.50, "unit": "", "tolPct": 1.5}],
    [
        {"value": 0.67, "msg": "Inverted ratio: you computed f_rec / f_app = 2/3 instead of f_app / f_rec = 3/2."}
    ],
    ["1\\s*\\+\\s*0\\.2|v\\s*\\+\\s*v_?s|1\\.2", "1\\s*-\\s*0\\.2|v\\s*-\\s*v_?s|0\\.8"],
    r"Divide $f_{\text{app}} = \frac{f}{1 - v_s/v}$ by $f_{\text{rec}} = \frac{f}{1 + v_s/v}$.",
    r"$\frac{f_{\text{app}}}{f_{\text{rec}}} = \frac{v + v_s}{v - v_s} = \frac{1 + 0.20}{1 - 0.20} = \frac{1.20}{0.80} = 1.50$ (or $3:2$)."
))

# Q18: Moving observer passing stationary source: change in frequency (Sheet 6-2 Q7)
df18 = 500 * (2 * 36.0 / 343.0)
questions.append(make_essay(18, "Moving Observer Frequency Drop", "Medium",
    r"A car moving at $36.0\text{ m/s}$ drives past a stationary police car whose siren emits $500\text{ Hz}$ ($v = 343\text{ m/s}$). Derive a simplified formula for the change in frequency $\Delta f = f_{\text{app}} - f_{\text{rec}}$ heard by the car driver and calculate its value.",
    [{"label": "Frequency change Δf", "value": round(df18, 1), "unit": "Hz", "tolPct": 2.0}],
    [
        {"value": round(df18/2, 1), "msg": "Half-shift error: you computed only the shift from rest to approaching (52.5 Hz), not the full drop from approaching to receding (2 f v_o / v)."}
    ],
    ["2.*v_?o|552|447|448", "343"],
    r"Subtract $f_{\text{rec}} = f\frac{v - v_o}{v}$ from $f_{\text{app}} = f\frac{v + v_o}{v}$ to get $\Delta f = \frac{2 f v_o}{v}$.",
    f"$\\Delta f = f\\left(\\frac{{v + v_o}}{{v}} - \\frac{{v - v_o}}{{v}}\\right) = \\frac{{2 f v_o}}{{v}} = \\frac{{2(500)(36.0)}}{{343}} = {df18:.1f}\\text{{ Hz}}$."
))

# Q19: Ratio of moving-source shift to moving-observer shift at same speed
# v_move = 0.25 v -> f_source_app = f / 0.75 = 4/3 f; f_obs_app = 1.25 f = 5/4 f -> ratio = (4/3)/(5/4) = 16/15 = 1.067
r19 = (1 / 0.75) / 1.25
questions.append(make_essay(19, "Source vs. Observer Asymmetry", "Medium",
    r"In Case 1, a sound source approaches a stationary observer at $v/4$. In Case 2, an observer approaches a stationary source of the same frequency at $v/4$. Derive and compute the exact ratio $f'_1 / f'_2$.",
    [{"label": "Ratio f'_1 / f'_2", "value": round(r19, 3), "unit": "", "tolPct": 1.5}],
    [
        {"value": 1.0, "msg": "Sound Doppler is NOT symmetric! A moving source changes wavelength (f/(1-0.25) = 1.333 f), while a moving observer changes wave speed (1.25 f)."}
    ],
    ["4/3|1\\.33|0\\.75", "5/4|1\\.25"],
    r"Compute $f'_1 = \frac{f}{1 - 1/4}$ and $f'_2 = f(1 + 1/4)$, then divide.",
    f"$f'_1 = \\frac{{f}}{{3/4}} = \\frac{{4}}{{3}}f$ and $f'_2 = \\frac{{5}}{{4}}f$. Thus $\\frac{{f'_1}}{{f'_2}} = \\frac{{4/3}}{{5/4}} = \\frac{{16}}{{15}} \\approx {r19:.3f}$."
))

# Q20: Police car chasing speeding car (finding speeder's velocity)
# Police (source) behind speeder (observer): v_p = 40 m/s, f = 600 Hz, speeder hears f' = 620 Hz (v = 343 m/s)
# Police moves TOWARD speeder (-v_s), speeder moves AWAY from police (-v_o):
# 620 = 600 * (343 - v_o) / (343 - 40) -> 343 - v_o = (620/600)*303 = 313.1 -> v_o = 29.9 m/s
vo20 = 343 - (620 / 600) * (343 - 40)
vo20_wrong = (620 / 600) * (343 - 40) - 343
questions.append(make_essay(20, "Chase Scenario (Solving for Observer Speed)", "Medium",
    r"A police car traveling at $40.0\text{ m/s}$ chases a suspect's car moving in the same direction ahead of it. The police siren emits $600\text{ Hz}$, and the suspect hears $620\text{ Hz}$ ($v = 343\text{ m/s}$). Determine the speed of the suspect's car.",
    [{"label": "Suspect's speed v_o", "value": round(vo20, 1), "unit": "m/s", "tolPct": 2.0}],
    [
        {"value": round(abs(vo20_wrong), 1), "msg": "Check the sign of v_o: the suspect is ahead and moving AWAY from the police car, so the numerator is (v - v_o)."}
    ],
    ["343\\s*-\\s*v_?o", "343\\s*-\\s*40|303"],
    r"Police (source) approaches ($-v_s$ in denominator); suspect (observer) recedes ($-v_o$ in numerator): $f' = f\frac{v - v_o}{v - v_s}$.",
    f"$620 = 600\\left(\\frac{{343 - v_o}}{{343 - 40.0}}\\right) \\implies 343 - v_o = \\frac{{620}}{{600}}(303) = 313.1 \\implies v_o = {vo20:.1f}\\text{{ m/s}}$."
))

# ==========================================
# HARD (5): Q21 - Q25
# ==========================================

# Q21: Car and bicyclist at 1/3 speed (Book Ch6 P16)
# f = 440 Hz, f' = 415 Hz < f -> cyclist is receding relative to car! Since v_car > v_bike and same direction, car must be AHEAD of cyclist (pulling away):
# Car (source) moves AWAY (+v_c in denom); Cyclist (observer) moves TOWARD (+v_c/3 in num):
# 415/440 = (343 + v_c/3) / (343 + v_c) -> 415(343 + v_c) = 440(343 + v_c/3)
# v_c (415 - 440/3) = 343*(440 - 415) -> v_c * (805/3) = 343 * 25 -> v_c = 343*75 / 805 = 31.96 m/s
vc21 = 343 * 25 * 3 / (3 * 415 - 440)
questions.append(make_essay(21, "Relative Motion & Position Deduction", "Hard",
    r"A car horn has a rest frequency of $440\text{ Hz}$. While the car moves down a straight road, a bicyclist riding in the *same direction* at one-third the car's speed ($v_b = v_c/3$) hears $415\text{ Hz}$ ($v = 343\text{ m/s}$). First deduce whether the cyclist is ahead of or behind the car, then calculate the car's speed $v_c$.",
    [{"label": "Car speed v_c", "value": round(vc21, 1), "unit": "m/s", "tolPct": 2.5}],
    [
        {"value": round(343*25*3/(3*440 - 415), 1), "msg": "Sign error: since f' < f and the car is faster, the car must be pulling away ahead of the cyclist (+v_c in denominator, +v_c/3 in numerator)."}
    ],
    ["behind|ahead", "v_?c/3|1/3"],
    r"Because $f' < f$, the distance between them is increasing; since the car is faster, the cyclist must be *behind* the car, giving $f' = f\frac{v + v_c/3}{v + v_c}$.",
    f"Since $f' = 415\\text{{ Hz}} < 440\\text{{ Hz}}$ and $v_c > v_b$, the car is pulling away ahead of the cyclist (cyclist is **behind**). Thus $415 = 440\\left(\\frac{{343 + v_c/3}}{{343 + v_c}}\\right) \\implies (415 - \\frac{{440}}{{3}})v_c = 25(343) \\implies v_c = {vc21:.1f}\\text{{ m/s}}$."
))

# Q22: Moving observer & moving wall (two-step echo between two moving bodies)
# Car A (source + receiver) moves at 20 m/s toward Truck B (reflector) moving at 15 m/s toward Car A!
# f = 1000 Hz, v = 343 m/s.
# Step 1 (Truck receives): f_1 = f * (v + v_T)/(v - v_C)
# Step 2 (Truck reflects to Car): f_2 = f_1 * (v + v_C)/(v - v_T) = f * (v + v_T)(v + v_C) / ((v - v_C)(v - v_T))
f22_1 = 1000 * (343 + 15) / (343 - 20)
f22_2 = f22_1 * (343 + 20) / (343 - 15)
questions.append(make_essay(22, "Double-Moving Echo Reflection", "Hard",
    r"Car A travels at $20.0\text{ m/s}$ directly toward a flat-fronted Truck B moving at $15.0\text{ m/s}$ in the opposite direction ($v = 343\text{ m/s}$). Car A emits a $1000\text{ Hz}$ horn pulse that reflects off Truck B back to Car A. Calculate (a) the frequency $f_1$ striking Truck B and (b) the echo frequency $f_2$ heard back by Car A.",
    [
        {"label": "(a) Frequency at Truck B f_1", "value": round(f22_1, 1), "unit": "Hz", "tolPct": 1.5},
        {"label": "(b) Echo frequency at Car A f_2", "value": round(f22_2, 1), "unit": "Hz", "tolPct": 2.0}
    ],
    [
        {"value": round(1000*(343+35)/(343-35), 1), "msg": "Close, but don't combine speeds as v_rel = 35 m/s! Apply two separate Doppler steps: f_2 = f (v+v_T)(v+v_C) / [(v-v_C)(v-v_T)]."}
    ],
    ["343\\s*\\+\\s*15|358", "343\\s*-\\s*20|323"],
    r"Treat Truck B first as a moving observer ($f_1 = f\frac{v+v_T}{v-v_C}$), then as a moving source re-emitting $f_1$ back to Car A ($f_2 = f_1\frac{v+v_C}{v-v_T}$).",
    f"(a) At Truck B: $f_1 = 1000\\left(\\frac{{343 + 15}}{{343 - 20}}\\right) = {f22_1:.1f}\\text{{ Hz}}$. (b) Reflected to Car A: $f_2 = {f22_1:.1f}\\left(\\frac{{343 + 20}}{{343 - 15}}\\right) = {f22_2:.1f}\\text{{ Hz}}$."
))

# Q23: Beat frequency between direct sound and wall-reflected echo!
# Tuning fork (f = 500 Hz) moves at 4.00 m/s toward a stationary wall; stationary observer stands BEHIND the fork (between start and fork, so fork recedes from observer while approaching wall).
# Direct wave (source receding from observer): f_direct = 500 * 343 / (343 + 4.0)
# Reflected wave (source approaching wall, wall reflects at same f_wall to stationary observer): f_echo = 500 * 343 / (343 - 4.0)
# Beat frequency = f_echo - f_direct
f23_dir = 500 * 343 / (343 + 4.0)
f23_echo = 500 * 343 / (343 - 4.0)
fb23 = f23_echo - f23_dir
questions.append(make_essay(23, "Doppler Beats with Wall Echo", "Hard",
    r"A $500\text{ Hz}$ tuning fork moves at $4.00\text{ m/s}$ directly away from a stationary observer and directly toward a flat stationary wall ($v = 343\text{ m/s}$). Find (a) the direct frequency heard by the observer, (b) the reflected echo frequency heard by the observer, and (c) the beat frequency $f_{\text{beat}} = |f_{\text{echo}} - f_{\text{direct}}|$.",
    [
        {"label": "(a) Direct frequency", "value": round(f23_dir, 2), "unit": "Hz", "tolPct": 1.0},
        {"label": "(b) Echo frequency", "value": round(f23_echo, 2), "unit": "Hz", "tolPct": 1.0},
        {"label": "(c) Beat frequency", "value": round(fb23, 2), "unit": "Hz", "tolPct": 3.0}
    ],
    [
        {"value": round(fb23/2, 2), "msg": "You found only one shift from 500 Hz (~5.8 Hz), whereas the beat frequency is the difference between the upward-shifted echo and downward-shifted direct wave."}
    ],
    ["343\\s*\\+\\s*4|347", "343\\s*-\\s*4|339"],
    r"The direct wave comes from a receding source ($v + v_s$), while the echo reflects off the wall at the approaching-source frequency ($v - v_s$).",
    f"(a) Direct: $f_{{\\text{{dir}}}} = 500\\left(\\frac{{343}}{{343+4.00}}\\right) = {f23_dir:.2f}\\text{{ Hz}}$. (b) Echo: $f_{{\\text{{echo}}}} = 500\\left(\\frac{{343}}{{343-4.00}}\\right) = {f23_echo:.2f}\\text{{ Hz}}$. (c) Beats: $f_{{\\text{{beat}}}} = {f23_echo:.2f} - {f23_dir:.2f} = {fb23:.2f}\\text{{ Hz}}$."
))

# Q24: Radial velocity / angled Doppler (Lecture 6-2 "Doppler Shift Gives Radial Velocity")
# Source moves at v_s = 50.0 m/s along a straight road, emitting f = 700 Hz (v = 343 m/s).
# Observer is off to the side; at the moment the line from source to observer makes angle theta = 60 deg with the velocity vector (approaching):
# Radial component toward observer = v_s cos(60) = 25.0 m/s -> f' = 700 * 343 / (343 - 25.0)
f24 = 700 * 343 / (343 - 50.0 * math.cos(math.radians(60)))
f24_full = 700 * 343 / (343 - 50.0)
questions.append(make_essay(24, "2D Radial Velocity Doppler", "Hard",
    r"A race car drives along a straight track at $50.0\text{ m/s}$ emitting a $700\text{ Hz}$ engine note ($v = 343\text{ m/s}$). A spectator stands off to the side of the track. At the instant the line of sight from the car to the spectator makes an angle of $60.0^\circ$ with the car's velocity vector (while approaching), calculate the frequency heard by the spectator.",
    [{"label": "Observed frequency f'", "value": round(f24, 1), "unit": "Hz", "tolPct": 2.0}],
    [
        {"value": round(f24_full, 1), "msg": "Radial projection missed: only the component of velocity along the line of sight (v_s cos 60° = 25.0 m/s) causes a Doppler shift."}
    ],
    ["cos\\s*\\(?60|25(\\.0)?", "343\\s*-\\s*25|318"],
    r"Only the radial velocity component toward the observer matters: $v_{s,\text{radial}} = v_s\cos\theta$.",
    f"$v_{{s,\\text{{rad}}}} = 50.0\\cos(60.0^\\circ) = 25.0\\text{{ m/s}}$. Thus $f' = 700\\left(\\frac{{343}}{{343 - 25.0}}\\right) = {f24:.1f}\\text{{ Hz}}$."
))

# Q25: Doppler with steady wind blowing from source to observer
# Wind speed v_w = 15.0 m/s blowing from source toward observer -> effective wave speed v_eff = v + v_w = 343 + 15 = 358 m/s!
# Source moves toward observer at v_s = 30.0 m/s, observer stationary, f = 600 Hz -> f' = 600 * (v + v_w) / (v + v_w - v_s)
f25 = 600 * (343 + 15.0) / (343 + 15.0 - 30.0)
f25_nowind = 600 * 343 / (343 - 30.0)
questions.append(make_essay(25, "Doppler Effect with Wind", "Hard",
    r"A train approaches a stationary listener at $30.0\text{ m/s}$ while sounding a $600\text{ Hz}$ whistle. A steady $15.0\text{ m/s}$ wind blows directly from the train toward the listener ($v_{\text{still air}} = 343\text{ m/s}$). Determine the effective speed of sound relative to the ground and calculate the frequency heard by the listener.",
    [
        {"label": "Effective wave speed v_eff", "value": 358.0, "unit": "m/s", "tolPct": 1.0},
        {"label": "Observed frequency f'", "value": round(f25, 1), "unit": "Hz", "tolPct": 1.5}
    ],
    [
        {"value": round(f25_nowind, 1), "msg": "Wind ignored: a tailwind from source to observer increases the ground speed of sound to v_eff = v + v_wind = 358 m/s."}
    ],
    ["343\\s*\\+\\s*15|358", "358\\s*-\\s*30|328"],
    r"Replace $v$ with $v_{\text{eff}} = v + v_{\text{wind}}$ in $f' = f\frac{v_{\text{eff}}}{v_{\text{eff}} - v_s}$.",
    f"With the wind blowing toward the listener, $v_{{\\text{{eff}}}} = 343 + 15.0 = 358.0\\text{{ m/s}}$. Then $f' = 600\\left(\\frac{{358.0}}{{358.0 - 30.0}}\\right) = {f25:.1f}\\text{{ Hz}}$."
))

assert len(questions) == 25
from collections import Counter
print("TOTAL ESSAY Qs:", len(questions))
print("By Difficulty:", dict(Counter(q["difficulty"] for q in questions)))
with open("artifacts/file_generation/ttl=63d/intermediate/qb/doppler_25.json", "w", encoding="utf-8") as f:
    json.dump(questions, f, indent=2)
print("Saved doppler_25.json successfully!")
