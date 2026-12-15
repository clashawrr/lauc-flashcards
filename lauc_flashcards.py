
# LAUC - Combined Unit 3 and Unit 4 Flash Cards
# Setup: pip3 install PySide6 matplotlib
# Run:   python3 lauc_flashcards_merged.py
# Keys: Left/Right = Previous/Next, Esc = Home, B = Bookmark
# Progress is saved in flashcard_progress.json.
# Unit 3 and Unit 4 content is embedded in this single file.\n# Equations are rendered with Matplotlib MathText (LaTeX-style notation).

import json
import os
import re
import sys
from io import BytesIO

from PySide6.QtCore import Qt
from PySide6.QtGui import QFontDatabase, QShortcut, QKeySequence, QPixmap
from PySide6.QtWidgets import (
    QApplication, QFrame, QGridLayout, QHBoxLayout, QLabel,
    QPushButton, QScrollArea, QStackedWidget, QVBoxLayout, QWidget
 )

# Matplotlib MathText renders LaTeX-style equations without a system LaTeX install.
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg

BG, PANEL, PANEL_LINE = "#12161C", "#1C222B", "#2A323E"
TXT, MUTED = "#E8ECF2", "#8A94A3"
PAPER, INK = "#FCFBF6", "#1B1F3B"
BLUE = ("#3B82F6", "#EEF5FF")
GREEN = ("#22A55B", "#EEFAF2")
ORANGE = ("#F08C1A", "#FFF4E3")
PURPLE = ("#8B5CF6", "#F4EFFF")
RED = ("#E5484D", "#FFF0F0")
YELLOW = ("#EAB308", "#FFFBE6")

# All mathematical expressions are stored as LaTeX and rendered as equation images.
# Notation follows the uploaded Unit 4 handwritten notes: D, phi(D), A.E.,
# y_c (C.F.), y_p (P.I.), f(x), and W.

def section(heading, palette, lines=(), formula=None):
    return (heading, palette, list(lines), formula)

def card(title, sections, remember, stable_id):
    return {"title": title, "sections": sections, "remember": remember,
            "_stable_id": stable_id}

