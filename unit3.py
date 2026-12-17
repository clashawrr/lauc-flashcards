# unit3.py: only the Unit 3 study content. main.py reads it and draws the screens.
#
# How it is arranged:
#   TITLE  = name of the unit
#   TOPICS = list of topics; each topic has a name, a colour and a list of cards
#   card   = title, sections (numbered boxes) and "remember" points
#   section = heading, colour, points (bullet lines) and formula ("" means none)
# Colours you can use: blue, green, orange, purple, red, yellow
# [ ] holds a list, { } holds label: value pairs, and commas separate items.

TITLE = "Unit 3: Differential Equations"

TOPICS = [
    # ---------- Topic: Exact Equations ----------
    {
        "name": "Exact Equations",
        "colour": "blue",
        "cards": [
            {
                "title": "First-Order, First-Degree DE",
                "sections": [
                    {
                        "heading": "Forms",
                        "colour": "blue",
                        "points": ["dy/dx = M(x, y) / N(x, y)", "Can be rewritten in the standard form below."],
                        "formula": r"M\,dx+N\,dy=0",
                    },
                    {
                        "heading": "Linear DE (LDE)",
                        "colour": "green",
                        "points": ["dy/dx + P y = Q, with P and Q functions of x."],
                        "formula": r"\mathrm{IF}=e^{\int P\,dx},\qquad y\cdot\mathrm{IF}=\int Q\cdot\mathrm{IF}\,dx+C",
                    },
                ],
                "remember": ["Order = number of arbitrary constants in the general solution."],
            },
            {
                "title": "Exact Differential Equation",
                "sections": [
                    {
                        "heading": "Definition",
                        "colour": "blue",
                        "points": ["M dx + N dy = 0 is exact if some function u(x, y) exists with:"],
                        "formula": r"M\,dx+N\,dy=du",
                    },
                    {
                        "heading": "Test (important)",
                        "colour": "orange",
                        "points": ["Differentiate M by y and N by x. They must match."],
                        "formula": r"\frac{\partial M}{\partial y}=\frac{\partial N}{\partial x}",
                    },
                ],
                "remember": ["∂ is a partial derivative: treat the other letter as a constant."],
            },
            {
                "title": "General Solution",
                "sections": [
                    {
                        "heading": "Usual form",
                        "colour": "green",
                        "points": ["Integrate M keeping y constant.", "Then add only the terms of N free from x."],
                        "formula": r"\int M\,dx\;(y\ \mathrm{const})+\int\left(N\ \mathrm{terms\ free\ from\ }x\right)dy=C",
                    },
                    {
                        "heading": "Alternate form",
                        "colour": "purple",
                        "points": ["Use this if ∫M dx is difficult."],
                        "formula": r"\int N\,dy\;(x\ \mathrm{const})+\int\left(M\ \mathrm{terms\ free\ from\ }y\right)dx=C",
                    },
                ],
                "remember": ["C is the arbitrary constant."],
            },
            {
                "title": "Homogeneous: How to Check",
                "sections": [
                    {
                        "heading": "Degree test",
                        "colour": "blue",
                        "points": ["Every term in M and N has the same total degree."],
                        "formula": "",
                    },
                    {
                        "heading": "Scaling test",
                        "colour": "green",
                        "points": ["Put x → xt, y → yt. A power of t must come out common and cancel."],
                        "formula": "",
                    },
                    {
                        "heading": "Counter-example",
                        "colour": "red",
                        "points": ["(x² + y² + 1) dx + (y² + xy) dy = 0 is NOT homogeneous: the 1 has degree 0."],
                        "formula": "",
                    },
                ],
                "remember": ["Same degree everywhere = homogeneous."],
            },
        ],
    },
    # ---------- Topic: Integrating Factors ----------
    {
        "name": "Integrating Factors",
        "colour": "purple",
        "cards": [
            {
                "title": "Non-Exact Equations",
                "sections": [
                    {
                        "heading": "When",
                        "colour": "red",
                        "points": ["The exactness test fails."],
                        "formula": r"\frac{\partial M}{\partial y}\neq\frac{\partial N}{\partial x}",
                    },
                    {
                        "heading": "Fix",
                        "colour": "green",
                        "points": ["Multiply the whole equation by an integrating factor (IF).", "Then solve it as exact."],
                        "formula": "",
                    },
                ],
                "remember": ["Any non-zero constant multiple of an IF is also an IF."],
            },
            {
                "title": "Rule 1: Homogeneous",
                "sections": [
                    {
                        "heading": "Use when",
                        "colour": "blue",
                        "points": ["M dx + N dy = 0 is homogeneous."],
                        "formula": r"\mathrm{IF}=\frac{1}{xM+yN},\quad xM+yN\neq 0",
                    },
                ],
                "remember": ["Homogeneous goes with PLUS."],
            },
            {
                "title": "Rule 2: y f(xy) dx + x g(xy) dy = 0",
                "sections": [
                    {
                        "heading": "Use when",
                        "colour": "orange",
                        "points": ["y is common in M, x is common in N, and the rest depends on the product xy."],
                        "formula": r"\mathrm{IF}=\frac{1}{xM-yN},\quad xM-yN\neq 0",
                    },
                ],
                "remember": ["This form goes with MINUS."],
            },
            {
                "title": "Rule 3: Function of x Only",
                "sections": [
                    {
                        "heading": "Check",
                        "colour": "blue",
                        "points": ["Divide the difference by N."],
                        "formula": r"\frac{1}{N}\left(\frac{\partial M}{\partial y}-\frac{\partial N}{\partial x}\right)=f(x)",
                    },
                    {
                        "heading": "Then",
                        "colour": "green",
                        "points": ["Use:"],
                        "formula": r"\mathrm{IF}=e^{\int f(x)\,dx}",
                    },
                ],
                "remember": ["Divide by N: M's derivative comes first."],
            },
            {
                "title": "Rule 4: Function of y Only",
                "sections": [
                    {
                        "heading": "Check",
                        "colour": "blue",
                        "points": ["Divide the difference by M."],
                        "formula": r"\frac{1}{M}\left(\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}\right)=f(y)",
                    },
                    {
                        "heading": "Then",
                        "colour": "green",
                        "points": ["Use:"],
                        "formula": r"\mathrm{IF}=e^{\int f(y)\,dy}",
                    },
                ],
                "remember": ["Divide by M: N's derivative comes first."],
            },
        ],
    },
    # ---------- Topic: Solved Examples ----------
    {
        "name": "Solved Examples",
        "colour": "green",
        "cards": [
            {
                "title": "Exact: Trig and Exponential",
                "sections": [
                    {
                        "heading": "Question",
                        "colour": "blue",
                        "points": ["(sin x cos y + e^(2x)) dx + (cos x sin y + tan y) dy = 0"],
                        "formula": "",
                    },
                    {
                        "heading": "Test",
                        "colour": "green",
                        "points": ["Both partial derivatives equal −sin x sin y, so it is exact."],
                        "formula": "",
                    },
                ],
                "remember": ["−cos x cos y + e^(2x)/2 + ln|sec y| = C"],
            },
            {
                "title": "Rule 1 Example",
                "sections": [
                    {
                        "heading": "Question",
                        "colour": "blue",
                        "points": ["x(x − y) dy/dx = y(x + y)", "M = xy + y²,  N = xy − x²"],
                        "formula": r"\mathrm{IF}=\frac{1}{2xy^2}",
                    },
                    {
                        "heading": "After multiplying",
                        "colour": "orange",
                        "points": ["M' = 1/(2y) + 1/(2x)", "N' = −x/(2y²) + 1/(2y)"],
                        "formula": "",
                    },
                ],
                "remember": ["x/y + log x + log y = C"],
            },
            {
                "title": "Rule 2 Example",
                "sections": [
                    {
                        "heading": "Question",
                        "colour": "blue",
                        "points": ["(x²y² + 2) y dx + (2 − x²y²) x dy = 0"],
                        "formula": r"\mathrm{IF}=\frac{1}{2x^3y^3}",
                    },
                ],
                "remember": ["log(x/y) − 1/(x²y²) = C"],
            },
            {
                "title": "Rule 3 Example",
                "sections": [
                    {
                        "heading": "Question",
                        "colour": "blue",
                        "points": ["(x² + y² + 1) dx − 2xy dy = 0"],
                        "formula": r"f(x)=-\frac{2}{x},\quad \mathrm{IF}=\frac{1}{x^2}",
                    },
                ],
                "remember": ["x − y²/x − 1/x = C"],
            },
            {
                "title": "Rule 4 Example",
                "sections": [
                    {
                        "heading": "Question",
                        "colour": "blue",
                        "points": ["y log y dx + (x − log y) dy = 0"],
                        "formula": r"f(y)=-\frac{1}{y},\quad \mathrm{IF}=\frac{1}{y}",
                    },
                ],
                "remember": ["x log y − (log y)²/2 = C"],
            },
            {
                "title": "Rule 3 Example (Trig)",
                "sections": [
                    {
                        "heading": "Question",
                        "colour": "blue",
                        "points": ["(tan y − 3x⁴) dx − (x sec²y − x² cos y) dy = 0"],
                        "formula": r"f(x)=-\frac{2}{x},\quad \mathrm{IF}=\frac{1}{x^2}",
                    },
                ],
                "remember": ["sin y − tan y/x − x³ = C"],
            },
        ],
    },
    # ---------- Topic: Circuits ----------
    {
        "name": "Circuits",
        "colour": "orange",
        "cards": [
            {
                "title": "Circuit Building Blocks",
                "sections": [
                    {
                        "heading": "Voltage drops",
                        "colour": "blue",
                        "points": ["Resistor: V = IR", "Inductor: V = L dI/dt", "Capacitor: V = q/C"],
                        "formula": r"I=\frac{dq}{dt},\qquad q=\int I\,dt",
                    },
                ],
                "remember": ["Start with KVL: voltage drops add up to E."],
            },
            {
                "title": "R-L Series Circuit",
                "sections": [
                    {
                        "heading": "Equation",
                        "colour": "blue",
                        "points": ["IR + L dI/dt = E"],
                        "formula": r"\frac{dI}{dt}+\frac{R}{L}I=\frac{E}{L}",
                    },
                    {
                        "heading": "Solve",
                        "colour": "green",
                        "points": ["IF = e^(Rt/L)", "I = 0 at t = 0"],
                        "formula": r"I=\frac{E}{R}\left(1-e^{-Rt/L}\right)",
                    },
                ],
                "remember": ["Maximum current = E/R, as t → ∞."],
            },
            {
                "title": "R-C Series Circuit",
                "sections": [
                    {
                        "heading": "Equation",
                        "colour": "blue",
                        "points": ["IR + q/C = E"],
                        "formula": r"\frac{dq}{dt}+\frac{q}{RC}=\frac{E}{R}",
                    },
                    {
                        "heading": "Solve",
                        "colour": "green",
                        "points": ["IF = e^(t/RC)", "q = 0 at t = 0"],
                        "formula": r"q=EC\left(1-e^{-t/RC}\right)",
                    },
                    {
                        "heading": "Current",
                        "colour": "orange",
                        "points": ["Differentiate q."],
                        "formula": r"I=\frac{E}{R}\,e^{-t/RC}",
                    },
                ],
                "remember": ["The coefficient of q is 1/(RC)."],
            },
            {
                "title": "Circuit Numericals",
                "sections": [
                    {
                        "heading": "R-L",
                        "colour": "blue",
                        "points": ["R = 20 Ω, L = 0.5 H, E = 20 V"],
                        "formula": r"I=1-e^{-40t}",
                    },
                    {
                        "heading": "R-L",
                        "colour": "green",
                        "points": ["R = 100 Ω, L = 0.5 H, E = 20 V"],
                        "formula": r"I=0.2\left(1-e^{-200t}\right)",
                    },
                    {
                        "heading": "R-C",
                        "colour": "orange",
                        "points": ["R = 20 Ω, C = 0.01 F, E = 10 V"],
                        "formula": r"q=0.1\left(1-e^{-5t}\right),\quad I=0.5\,e^{-5t}",
                    },
                ],
                "remember": ["Time for R-L current to reach 90% of maximum: t = (L/R) ln 10."],
            },
        ],
    },
    # ---------- Topic: Growth & Decay ----------
    {
        "name": "Growth & Decay",
        "colour": "red",
        "cards": [
            {
                "title": "Law of Growth and Decay",
                "sections": [
                    {
                        "heading": "Model",
                        "colour": "blue",
                        "points": ["Rate of change is proportional to the amount present."],
                        "formula": r"\frac{dy}{dt}=ky\ \mathrm{(growth)},\qquad \frac{dy}{dt}=-ky\ \mathrm{(decay)}",
                    },
                    {
                        "heading": "Integrated",
                        "colour": "green",
                        "points": ["Separate variables and integrate between two times."],
                        "formula": r"\log\frac{y_2}{y_1}=\pm k(t_2-t_1)",
                    },
                ],
                "remember": ["Here log means the natural log (ln)."],
            },
            {
                "title": "Yeast Ferment Example",
                "sections": [
                    {
                        "heading": "Given",
                        "colour": "blue",
                        "points": ["Growth is proportional to amount. It doubles in 3 hours."],
                        "formula": r"k=\frac{\log 2}{3}",
                    },
                    {
                        "heading": "Answers",
                        "colour": "green",
                        "points": ["After 9 hours: 8 times the start.", "Becomes 16 times at t = 12 hours."],
                        "formula": "",
                    },
                ],
                "remember": ["Doubling every 3 h: 2, 4, 8, 16."],
            },
            {
                "title": "Half-Life",
                "sections": [
                    {
                        "heading": "Given",
                        "colour": "blue",
                        "points": ["Mass m₁ at time t₁ and m₂ at time t₂."],
                        "formula": "",
                    },
                    {
                        "heading": "Result",
                        "colour": "orange",
                        "points": ["Put y₂ = y₁/2 in the decay law."],
                        "formula": r"t_{1/2}=\frac{(t_2-t_1)\log 2}{\log(m_1/m_2)}",
                    },
                ],
                "remember": ["m₁ > m₂ in decay, so the result is positive."],
            },
            {
                "title": "Conversion of a Substance",
                "sections": [
                    {
                        "heading": "Model",
                        "colour": "blue",
                        "points": ["Rate is proportional to the UNCONVERTED amount, 100 − x."],
                        "formula": r"\log\frac{100-x}{100}=-kt",
                    },
                    {
                        "heading": "Method",
                        "colour": "green",
                        "points": ["Find k from the given data.", "Find the amount remaining x' at the new time."],
                        "formula": r"\mathrm{Converted}=100-x'",
                    },
                ],
                "remember": ["x is what has converted; 100 − x is what remains."],
            },
        ],
    },
    # ---------- Topic: Formula Sheet ----------
    {
        "name": "Formula Sheet",
        "colour": "yellow",
        "cards": [
            {
                "title": "Derivatives",
                "sections": [
                    {
                        "heading": "Basics",
                        "colour": "blue",
                        "points": ["xⁿ → n xⁿ⁻¹", "log x → 1/x", "eˣ → eˣ", "aˣ → aˣ log a"],
                        "formula": "",
                    },
                    {
                        "heading": "Trigonometry",
                        "colour": "green",
                        "points": ["sin x → cos x", "cos x → −sin x", "tan x → sec²x", "cot x → −cosec²x", "sec x → sec x tan x", "cosec x → −cosec x cot x"],
                        "formula": "",
                    },
                ],
                "remember": ["sin ax → a cos ax: multiply by a."],
            },
            {
                "title": "Integrals",
                "sections": [
                    {
                        "heading": "Basics",
                        "colour": "blue",
                        "points": ["∫xⁿ dx = xⁿ⁺¹/(n+1), n ≠ −1", "∫dx/x = log|x|", "∫eˣ dx = eˣ", "∫aˣ dx = aˣ/log a"],
                        "formula": "",
                    },
                    {
                        "heading": "Trigonometry",
                        "colour": "green",
                        "points": ["∫sin x dx = −cos x", "∫cos x dx = sin x", "∫tan x dx = log|sec x|", "∫sec²x dx = tan x", "∫cosec²x dx = −cot x"],
                        "formula": "",
                    },
                ],
                "remember": ["∫cos ax dx = (sin ax)/a: divide by a."],
            },
            {
                "title": "Inverse Trig Integrals",
                "sections": [
                    {
                        "heading": "Standard results",
                        "colour": "purple",
                        "points": ["∫dx/√(a² − x²) = sin⁻¹(x/a)", "∫dx/(x² + a²) = (1/a) tan⁻¹(x/a)", "∫dx/(x√(x² − a²)) = (1/a) sec⁻¹(x/a)"],
                        "formula": "",
                    },
                ],
                "remember": ["The sin⁻¹ result has NO 1/a in front."],
            },
        ],
    },
]