TOPICS = [
    {
        "name": "Definition and Standard Form", "accent": "#3B82F6",
        "cards": [
            card("Linear Differential Equation of nth Order", [
                section("Definition", BLUE, [
                    "A differential equation is linear when y and all its derivatives occur only to the first power.",
                    "The coefficients may be constants or functions of x.",
                    "Products such as y y' or powers such as (y')^2 are not allowed."
                ], r"a_0(x)\frac{d^n y}{dx^n}+a_1(x)\frac{d^{n-1}y}{dx^{n-1}}+\cdots+a_n(x)y=f(x)"),
                section("Constant coefficients", GREEN, [
                    "For constant coefficients, a_0, a_1, ..., a_n do not depend on x."
                ], r"a_0\frac{d^n y}{dx^n}+a_1\frac{d^{n-1}y}{dx^{n-1}}+\cdots+a_n y=f(x)")
            ], ["The highest derivative determines the order.",
                "The dependent variable and its derivatives must appear linearly."], "0-0"),
            card("Order and Degree", [
                section("Order", BLUE, [
                    "Order is the order of the highest derivative present in the equation."
                ], r"\frac{d^3y}{dx^3}+2\frac{d^2y}{dx^2}+y=0\quad\Rightarrow\quad\mathrm{Order}=3"),
                section("Degree", GREEN, [
                    "Degree is the power of the highest-order derivative after the equation is polynomial in derivatives."
                ], r"\left(\frac{d^2y}{dx^2}\right)^2+\frac{dy}{dx}+y=0\quad\Rightarrow\quad\mathrm{Degree}=2")
            ], ["Order means highest derivative order.",
                "Degree means the power of that highest-order derivative."], "0-1"),
            card("Differential Operator D", [
                section("Operator notation", BLUE, [
                    "As in the notes, D represents differentiation with respect to x."
                ], r"D=\frac{d}{dx},\qquad D^2=\frac{d^2}{dx^2},\qquad D^n=\frac{d^n}{dx^n}"),
                section("Polynomial in D", GREEN, [
                    "Using D, a constant-coefficient linear DE can be written compactly."
                ], r"(a_0D^n+a_1D^{n-1}+\cdots+a_{n-1}D+a_n)y=f(x)"),
                section("Operator function", ORANGE, [
                    "The polynomial in D is denoted by phi(D)."
                ], r"\phi(D)y=f(x)")
            ], ["D is an operator, not an unknown number.",
                "The notes use phi(D) for the differential operator."], "1-0"),
            card("Auxiliary Equation (A.E.)", [
                section("How to form A.E.", BLUE, [
                    "For the complementary function, first put the right-hand side equal to zero.",
                    "Then replace D by m in the operator polynomial."
                ], r"\phi(D)y=0\quad\Longrightarrow\quad\phi(m)=0"),
                section("Example", GREEN, [
                    "The roots of this quadratic are m = 2 and m = 3."
                ], r"(D^2-5D+6)y=0\quad\Rightarrow\quad m^2-5m+6=0")
            ], ["A.E. means auxiliary equation.",
                "The roots of the A.E. determine the complementary function y_c."], "1-1"),
            card("General Solution: C.F. and P.I.", [
                section("Complementary function", BLUE, [
                    "y_c is obtained by solving the associated homogeneous equation."
                ], r"\phi(D)y=0"),
                section("Particular integral", GREEN, [
                    "y_p is one particular solution of the non-homogeneous equation."
                ], r"y_p=\frac{1}{\phi(D)}f(x)"),
                section("Complete general solution", ORANGE, [
                    "Add the complementary function and the particular integral."
                ], r"y=y_c+y_p=\mathrm{C.F.}+\mathrm{P.I.}")
            ], ["Find y_c from the A.E.; find y_p from the forcing function f(x).",
                "Do not add a new arbitrary constant to y_p; constants are already included in y_c."], "0-3")
        ]
    },
    {
        "name": "General Method", "accent": "#22A55B",
        "cards": [
            card("C.F. for Distinct Real Roots", [
                section("Rule", BLUE, [
                    "If the A.E. has n distinct real roots m_1, m_2, ..., m_n, each root gives one exponential term."
                ], r"y_c=C_1e^{m_1x}+C_2e^{m_2x}+\cdots+C_ne^{m_nx}"),
                section("Example", GREEN, [
                    "For the roots 2 and 3, write one term for each root."
                ], r"y_c=C_1e^{2x}+C_2e^{3x}")
            ], ["Every distinct real root contributes one arbitrary constant."], "1-2"),
            card("C.F. for Repeated Real Roots", [
                section("Repeated root", BLUE, [
                    "If m is a real root repeated twice, multiply the second exponential term by x."
                ], r"y_c=(C_1+C_2x)e^{mx}"),
                section("Multiplicity three", GREEN, [
                    "For a root repeated three times, include powers up to x squared."
                ], r"y_c=(C_1+C_2x+C_3x^2)e^{mx}"),
                section("General multiplicity", ORANGE, [
                    "For multiplicity r, the polynomial multiplying the exponential has degree r minus one."
                ], r"y_c=e^{mx}(C_1+C_2x+\cdots+C_rx^{r-1})")
            ], ["The power of x increases from zero to r minus one."], "1-3"),
            card("C.F. for Complex Conjugate Roots", [
                section("Complex pair", BLUE, [
                    "If the A.E. has roots a plus or minus i beta, combine the conjugate exponentials into real sine and cosine terms."
                ], r"m=a\pm i\beta"),
                section("Complementary function", GREEN, [
                    "The real-valued C.F. contains both cosine and sine with the same exponential factor."
                ], r"y_c=e^{ax}(C_1\cos\beta x+C_2\sin\beta x)"),
                section("Example", ORANGE, [
                    "For roots 2 plus or minus 3i:"
                ], r"y_c=e^{2x}(C_1\cos 3x+C_2\sin 3x)")
            ], ["Complex roots of a real-coefficient A.E. occur in conjugate pairs."], "1-4"),
            card("General Method: Overall Procedure", [
                section("Step 1 — operator form", BLUE, [
                    "Write the given equation using D and identify phi(D) and f(x)."
                ], r"\phi(D)y=f(x)"),
                section("Step 2 — complementary function", GREEN, [
                    "Put f(x) = 0, form the A.E., solve for its roots, and construct y_c."
                ], r"\phi(m)=0\quad\Longrightarrow\quad y_c"),
                section("Step 3 — particular integral", ORANGE, [
                    "Apply the inverse operator to the right-hand side."
                ], r"y_p=\frac{1}{\phi(D)}f(x)"),
                section("Step 4 — final solution", PURPLE, [
                    "Combine both parts and substitute the result into the original equation to check it."
                ], r"\left[y=y_c+y_p\right]")
            ], ["C.F. solves the homogeneous equation.",
                "P.I. accounts for f(x).", "The complete solution is y_c + y_p."], "2-0"),
            card("General Method for a First-Order Equation", [
                section("Given form", BLUE, [
                    "The notes demonstrate the first-order linear equation with constant m."
                ], r"\frac{dy}{dx}-my=f(x)"),
                section("Integrating factor", GREEN, [
                    "Multiply throughout by the integrating factor e^{-mx}."
                ], r"\mathrm{I.F.}=e^{\int -m\,dx}=e^{-mx}"),
                section("Integrate", ORANGE, [
                    "The left side becomes the derivative of y e^{-mx}. Integrate both sides."
                ], r"\frac{d}{dx}(ye^{-mx})=e^{-mx}f(x)"),
                section("Solution", PURPLE, [
                    "Multiply by e^{mx} to obtain y."
                ], r"y=e^{mx}\left[\int e^{-mx}f(x)\,dx+C\right]")
            ], ["Use the integrating factor for a first-order linear equation.",
                "The constant of integration is part of the complementary function."], "unit4-general-first-order"),
            card("General PI by Inverse Operator", [
                section("Starting formula", BLUE, [
                    "For a constant-coefficient equation, write P.I. as the inverse operator acting on f(x)."
                ], r"y_p=\frac{1}{\phi(D)}f(x)"),
                section("Factor the operator", GREEN, [
                    "When possible, factor phi(D) into simpler operators and apply them successively."
                ], r"\phi(D)=(D-a)(D-b)"),
                section("Integration form", ORANGE, [
                    "For a first-order factor D-a, the inverse operator can be evaluated by integration."
                ], r"\frac{1}{D-a}f(x)=e^{ax}\int e^{-ax}f(x)\,dx")
            ], ["Keep the operator order clear.",
                "Evaluate the integrations carefully; use integration by parts when needed."], "unit4-general-inverse-operator"),
        ]
    },
    {
        "name": "Shortcut Methods", "accent": "#F08C1A",
        "cards": [
            card("Shortcut 1: Exponential e^{ax}", [
                section("Direct substitution", BLUE, [
                    "For f(x) = e^{ax}, replace D by a in phi(D), provided phi(a) is not zero."
                ], r"y_p=\frac{e^{ax}}{\phi(a)},\qquad\phi(a)\ne0"),
                section("Failure case: simple root", ORANGE, [
                    "If phi(a) = 0 and a is a simple root, use the modified formula."
                ], r"y_p=\frac{x e^{ax}}{\phi'(a)},\qquad\phi'(a)\ne0"),
                section("Repeated root", GREEN, [
                    "If a is a root of multiplicity r, use the r-th derivative of phi."
                ], r"y_p=\frac{x^r e^{ax}}{r!\,\phi^{(r)}(a)}")
            ], ["First check phi(a).", "Never divide by zero."], "2-1"),
            card("Shortcut 2: Exponential e^{ax}v", [
                section("Shift rule", BLUE, [
                    "When the right-hand side is e^{ax} times a function v(x), shift D to D+a."
                ], r"\frac{1}{\phi(D)}\left(e^{ax}v\right)=e^{ax}\frac{1}{\phi(D+a)}v"),
                section("Why it works", GREEN, [
                    "Move the exponential outside, then operate on v(x) using the shifted operator."
                ], r"e^{-ax}D e^{ax}=D+a")
            ], ["This is the shift rule shown in the notes.",
                "Replace every D in phi(D) by D+a."], "unit4-shortcut-shift"),
            card("Shortcut 3: Exponential a^x", [
                section("Convert the base", BLUE, [
                    "Write a^x as an exponential with exponent x log(a)."
                ], r"a^x=e^{x\log a}"),
                section("Substitution", GREEN, [
                    "Replace D by log(a), provided the denominator is non-zero."
                ], r"y_p=\frac{a^x}{\phi(\log a)}")
            ], ["Use log(a), not a, when the forcing term is a^x."], "unit4-shortcut-a-power-x"),
            card("Shortcut 4: Constant Function", [
                section("Direct substitution", BLUE, [
                    "For a constant right-hand side k, replace D by zero."
                ], r"f(x)=k\quad\Longrightarrow\quad y_p=\frac{k}{\phi(0)},\quad\phi(0)\ne0"),
                section("Condition", ORANGE, [
                    "If phi(0) = 0, the direct formula fails and a modified method is required."
                ], r"\phi(0)=0")
            ], ["A constant corresponds to D = 0."], "unit4-shortcut-constant"),
            card("Shortcut 5: Sine and Cosine", [
                section("Even polynomial rule", BLUE, [
                    "For an even polynomial in D, replace D squared by minus a squared."
                ], r"\phi(D)=g(D^2)\quad\Longrightarrow\quad D^2=-a^2"),
                section("Direct formula", GREEN, [
                    "Use this when g(-a^2) is non-zero."
                ], r"y_p=\frac{\sin ax}{g(-a^2)}\quad\mathrm{or}\quad y_p=\frac{\cos ax}{g(-a^2)}"),
                section("Failure case", ORANGE, [
                    "If g(-a squared) = 0 for a simple root, use the modified resonance formula; sine and cosine have different phases."
                ], r"\sin ax:\ y_p=-\frac{x\cos ax}{2a\,g'(-a^2)},\qquad \cos ax:\ y_p=\frac{x\sin ax}{2a\,g'(-a^2)}")
            ], ["The D squared substitution applies to an even polynomial in D.",
                "Check the denominator before using the shortcut."], "2-2"),
            card("Shortcut 6: Polynomial Right-Hand Side", [
                section("Polynomial rule", BLUE, [
                    "For f(x) = x^n, expand the inverse operator in ascending powers of D when the expansion is valid."
                ], r"y_p=\frac{1}{\phi(D)}x^n"),
                section("Expansion idea", GREEN, [
                    "Rewrite the denominator in the form 1 + X and use the geometric expansion."
                ], r"\frac{1}{1+X}=1-X+X^2-X^3+\cdots"),
                section("Stop the expansion", ORANGE, [
                    "Because repeated differentiation eventually makes a polynomial zero, stop when the next derivative vanishes."
                ], r"D^{n+1}x^n=0")
            ], ["Apply D successively to the polynomial.",
                "Do not keep terms whose derivatives are zero."], "2-3"),
            card("Shortcut Methods: Quick Selection", [
                section("Identify f(x)", BLUE, [
                    "Choose the rule from the form of the right-hand side."
                ], r"e^{ax}:D\to a,\quad a^x:D\to\log a,\quad k:D\to0,\quad \sin ax,\cos ax:D^2\to-a^2,\quad x^n:\mathrm{finite\ D-expansion}"),
                section("Check first", ORANGE, [
                    "If the substituted denominator is zero, use the corresponding failure or resonance rule."
                ], r"\phi(a)=0\quad\mathrm{or}\quad g(-a^2)=0")
            ], ["Identify the forcing function before choosing a shortcut.",
                "Check all non-zero conditions."], "2-4"),
        ]
    },
    {
        "name": "Variation of Parameters", "accent": "#8B5CF6",
        "cards": [
            card("Variation of Parameters: Idea", [
                section("Standard second-order equation", BLUE, [
                    "First divide by the coefficient of y double-prime so its coefficient becomes one."
                ], r"y''+P(x)y'+Q(x)y=f(x)"),
                section("Complementary function", GREEN, [
                    "Find two linearly independent solutions y_1 and y_2 of the homogeneous equation."
                ], r"y_c=C_1y_1+C_2y_2"),
                section("Assume a particular integral", ORANGE, [
                    "Replace the constants C_1 and C_2 by functions u(x) and v(x)."
                ], r"y_p=u y_1+v y_2")
            ], ["Variation of parameters is used to find P.I.",
                "The constants in C.F. are varied into functions."], "3-0"),
            card("Wronskian W", [
                section("Definition", BLUE, [
                    "The Wronskian is the determinant formed from the two independent solutions and their first derivatives."
                ], r"W=y_1y_2'-y_2y_1'"),
                section("Use", GREEN, [
                    "Calculate W before evaluating u and v."
                ], r"W\ne0")
            ], ["Use the same y_1 and y_2 found from the homogeneous equation."], "3-1"),
            card("Variation of Parameters: Find u and v", [
                section("Formula for u", BLUE, [
                    "Integrate minus y_2 times f(x), divided by W."
                ], r"u=-\int\frac{y_2 f(x)}{W}\,dx"),
                section("Formula for v", GREEN, [
                    "Integrate y_1 times f(x), divided by W."
                ], r"v=\int\frac{y_1 f(x)}{W}\,dx"),
                section("Particular integral", PURPLE, [
                    "Substitute u and v into the assumed form."
                ], r"y_p=u y_1+v y_2")
            ], ["The minus sign belongs in the formula for u.",
                "Do not add separate constants of integration to u and v; they are absorbed into C.F."], "unit4-variation-uv"),
            card("Variation of Parameters: Full Procedure", [
                section("Steps", BLUE, [
                    "1. Write the equation in standard form.",
                    "2. Solve the homogeneous equation to obtain y_1 and y_2.",
                    "3. Find the Wronskian W.",
                    "4. Calculate u and v using the two integrals.",
                    "5. Form y_p = u y_1 + v y_2."
                ], None),
                section("Complete solution", GREEN, [
                    "Add the particular integral to the complementary function."
                ], r"y=y_c+y_p=C_1y_1+C_2y_2+u y_1+v y_2")
            ], ["Standard form is essential.",
                "The two homogeneous solutions must be linearly independent."], "3-2"),
        ]
    },
    {
        "name": "Engineering Applications", "accent": "#E5484D",
        "cards": [
            card("Mass-Spring System", [
                section("Restoring force", BLUE, [
                    "A spring exerts a restoring force opposite to displacement x."
                ], r"F_s=-kx"),
                section("Equation of motion", GREEN, [
                    "By Newton's second law, mass times acceleration equals the net force. For free undamped motion:"
                ], r"m\frac{d^2x}{dt^2}+kx=0"),
                section("Natural frequency", ORANGE, [
                    "The natural angular frequency depends on spring stiffness and mass."
                ], r"\omega_n=\sqrt{\frac{k}{m}}")
            ], ["m is mass, k is spring constant, and x is displacement.",
                "The model is a second-order homogeneous linear DE."], "unit4-mass-spring"),
            card("Damped and Forced Spring System", [
                section("Full equation", BLUE, [
                    "Damping force opposes velocity; F(t) is an external applied force."
                ], r"m x''+c x'+kx=F(t)"),
                section("Meaning of terms", GREEN, [
                    "m x double-prime is the inertia term; c x-prime is damping; kx is the spring restoring term."
                ], r"m\frac{d^2x}{dt^2}+c\frac{dx}{dt}+kx=F(t)"),
                section("Free and forced motion", ORANGE, [
                    "Free motion has no external force; forced motion has a non-zero applied force."
                ], r"F(t)=0\quad\mathrm{(free)},\qquad F(t)\ne0\quad\mathrm{(forced)}")
            ], ["c is the damping coefficient.",
                "The equation is second order because acceleration is the highest derivative."], "unit4-damped-spring"),
            card("Electrical Circuit: Basic Relations", [
                section("Current and charge", BLUE, [
                    "Current is the rate of change of charge."
                ], r"i=\frac{dq}{dt}"),
                section("Resistor", GREEN, [
                    "Voltage across a resistor is resistance multiplied by current."
                ], r"V_R=Ri"),
                section("Inductor and capacitor", ORANGE, [
                    "Inductor voltage depends on the rate of change of current; capacitor voltage depends on charge."
                ], r"V_L=L\frac{di}{dt},\qquad V_C=\frac{q}{C}")
            ], ["R is resistance, L is inductance, and C is capacitance.",
                "Use i = dq/dt to convert between charge and current."], "4-0"),
            card("Series RL Circuit", [
                section("Kirchhoff's voltage law", BLUE, [
                    "The sum of the resistor and inductor voltage drops equals the applied voltage E(t)."
                ], r"L\frac{di}{dt}+Ri=E(t)"),
                section("Order", GREEN, [
                    "The highest derivative is the first derivative of current, so this is a first-order DE."
                ], r"\frac{di}{dt}")
            ], ["L is inductance; R is resistance; E(t) is the source voltage."], "4-1"),
            card("Series RC Circuit", [
                section("Equation in charge", BLUE, [
                    "Use i = dq/dt and capacitor voltage q/C."
                ], r"R\frac{dq}{dt}+\frac{q}{C}=E(t)"),
                section("Order", GREEN, [
                    "The equation is first order in charge q."
                ], r"i=\frac{dq}{dt}")
            ], ["The equation models charging and discharging of a capacitor."], "4-2"),
            card("Series RLC Circuit", [
                section("Equation in charge", BLUE, [
                    "Apply Kirchhoff's voltage law to the resistor, inductor and capacitor."
                ], r"L\frac{d^2q}{dt^2}+R\frac{dq}{dt}+\frac{q}{C}=E(t)"),
                section("Order", GREEN, [
                    "The highest derivative is the second derivative of charge."
                ], r"\frac{d^2q}{dt^2}")
            ], ["The series RLC equation is second order.",
                "The current is the first derivative of charge."], "4-3"),
            card("Kirchhoff's Voltage Law", [
                section("Law", BLUE, [
                    "The algebraic sum of voltage drops around a closed loop equals the applied source voltage."
                ], r"V_R+V_L+V_C=E(t)"),
                section("Substitute element relations", GREEN, [
                    "Use the resistor, inductor and capacitor voltage relations to form the circuit DE."
                ], r"Ri+L\frac{di}{dt}+\frac{q}{C}=E(t)")
            ], ["KVL is the starting point for series RL, RC and RLC circuit equations."], "4-4"),
        ]
    }
]

UNIT4_TOPICS = TOPICS

# Unit 3 content embedded directly from the supplied unit3.py.
UNIT3_RAW = [{'name': 'Exact Equations', 'colour': 'blue', 'cards': [{'title': 'First-Order, First-Degree DE', 'sections': [{'heading': 'Forms', 'colour': 'blue', 'points': ['dy/dx = M(x, y) / N(x, y)', 'Can be rewritten in the standard form below.'], 'formula': 'M dx + N dy = 0'}, {'heading': 'Linear DE (LDE)', 'colour': 'green', 'points': ['dy/dx + P y = Q, with P and Q functions of x.'], 'formula': 'IF = e^(∫P dx),   y·IF = ∫Q·IF dx + C'}], 'remember': ['Order = number of arbitrary constants in the general solution.']}, {'title': 'Exact Differential Equation', 'sections': [{'heading': 'Definition', 'colour': 'blue', 'points': ['M dx + N dy = 0 is exact if some function u(x, y) exists with:'], 'formula': 'M dx + N dy = du'}, {'heading': 'Test (important)', 'colour': 'orange', 'points': ['Differentiate M by y and N by x. They must match.'], 'formula': '∂M/∂y = ∂N/∂x'}], 'remember': ['∂ is a partial derivative: treat the other letter as a constant.']}, {'title': 'General Solution', 'sections': [{'heading': 'Usual form', 'colour': 'green', 'points': ['Integrate M keeping y constant.', 'Then add only the terms of N free from x.'], 'formula': r'\underset{\text{y const}}{\int} M\,dx + \underset{\text{terms free from x}}{\int} N\,dy = C'}, {'heading': 'Alternate form', 'colour': 'purple', 'points': ['Use this if ∫M dx is difficult.'], 'formula': r'\underset{\text{x const}}{\int} N\,dy + \underset{\text{terms free from y}}{\int} M\,dx = C'}], 'remember': ['C is the arbitrary constant.']}, {'title': 'Homogeneous: How to Check', 'sections': [{'heading': 'Degree test', 'colour': 'blue', 'points': ['Every term in M and N has the same total degree.'], 'formula': ''}, {'heading': 'Scaling test', 'colour': 'green', 'points': ['Put x → xt, y → yt. A power of t must come out common and cancel.'], 'formula': ''}, {'heading': 'Counter-example', 'colour': 'red', 'points': ['(x² + y² + 1) dx + (y² + xy) dy = 0 is NOT homogeneous: the 1 has degree 0.'], 'formula': ''}], 'remember': ['Same degree everywhere = homogeneous.']}]}, {'name': 'Integrating Factors', 'colour': 'purple', 'cards': [{'title': 'Non-Exact Equations', 'sections': [{'heading': 'When', 'colour': 'red', 'points': ['The exactness test fails.'], 'formula': '∂M/∂y ≠ ∂N/∂x'}, {'heading': 'Fix', 'colour': 'green', 'points': ['Multiply the whole equation by an integrating factor (IF).', 'Then solve it as exact.'], 'formula': ''}], 'remember': ['Any non-zero constant multiple of an IF is also an IF.']}, {'title': 'Rule 1: Homogeneous', 'sections': [{'heading': 'Use when', 'colour': 'blue', 'points': ['M dx + N dy = 0 is homogeneous.'], 'formula': 'IF = 1 / (xM + yN),   xM + yN ≠ 0'}], 'remember': ['Homogeneous goes with PLUS.']}, {'title': 'Rule 2: y f(xy) dx + x g(xy) dy = 0', 'sections': [{'heading': 'Use when', 'colour': 'orange', 'points': ['y is common in M, x is common in N, and the rest depends on the product xy.'], 'formula': 'IF = 1 / (xM − yN),   xM − yN ≠ 0'}], 'remember': ['This form goes with MINUS.']}, {'title': 'Rule 3: Function of x Only', 'sections': [{'heading': 'Check', 'colour': 'blue', 'points': ['Divide the difference by N.'], 'formula': '(1/N)(∂M/∂y − ∂N/∂x) = f(x)'}, {'heading': 'Then', 'colour': 'green', 'points': ['Use:'], 'formula': 'IF = e^(∫f(x) dx)'}], 'remember': ["Divide by N: M's derivative comes first."]}, {'title': 'Rule 4: Function of y Only', 'sections': [{'heading': 'Check', 'colour': 'blue', 'points': ['Divide the difference by M.'], 'formula': '(1/M)(∂N/∂x − ∂M/∂y) = f(y)'}, {'heading': 'Then', 'colour': 'green', 'points': ['Use:'], 'formula': 'IF = e^(∫f(y) dy)'}], 'remember': ["Divide by M: N's derivative comes first."]}]}, {'name': 'Solved Examples', 'colour': 'green', 'cards': [{'title': 'Exact: Trig and Exponential', 'sections': [{'heading': 'Question', 'colour': 'blue', 'points': ['(sin x cos y + e^2x) dx + (cos x sin y + tan y) dy = 0'], 'formula': ''}, {'heading': 'Test', 'colour': 'green', 'points': ['Both partial derivatives equal −sin x sin y, so it is exact.'], 'formula': ''}], 'remember': ['−cos x cos y + e^2x/2 + ln|sec y| = C']}, {'title': 'Rule 1 Example', 'sections': [{'heading': 'Question', 'colour': 'blue', 'points': ['x(x − y) dy/dx = y(x + y)', 'M = xy + y²,  N = xy − x²'], 'formula': 'IF = 1/(2xy²)'}, {'heading': 'After multiplying', 'colour': 'orange', 'points': ["M' = 1/(2y) + 1/(2x)", "N' = −x/(2y²) + 1/(2y)"], 'formula': ''}], 'remember': ['x/y + log x + log y = C']}, {'title': 'Rule 2 Example', 'sections': [{'heading': 'Question', 'colour': 'blue', 'points': ['(x²y² + 2) y dx + (2 − x²y²) x dy = 0'], 'formula': 'IF = 1/(2x³y³)'}], 'remember': ['log(x/y) − 1/(x²y²) = C']}, {'title': 'Rule 3 Example', 'sections': [{'heading': 'Question', 'colour': 'blue', 'points': ['(x² + y² + 1) dx − 2xy dy = 0'], 'formula': 'f(x) = −2/x,   IF = 1/x²'}], 'remember': ['x − y²/x − 1/x = C']}, {'title': 'Rule 4 Example', 'sections': [{'heading': 'Question', 'colour': 'blue', 'points': ['y log y dx + (x − log y) dy = 0'], 'formula': 'f(y) = −1/y,   IF = 1/y'}], 'remember': ['x log y − (log y)²/2 = C']}, {'title': 'Rule 3 Example (Trig)', 'sections': [{'heading': 'Question', 'colour': 'blue', 'points': ['(tan y − 3x⁴) dx − (x sec²y − x² cos y) dy = 0'], 'formula': 'f(x) = −2/x,   IF = 1/x²'}], 'remember': ['sin y − tan y/x − x³ = C']}]}, {'name': 'Circuits', 'colour': 'orange', 'cards': [{'title': 'Circuit Building Blocks', 'sections': [{'heading': 'Voltage drops', 'colour': 'blue', 'points': ['Resistor: V = IR', 'Inductor: V = L dI/dt', 'Capacitor: V = q/C'], 'formula': 'I = dq/dt,   q = ∫I dt'}], 'remember': ['Start with KVL: voltage drops add up to E.']}, {'title': 'R-L Series Circuit', 'sections': [{'heading': 'Equation', 'colour': 'blue', 'points': ['IR + L dI/dt = E'], 'formula': 'dI/dt + (R/L) I = E/L'}, {'heading': 'Solve', 'colour': 'green', 'points': ['IF = e^(Rt/L)', 'I = 0 at t = 0'], 'formula': 'I = (E/R)(1 − e^(−Rt/L))'}], 'remember': ['Maximum current = E/R, as t → ∞.']}, {'title': 'R-C Series Circuit', 'sections': [{'heading': 'Equation', 'colour': 'blue', 'points': ['IR + q/C = E'], 'formula': 'dq/dt + q/(RC) = E/R'}, {'heading': 'Solve', 'colour': 'green', 'points': ['IF = e^(t/RC)', 'q = 0 at t = 0'], 'formula': 'q = EC(1 − e^(−t/RC))'}, {'heading': 'Current', 'colour': 'orange', 'points': ['Differentiate q.'], 'formula': 'I = (E/R) e^(−t/RC)'}], 'remember': ['The coefficient of q is 1/(RC).']}, {'title': 'Circuit Numericals', 'sections': [{'heading': 'R-L', 'colour': 'blue', 'points': ['R = 20 Ω, L = 0.5 H, E = 20 V'], 'formula': 'I = 1 − e^(−40t)'}, {'heading': 'R-L', 'colour': 'green', 'points': ['R = 100 Ω, L = 0.5 H, E = 20 V'], 'formula': 'I = 0.2(1 − e^(−200t))'}, {'heading': 'R-C', 'colour': 'orange', 'points': ['R = 20 Ω, C = 0.01 F, E = 10 V'], 'formula': 'q = 0.1(1 − e^(−5t)),  I = 0.5 e^(−5t)'}], 'remember': ['Time for R-L current to reach 90% of maximum: t = (L/R) ln 10.']}]}, {'name': 'Growth & Decay', 'colour': 'red', 'cards': [{'title': 'Law of Growth and Decay', 'sections': [{'heading': 'Model', 'colour': 'blue', 'points': ['Rate of change is proportional to the amount present.'], 'formula': 'dy/dt = ky (growth),   dy/dt = −ky (decay)'}, {'heading': 'Integrated', 'colour': 'green', 'points': ['Separate variables and integrate between two times.'], 'formula': 'log(y₂/y₁) = ±k(t₂ − t₁)'}], 'remember': ['Here log means the natural log (ln).']}, {'title': 'Yeast Ferment Example', 'sections': [{'heading': 'Given', 'colour': 'blue', 'points': ['Growth is proportional to amount. It doubles in 3 hours.'], 'formula': 'k = (log 2)/3'}, {'heading': 'Answers', 'colour': 'green', 'points': ['After 9 hours: 8 times the start.', 'Becomes 16 times at t = 12 hours.'], 'formula': ''}], 'remember': ['Doubling every 3 h: 2, 4, 8, 16.']}, {'title': 'Half-Life', 'sections': [{'heading': 'Given', 'colour': 'blue', 'points': ['Mass m₁ at time t₁ and m₂ at time t₂.'], 'formula': ''}, {'heading': 'Result', 'colour': 'orange', 'points': ['Put y₂ = y₁/2 in the decay law.'], 'formula': 't½ = (t₂ − t₁) log 2 / log(m₁/m₂)'}], 'remember': ['m₁ > m₂ in decay, so the result is positive.']}, {'title': 'Conversion of a Substance', 'sections': [{'heading': 'Model', 'colour': 'blue', 'points': ['Rate is proportional to the UNCONVERTED amount, 100 − x.'], 'formula': 'log((100 − x)/100) = −kt'}, {'heading': 'Method', 'colour': 'green', 'points': ['Find k from the given data.', "Find the amount remaining x' at the new time."], 'formula': "Converted = 100 − x'"}], 'remember': ['x is what has converted; 100 − x is what remains.']}]}, {'name': 'Formula Sheet', 'colour': 'yellow', 'cards': [{'title': 'Derivatives', 'sections': [{'heading': 'Basics', 'colour': 'blue', 'points': ['xⁿ → n xⁿ⁻¹', 'log x → 1/x', 'eˣ → eˣ', 'aˣ → aˣ log a'], 'formula': ''}, {'heading': 'Trigonometry', 'colour': 'green', 'points': ['sin x → cos x', 'cos x → −sin x', 'tan x → sec²x', 'cot x → −cosec²x', 'sec x → sec x tan x', 'cosec x → −cosec x cot x'], 'formula': ''}], 'remember': ['sin ax → a cos ax: multiply by a.']}, {'title': 'Integrals', 'sections': [{'heading': 'Basics', 'colour': 'blue', 'points': ['∫xⁿ dx = xⁿ⁺¹/(n+1), n ≠ −1', '∫dx/x = log|x|', '∫eˣ dx = eˣ', '∫aˣ dx = aˣ/log a'], 'formula': ''}, {'heading': 'Trigonometry', 'colour': 'green', 'points': ['∫sin x dx = −cos x', '∫cos x dx = sin x', '∫tan x dx = log|sec x|', '∫sec²x dx = tan x', '∫cosec²x dx = −cot x'], 'formula': ''}], 'remember': ['∫cos ax dx = (sin ax)/a: divide by a.']}, {'title': 'Inverse Trig Integrals', 'sections': [{'heading': 'Standard results', 'colour': 'purple', 'points': ['∫dx/√(a² − x²) = sin⁻¹(x/a)', '∫dx/(x² + a²) = (1/a) tan⁻¹(x/a)', '∫dx/(x√(x² − a²)) = (1/a) sec⁻¹(x/a)'], 'formula': ''}], 'remember': ['The sin⁻¹ result has NO 1/a in front.']}]}]

UNIT3_COLOURS = {
    "blue": BLUE, "green": GREEN, "orange": ORANGE,
    "purple": PURPLE, "red": RED, "yellow": YELLOW,
}
UNIT3_ACCENTS = {
    "blue": "#3B82F6", "green": "#22A55B", "orange": "#F08C1A",
    "purple": "#8B5CF6", "red": "#E5484D", "yellow": "#EAB308",
}
UNIT3_TOPICS = []
for topic_index, raw_topic in enumerate(UNIT3_RAW):
    converted_cards = []
    for card_index, raw_card in enumerate(raw_topic['cards']):
        converted_sections = []
        for raw_section in raw_card['sections']:
            palette = UNIT3_COLOURS.get(raw_section.get('colour', 'blue'), BLUE)
            formula = raw_section.get('formula') or None
            converted_sections.append(section(
                raw_section.get('heading', ''), palette,
                raw_section.get('points', []), formula
            ))
        converted_cards.append({
            'title': raw_card['title'],
            'sections': converted_sections,
            'remember': raw_card.get('remember', []),
            'id': f"u3-{topic_index}-{card_index}",
            'topic': raw_topic['name'],
        })
    topic_colour = raw_topic.get('colour', 'blue')
    UNIT3_TOPICS.append({
        'name': raw_topic['name'],
        'accent': UNIT3_ACCENTS.get(topic_colour, '#3B82F6'),
        'cards': converted_cards,
    })

UNIT_TOPICS = {3: UNIT3_TOPICS, 4: UNIT4_TOPICS}
UNIT_TITLES = {
    1: "Unit 1", 2: "Unit 2",
    3: "Unit 3: Differential Equations",
    4: "Unit 4: Linear Differential Equations",
}

# Preserve the IDs used by the previous app wherever the corresponding cards remain.
# New cards receive stable Unit 4 IDs, so progress is retained across future edits.
for topic_index, topic in enumerate(TOPICS):
    for card_index, item in enumerate(topic["cards"]):
        item["id"] = item.pop("_stable_id", f"unit4-{topic_index}-{card_index}")
        item["topic"] = topic["name"]

SAVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "flashcard_progress.json")


def load_state():
    try:
        with open(SAVE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        return {}


def save_state(state):
    try:
        with open(SAVE, "w", encoding="utf-8") as file:
            json.dump(state, file, indent=2)
    except OSError:
        pass


def pick_font(*names):
    available = set(QFontDatabase.families())
    return next((name for name in names if name in available), "Arial")


FONT = "Arial"


def label(text, css="", wrap=True, align=None):
    item = QLabel(text)
    item.setWordWrap(wrap)
    item.setTextFormat(Qt.PlainText)
    item.setStyleSheet("background:transparent;border:none;" + css)
    if align is not None:
        item.setAlignment(align)
    return item


def to_mathtext(source):
    """Return LaTeX MathText, preserving expressions already written in LaTeX."""
    value = source.strip().strip('$')
    if "\\" in value:
        return "$" + value + "$"
    value = value.replace('...', r'\ldots ')
    value = value.replace('!=', r'\ne ')
    value = value.replace('->', r'\longrightarrow ')
    value = re.sub(r'\bexp\(([^()]*)\)', r'e^{\1}', value)
    value = re.sub(
        r'\bIntegral\(([^()]*)\)',
        lambda m: r'\int ' + m.group(1) + r'\,dx', value
    )
    value = re.sub(r'\b(sin|cos|tan|log|ln)\b', r'\\\1', value)
    value = re.sub(r'\b(alpha|beta|gamma|theta|lambda|omega)\b', r'\\\1', value)
    value = re.sub(r'\b([A-Za-z])\^\(([^()]*)\)', r'\1^{\2}', value)
    value = re.sub(r'\b([A-Za-z])\^([0-9]+)', r'\1^{\2}', value)
    value = re.sub(r'\b([A-Za-z]+)([0-9]+)\b', r'\1_{\2}', value)
    value = re.sub(r'\[1/f\(([^()]*)\)\]', r'\\frac{1}{f(\1)}', value)
    value = value.replace('d/dx', r'\frac{d}{dx}')
    value = value.replace('*', r'\,')
    return '$' + value + '$'


def equation_part(line):
    """Do not parse prose for equations; formulas have dedicated LaTeX fields."""
    return None


class MathFormula(QLabel):
    """A cached, crisp equation image rendered from LaTeX-style MathText."""
    _cache = {}

    def __init__(self, source, color="#3B82F6", parent=None):
        super().__init__(parent)
        self.setAlignment(Qt.AlignCenter)
        self.setMinimumHeight(42)
        self.setWordWrap(False)
        self.setTextFormat(Qt.PlainText)
        self.setStyleSheet("background:transparent;border:none;")
        key = (source, color)
        pixmap = self._cache.get(key)
        if pixmap is None:
            try:
                expression = to_mathtext(source)
                fig = Figure(figsize=(7.5, 0.65), dpi=180, facecolor="white")
                canvas = FigureCanvasAgg(fig)
                fig.text(0.5, 0.5, expression, ha="center", va="center",
                         color=color, fontsize=17)
                output = BytesIO()
                fig.savefig(output, format="png", dpi=180,
                            facecolor="white", bbox_inches="tight", pad_inches=0.12)
                output.seek(0)
                pixmap = QPixmap()
                pixmap.loadFromData(output.getvalue(), "PNG")
                self._cache[key] = pixmap
            except Exception:
                # Keep the card usable if a formula contains unsupported notation.
                self.setText(source)
                self.setTextFormat(Qt.PlainText)
                self.setStyleSheet(
                    f"background:transparent;border:none;color:{color};"
                    "font-size:14px;font-weight:bold;"
                )
                return
        self.setPixmap(pixmap)
        self.setScaledContents(False)
        self.setMinimumHeight(max(42, pixmap.height() + 4))

    def resizeEvent(self, event):
        pixmap = self.pixmap()
        if pixmap and not pixmap.isNull():
            self.setPixmap(pixmap.scaled(
                max(1, self.width() - 12), max(1, self.height() - 4),
                Qt.KeepAspectRatio, Qt.SmoothTransformation
            ))
        super().resizeEvent(event)


class Click(QFrame):
    def __init__(self, callback):
        super().__init__()
        self.callback = callback
        self.setCursor(Qt.PointingHandCursor)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.callback()
        super().mousePressEvent(event)


class Window(QWidget):
    def __init__(self):
        super().__init__()

        global FONT
        FONT = pick_font("Arial", "Helvetica", "Liberation Sans")

        self.setWindowTitle("LAUC - Differential Equations Flash Cards")
        self.resize(440, 860)
        self.setMinimumSize(400, 700)
        self.setStyleSheet(
            f"QWidget{{background:{BG};color:{TXT};font-family:'{FONT}';}}"
        )

        self.state = load_state()
        self.stack = QStackedWidget()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.stack)

        self.mode = "home"
        self.current_unit = 4
        self.deck = []
        self.idx = 0

        QShortcut(QKeySequence(Qt.Key_Left), self, lambda: self.step(-1))
        QShortcut(QKeySequence(Qt.Key_Right), self, lambda: self.step(1))
        QShortcut(QKeySequence(Qt.Key_Escape), self, self.show_home)
        QShortcut(QKeySequence(Qt.Key_B), self, self.toggle_bm)

        self.show_home()

    def st(self, card_id):
        return self.state.setdefault(
            card_id, {"seen": False, "revise": False, "memo": False, "bm": False}
        )

    def all_cards(self):
        return [card for topic in TOPICS for card in topic["cards"]]

    def filtered(self, kind):
        cards = self.all_cards()
        if kind == "revise":
            return [card for card in cards if self.st(card["id"])["revise"]]
        if kind == "bm":
            return [card for card in cards if self.st(card["id"])["bm"]]
        if kind == "unseen":
            return [card for card in cards if not self.st(card["id"])["seen"]]
        return cards

    def set_page(self, widget):
        while self.stack.count():
            old = self.stack.widget(0)
            self.stack.removeWidget(old)
            old.deleteLater()
        self.stack.addWidget(widget)

    # HOME PAGE: four unit buttons, matching the original Unit 4 home-card style.
    def show_home(self):
        self.mode = "home"
        page = QWidget()
        v = QVBoxLayout(page)
        v.setContentsMargins(24, 28, 24, 24)
        v.setSpacing(14)
        v.addStretch(1)

        grid = QGridLayout()
        grid.setSpacing(14)

        unit_descriptions = {
            1: "Content not supplied",
            2: "Content not supplied",
            3: "Differential Equations",
            4: "Linear Differential Equations",
        }

        for index, unit_number in enumerate((1, 2, 3, 4)):
            unit = Click(lambda number=unit_number: self.open_unit(number))
            unit.setStyleSheet(
                f"QFrame{{background:{PANEL};border:1px solid {PANEL_LINE};"
                "border-radius:22px;}"
                f"QFrame:hover{{border:2px solid #6EA8FF;}}"
            )
            unit.setMinimumHeight(210)
            uv = QVBoxLayout(unit)
            uv.setContentsMargins(18, 18, 18, 18)
            uv.addStretch(1)
            uv.addWidget(label(
                f"UNIT {unit_number}",
                "font-size:30px;font-weight:bold;", False, Qt.AlignCenter
            ))
            uv.addWidget(label(
                unit_descriptions[unit_number],
                f"color:{MUTED};font-size:13px;",
                True, Qt.AlignCenter
            ))
            uv.addSpacing(10)
            hint = (
                "Tap to open topics"
                if unit_number in UNIT_TOPICS
                else "Content not included"
            )
            uv.addWidget(label(
                hint, "color:#6EA8FF;font-size:12px;font-weight:bold;",
                False, Qt.AlignCenter
            ))
            uv.addStretch(1)
            grid.addWidget(unit, index // 2, index % 2)

        v.addLayout(grid)
        v.addStretch(1)
        self.set_page(page)

    def open_unit(self, unit_number):
        if unit_number in UNIT_TOPICS:
            self.show_topics(unit_number)
            return
        self.current_unit = unit_number
        self.mode = "unavailable"
        page = QWidget()
        v = QVBoxLayout(page)
        v.setContentsMargins(24, 24, 24, 24)
        back = QPushButton("← Home")
        back.setStyleSheet(self.nav_button_style())
        back.clicked.connect(self.show_home)
        v.addWidget(back, 0, Qt.AlignLeft)
        v.addStretch(1)
        v.addWidget(label(
            f"UNIT {unit_number}",
            "font-size:30px;font-weight:bold;", False, Qt.AlignCenter
        ))
        v.addWidget(label(
            "Unit 1 and Unit 2 content was not included. "
            "This combined file contains the supplied Unit 3 and Unit 4 cards.",
            f"color:{MUTED};font-size:14px;", True, Qt.AlignCenter
        ))
        v.addStretch(1)
        self.set_page(page)

    def show_topics(self, unit_number=4):
        global TOPICS
        self.current_unit = unit_number
        TOPICS = UNIT_TOPICS[unit_number]
        self.mode = "topics"
        page = QWidget()
        v = QVBoxLayout(page)
        v.setContentsMargins(18, 20, 18, 16)
        v.setSpacing(12)

        header = QHBoxLayout()
        back = QPushButton(f"← Unit {self.current_unit}")
        back.clicked.connect(self.show_home)
        back.setStyleSheet(self.nav_button_style())
        header.addWidget(back)
        header.addStretch(1)
        v.addLayout(header)
        v.addWidget(label(f"Unit {self.current_unit} Topics", "font-size:24px;font-weight:bold;", False))
        v.addWidget(label("Choose a topic to open its flashcards.", f"color:{MUTED};font-size:13px;", False))

        # Progress dashboard: each tile opens the matching collection.
        progress_row = QGridLayout()
        progress_row.setSpacing(8)
        progress_items = [
            ("Memorized", "memo", "#22A55B"),
            ("Bookmarked", "bm", "#3B82F6"),
            ("For revision", "revise", "#F08C1A"),
        ]
        for column, (title, kind, accent) in enumerate(progress_items):
            count = sum(1 for card in self.all_cards() if self.st(card["id"])[kind])
            tile = Click(lambda k=kind, n=title: self.open_filter(k, n))
            tile.setStyleSheet(
                f"QFrame{{background:{PANEL};border:1px solid {PANEL_LINE};"
                f"border-top:3px solid {accent};border-radius:11px;}}"
                "QFrame:hover{border:1px solid #6EA8FF;}"
            )
            tv = QVBoxLayout(tile)
            tv.setContentsMargins(8, 10, 8, 10)
            tv.setSpacing(3)
            tv.addWidget(label(str(count), f"color:{accent};font-size:22px;font-weight:bold;", False, Qt.AlignCenter))
            tv.addWidget(label(title, f"color:{TXT};font-size:11px;font-weight:bold;", False, Qt.AlignCenter))
            progress_row.addWidget(tile, 0, column)
        v.addLayout(progress_row)
        v.addWidget(label("Tap a progress card to review that set.", f"color:{MUTED};font-size:11px;", False))

        for topic in TOPICS:
            tile = Click(lambda t=topic: self.open_deck(t["cards"]))
            tile.setStyleSheet(
                f"QFrame{{background:{PANEL};border:1px solid {PANEL_LINE};border-radius:14px;}}"
                "QFrame:hover{border:1px solid #6EA8FF;}"
            )
            row = QHBoxLayout(tile)
            row.setContentsMargins(16, 13, 16, 13)
            left = QVBoxLayout()
            left.addWidget(label(topic["name"], "font-size:16px;font-weight:bold;", False))
            left.addWidget(label(f"{len(topic['cards'])} flashcards", f"color:{MUTED};font-size:12px;", False))
            row.addLayout(left)
            row.addStretch(1)
            row.addWidget(label("›", "font-size:25px;color:#6EA8FF;", False))
            v.addWidget(tile)

        v.addStretch(1)
        self.set_page(page)

    def nav_button_style(self):
        return (
            f"QPushButton{{background:{PANEL};color:{TXT};border:1px solid {PANEL_LINE};"
            "border-radius:10px;padding:9px 14px;font-size:13px;font-weight:bold;}"
            "QPushButton:hover{border:1px solid #6EA8FF;}"
        )

    def deck_tile(self, topic):
        tile = Click(lambda: self.open_deck(topic["cards"]))
        tile.setStyleSheet("QFrame{border:none;}")
        v = QVBoxLayout(tile)
        v.setContentsMargins(0, 0, 0, 0)
        v.setSpacing(6)

        preview = QFrame()
        preview.setFixedHeight(170)
        preview.setStyleSheet(
            f"QFrame{{background:{PAPER};border:2px solid {topic['accent']};"
            "border-radius:16px;}"
        )
        pl = QVBoxLayout(preview)
        pl.setContentsMargins(10, 8, 10, 8)
        pl.setSpacing(6)

        first_card = topic["cards"][0]
        pl.addWidget(label(
            first_card["title"],
            f"color:{INK};font-size:13px;font-weight:bold;"
        ))

        for heading, (color, tint), lines, formula in first_card["sections"][:2]:
            box = QFrame()
            box.setStyleSheet(
                f"QFrame{{background:{tint};border:1px solid {color};"
                "border-radius:8px;}"
            )
            bl = QVBoxLayout(box)
            bl.setContentsMargins(6, 3, 6, 3)
            bl.setSpacing(0)
            bl.addWidget(label(
                heading, f"color:{color};font-size:10px;font-weight:bold;", False
            ))
            bl.addWidget(label(lines[0], f"color:{INK};font-size:9px;"))
            pl.addWidget(box)

        pl.addStretch(1)
        v.addWidget(preview)
        v.addWidget(label(topic["name"], "font-size:14px;font-weight:bold;"))
        v.addWidget(label(
            f"{len(topic['cards'])} cards",
            f"color:{MUTED};font-size:12px;", False
        ))
        return tile

    def open_filter(self, kind, name):
        cards = self.filtered(kind)
        if not cards:
            self.show_topics()
            self.empty_notice = label(f"No cards marked {name.lower()} yet.", f"color:{MUTED};font-size:12px;")
            current = self.stack.currentWidget()
            current.layout().insertWidget(4, self.empty_notice)
            return
        self.open_deck(cards)

    # CARD VIEWER
    def open_deck(self, cards):
        self.deck = cards
        self.idx = 0
        self.mode = "viewer"

        page = QWidget()
        v = QVBoxLayout(page)
        v.setContentsMargins(14, 14, 14, 12)
        v.setSpacing(6)

        top = QHBoxLayout()
        self.counter = label(
            "",
            "background:#3A424E;color:white;border-radius:8px;"
            "padding:3px 10px;font-size:12px;font-weight:bold;",
            False
        )
        top.addWidget(self.counter)
        top.addStretch(1)

        close = QPushButton("← Topics")
        close.setCursor(Qt.PointingHandCursor)
        close.setStyleSheet(
            f"QPushButton{{border:none;font-size:18px;color:{TXT};"
            "background:transparent;}"
        )
        close.clicked.connect(lambda: self.show_topics(self.current_unit))
        close.setStyleSheet(self.nav_button_style())
        top.addWidget(close)
        v.addLayout(top)

        self.prog = QHBoxLayout()
        self.prog.setSpacing(6)
        v.addLayout(self.prog)

        self.crumb = label("", f"color:{MUTED};font-size:13px;", False)
        v.addWidget(self.crumb)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setStyleSheet(
            f"QScrollArea{{background:{PAPER};border-radius:12px;}}"
            "QScrollBar:vertical{width:8px;background:transparent;}"
            "QScrollBar::handle:vertical{background:#C9C9C9;border-radius:4px;}"
            "QScrollBar::add-line,QScrollBar::sub-line{height:0;}"
        )
        v.addWidget(self.scroll, 1)

        nav = QHBoxLayout()
        nav.setSpacing(10)
        self.prev_button = QPushButton("← Previous")
        self.prev_button.setStyleSheet(self.nav_button_style())
        self.prev_button.clicked.connect(lambda: self.step(-1))
        self.next_button = QPushButton("Next →")
        self.next_button.setStyleSheet(self.nav_button_style())
        self.next_button.clicked.connect(lambda: self.step(1))
        nav.addWidget(self.prev_button, 1)
        nav.addWidget(self.next_button, 1)
        v.addLayout(nav)

        bar = QHBoxLayout()
        bar.setSpacing(8)
        self.b_rev = self.pill("Need Revision", "#FF6B6B", self.need_revision)
        self.b_mem = self.pill("Memorize", "#34C77B", self.memorize)
        self.b_bm = self.pill("*", TXT, self.toggle_bm)
        self.b_bm.setFixedWidth(52)
        bar.addWidget(self.b_rev, 1)
        bar.addWidget(self.b_mem, 1)
        bar.addWidget(self.b_bm)
        v.addLayout(bar)

        self.set_page(page)
        self.render_card()

    def pill(self, text, color, callback):
        button = QPushButton(text)
        button.setFixedHeight(48)
        button.setCursor(Qt.PointingHandCursor)
        button.setStyleSheet(
            f"QPushButton{{border:2px solid {color};border-radius:24px;"
            f"color:{color};font-size:14px;font-weight:bold;background:{BG};}}"
            f"QPushButton:hover{{background:{PANEL};}}"
        )
        button.clicked.connect(callback)
        return button

    def render_card(self):
        card = self.deck[self.idx]
        state = self.st(card["id"])
        state["seen"] = True
        save_state(self.state)

        total = len(self.deck)
        self.counter.setText(f"{self.idx + 1}/{total}")
        self.crumb.setText(f"{card['topic']}  |  {card['title']}")
        self.prev_button.setEnabled(self.idx > 0)
        self.next_button.setEnabled(self.idx < total - 1)
        self.prev_button.setStyleSheet(self.nav_button_style() + ("QPushButton:disabled{color:#596273;border-color:#252B34;}"))
        self.next_button.setStyleSheet(self.nav_button_style() + ("QPushButton:disabled{color:#596273;border-color:#252B34;}"))

        while self.prog.count():
            item = self.prog.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        for index in range(total):
            segment = QFrame()
            segment.setFixedHeight(6)
            color = (
                "#FFFFFF" if index == self.idx
                else "#8A94A3" if index < self.idx
                else "#3A424E"
            )
            segment.setStyleSheet(f"background:{color};border-radius:3px;")
            self.prog.addWidget(segment)

        self.b_bm.setStyleSheet(
            self.b_bm.styleSheet().replace(
                f"background:{BG};", "background:#27406B;"
            ) if state["bm"] else
            self.b_bm.styleSheet().replace(
                "background:#27406B;", f"background:{BG};"
            )
        )

        self.scroll.setWidget(self.build_card(card))
        self.scroll.verticalScrollBar().setValue(0)

    def build_card(self, card):
        font = f"font-family:'{FONT}';"
        widget = QWidget()
        widget.setStyleSheet(f"background:{PAPER};")

        v = QVBoxLayout(widget)
        v.setContentsMargins(16, 20, 16, 20)
        v.setSpacing(8)

        v.addWidget(label(
            card["title"],
            font + f"color:{INK};font-size:24px;font-weight:bold;",
            True, Qt.AlignCenter
        ))

        underline = QFrame()
        underline.setFixedHeight(3)
        underline.setStyleSheet(
            "background:#C9B6FF;border-radius:1px;margin:0 70px;"
        )
        v.addWidget(underline)
        v.addSpacing(8)

        for number, (heading, (color, tint), lines, formula) in enumerate(
            card["sections"], 1
        ):
            header = QHBoxLayout()
            header.setSpacing(10)

            number_label = QLabel(str(number))
            number_label.setFixedSize(30, 30)
            number_label.setAlignment(Qt.AlignCenter)
            number_label.setStyleSheet(
                f"border:2px solid {color};border-radius:15px;"
                f"color:{INK};background:{PAPER};"
                "font-weight:bold;font-size:13px;"
            )
            header.addWidget(number_label)
            header.addWidget(label(
                heading,
                font + f"color:{INK};font-size:17px;font-weight:bold;",
                False
            ))
            header.addStretch(1)
            v.addLayout(header)

            box = QFrame()
            box.setObjectName("box")
            box.setStyleSheet(
                f"QFrame#box{{background:{tint};border:2px solid {color};"
                "border-radius:14px;}"
            )
            bl = QVBoxLayout(box)
            bl.setContentsMargins(14, 10, 14, 10)
            bl.setSpacing(6)

            for line in lines:
                parsed = equation_part(line)
                if parsed:
                    prose, equation = parsed
                    if prose:
                        bl.addWidget(label(
                            "-  " + prose,
                            font + f"color:{INK};font-size:14px;"
                        ))
                    bl.addWidget(MathFormula(equation, color))
                else:
                    bl.addWidget(label(
                        "-  " + line,
                        font + f"color:{INK};font-size:14px;"
                    ))

            if formula:
                formula_box = QFrame()
                formula_box.setObjectName("formula")
                formula_box.setStyleSheet(
                    f"QFrame#formula{{background:#FFFFFF;"
                    f"border:1px solid {color};border-radius:10px;}}"
                )
                fl = QVBoxLayout(formula_box)
                fl.setContentsMargins(10, 8, 10, 8)
                fl.addWidget(MathFormula(formula, color))
                bl.addWidget(formula_box)

            v.addWidget(box)
            v.addSpacing(6)

        remember_label = label(
            "Remember",
            font + f"color:{INK};background:#FFE58A;"
            "border:1px solid #E0B800;border-radius:6px;"
            "padding:2px 12px;font-size:14px;font-weight:bold;",
            False
        )
        v.addWidget(remember_label, 0, Qt.AlignLeft)

        remember_box = QFrame()
        remember_box.setObjectName("remember")
        remember_box.setStyleSheet(
            f"QFrame#remember{{background:{PURPLE[1]};"
            f"border:2px solid {PURPLE[0]};border-radius:14px;}}"
        )
        rl = QVBoxLayout(remember_box)
        rl.setContentsMargins(14, 10, 14, 10)

        for line in card["remember"]:
            parsed = equation_part(line)
            if parsed:
                prose, equation = parsed
                if prose:
                    rl.addWidget(label("+  " + prose, font + f"color:{INK};font-size:14px;"))
                rl.addWidget(MathFormula(equation, PURPLE[0]))
            else:
                rl.addWidget(label(
                    "+  " + line,
                    font + f"color:{INK};font-size:14px;"
                ))

        v.addWidget(remember_box)
        v.addStretch(1)
        return widget

    # NAVIGATION AND ACTIONS
    def step(self, direction):
        if self.mode == "viewer" and 0 <= self.idx + direction < len(self.deck):
            self.idx += direction
            self.render_card()

    def advance(self):
        if self.idx + 1 < len(self.deck):
            self.idx += 1
            self.render_card()
        else:
            self.show_home()

    def need_revision(self):
        state = self.st(self.deck[self.idx]["id"])
        state["revise"] = True
        state["memo"] = False
        save_state(self.state)
        self.advance()

    def memorize(self):
        state = self.st(self.deck[self.idx]["id"])
        state["revise"] = False
        state["memo"] = True
        save_state(self.state)
        self.advance()

    def toggle_bm(self):
        if self.mode != "viewer":
            return
        state = self.st(self.deck[self.idx]["id"])
        state["bm"] = not state["bm"]
        save_state(self.state)
        self.render_card()

    def step_back(self):
        self.step(-1)

    def step_forward(self):
        if self.idx + 1 < len(self.deck):
            self.idx += 1
            self.render_card()
        else:
            self.show_home()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec())
