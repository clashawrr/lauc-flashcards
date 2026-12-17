# unit4.py: only the Unit 4 study content. main.py reads it and draws the screens.
#
# How it is arranged (same layout as unit2.py and unit3.py):
#   TITLE  = name of the unit
#   TOPICS = list of topics; each topic has a name, a colour and a list of cards
#   card   = title, sections (numbered boxes) and "remember" points
#   section = heading, colour, points (bullet lines) and formula ("" means none)
# Colours you can use: blue, green, orange, purple, red, yellow
#
# Formulas are written in LaTeX (raw strings) and drawn by main.py with Matplotlib MathText.
# In plain text lines, x_1, x_{12}, e^{ax} and phi are shown as subscripts, superscripts and the Greek letter.

TITLE = "Unit 4: Linear Differential Equations"

TOPICS = [
    {
        "name": "Definition and Standard Form",
        "colour": "blue",
        "cards": [
            {
                "title": "Linear Differential Equation of nth Order",
                "sections": [
                    {
                        "heading": "Definition",
                        "colour": "blue",
                        "points": ["A differential equation is linear when y and all its derivatives occur only to the first power.", "The coefficients may be constants or functions of x.", "Products such as y y' or powers such as (y')^2 are not allowed."],
                        "formula": r"a_0(x)\frac{d^n y}{dx^n}+a_1(x)\frac{d^{n-1}y}{dx^{n-1}}+\cdots+a_n(x)y=f(x)",
                    },
                    {
                        "heading": "Constant coefficients",
                        "colour": "green",
                        "points": ["For constant coefficients, a_0, a_1, ..., a_n do not depend on x."],
                        "formula": r"a_0\frac{d^n y}{dx^n}+a_1\frac{d^{n-1}y}{dx^{n-1}}+\cdots+a_n y=f(x)",
                    },
                ],
                "remember": ["The highest derivative determines the order.", "The dependent variable and its derivatives must appear linearly."],
            },
            {
                "title": "Order and Degree",
                "sections": [
                    {
                        "heading": "Order",
                        "colour": "blue",
                        "points": ["Order is the order of the highest derivative present in the equation."],
                        "formula": r"\frac{d^3y}{dx^3}+2\frac{d^2y}{dx^2}+y=0\quad\Rightarrow\quad\mathrm{Order}=3",
                    },
                    {
                        "heading": "Degree",
                        "colour": "green",
                        "points": ["Degree is the power of the highest-order derivative after the equation is polynomial in derivatives."],
                        "formula": r"\left(\frac{d^2y}{dx^2}\right)^2+\frac{dy}{dx}+y=0\quad\Rightarrow\quad\mathrm{Degree}=2",
                    },
                ],
                "remember": ["Order means highest derivative order.", "Degree means the power of that highest-order derivative."],
            },
            {
                "title": "Differential Operator D",
                "sections": [
                    {
                        "heading": "Operator notation",
                        "colour": "blue",
                        "points": ["As in the notes, D represents differentiation with respect to x."],
                        "formula": r"D=\frac{d}{dx},\qquad D^2=\frac{d^2}{dx^2},\qquad D^n=\frac{d^n}{dx^n}",
                    },
                    {
                        "heading": "Polynomial in D",
                        "colour": "green",
                        "points": ["Using D, a constant-coefficient linear DE can be written compactly."],
                        "formula": r"(a_0D^n+a_1D^{n-1}+\cdots+a_{n-1}D+a_n)y=f(x)",
                    },
                    {
                        "heading": "Operator function",
                        "colour": "orange",
                        "points": ["The polynomial in D is denoted by phi(D)."],
                        "formula": r"\phi(D)y=f(x)",
                    },
                ],
                "remember": ["D is an operator, not an unknown number.", "The notes use phi(D) for the differential operator."],
            },
            {
                "title": "Auxiliary Equation (A.E.)",
                "sections": [
                    {
                        "heading": "How to form A.E.",
                        "colour": "blue",
                        "points": ["For the complementary function, first put the right-hand side equal to zero.", "Then replace D by m in the operator polynomial."],
                        "formula": r"\phi(D)y=0\quad\Longrightarrow\quad\phi(m)=0",
                    },
                    {
                        "heading": "Example",
                        "colour": "green",
                        "points": ["The roots of this quadratic are m = 2 and m = 3."],
                        "formula": r"(D^2-5D+6)y=0\quad\Rightarrow\quad m^2-5m+6=0",
                    },
                ],
                "remember": ["A.E. means auxiliary equation.", "The roots of the A.E. determine the complementary function y_c."],
            },
            {
                "title": "General Solution: C.F. and P.I.",
                "sections": [
                    {
                        "heading": "Complementary function",
                        "colour": "blue",
                        "points": ["y_c is obtained by solving the associated homogeneous equation."],
                        "formula": r"\phi(D)y=0",
                    },
                    {
                        "heading": "Particular integral",
                        "colour": "green",
                        "points": ["y_p is one particular solution of the non-homogeneous equation."],
                        "formula": r"y_p=\frac{1}{\phi(D)}f(x)",
                    },
                    {
                        "heading": "Complete general solution",
                        "colour": "orange",
                        "points": ["Add the complementary function and the particular integral."],
                        "formula": r"y=y_c+y_p=\mathrm{C.F.}+\mathrm{P.I.}",
                    },
                ],
                "remember": ["Find y_c from the A.E.; find y_p from the forcing function f(x).", "Do not add a new arbitrary constant to y_p; constants are already included in y_c."],
            },
        ],
    },
    {
        "name": "General Method",
        "colour": "green",
        "cards": [
            {
                "title": "C.F. for Distinct Real Roots",
                "sections": [
                    {
                        "heading": "Rule",
                        "colour": "blue",
                        "points": ["If the A.E. has n distinct real roots m_1, m_2, ..., m_n, each root gives one exponential term."],
                        "formula": r"y_c=C_1e^{m_1x}+C_2e^{m_2x}+\cdots+C_ne^{m_nx}",
                    },
                    {
                        "heading": "Example",
                        "colour": "green",
                        "points": ["For the roots 2 and 3, write one term for each root."],
                        "formula": "y_c=C_1e^{2x}+C_2e^{3x}",
                    },
                ],
                "remember": ["Every distinct real root contributes one arbitrary constant."],
            },
            {
                "title": "C.F. for Repeated Real Roots",
                "sections": [
                    {
                        "heading": "Repeated root",
                        "colour": "blue",
                        "points": ["If m is a real root repeated twice, multiply the second exponential term by x."],
                        "formula": "y_c=(C_1+C_2x)e^{mx}",
                    },
                    {
                        "heading": "Multiplicity three",
                        "colour": "green",
                        "points": ["For a root repeated three times, include powers up to x squared."],
                        "formula": "y_c=(C_1+C_2x+C_3x^2)e^{mx}",
                    },
                    {
                        "heading": "General multiplicity",
                        "colour": "orange",
                        "points": ["For multiplicity r, the polynomial multiplying the exponential has degree r minus one."],
                        "formula": r"y_c=e^{mx}(C_1+C_2x+\cdots+C_rx^{r-1})",
                    },
                ],
                "remember": ["The power of x increases from zero to r minus one."],
            },
            {
                "title": "C.F. for Complex Conjugate Roots",
                "sections": [
                    {
                        "heading": "Complex pair",
                        "colour": "blue",
                        "points": ["If the A.E. has roots a plus or minus i beta, combine the conjugate exponentials into real sine and cosine terms."],
                        "formula": r"m=a\pm i\beta",
                    },
                    {
                        "heading": "Complementary function",
                        "colour": "green",
                        "points": ["The real-valued C.F. contains both cosine and sine with the same exponential factor."],
                        "formula": r"y_c=e^{ax}(C_1\cos\beta x+C_2\sin\beta x)",
                    },
                    {
                        "heading": "Example",
                        "colour": "orange",
                        "points": ["For roots 2 plus or minus 3i:"],
                        "formula": r"y_c=e^{2x}(C_1\cos 3x+C_2\sin 3x)",
                    },
                ],
                "remember": ["Complex roots of a real-coefficient A.E. occur in conjugate pairs."],
            },
            {
                "title": "General Method: Overall Procedure",
                "sections": [
                    {
                        "heading": "Step 1 — operator form",
                        "colour": "blue",
                        "points": ["Write the given equation using D and identify phi(D) and f(x)."],
                        "formula": r"\phi(D)y=f(x)",
                    },
                    {
                        "heading": "Step 2 — complementary function",
                        "colour": "green",
                        "points": ["Put f(x) = 0, form the A.E., solve for its roots, and construct y_c."],
                        "formula": r"\phi(m)=0\quad\Longrightarrow\quad y_c",
                    },
                    {
                        "heading": "Step 3 — particular integral",
                        "colour": "orange",
                        "points": ["Apply the inverse operator to the right-hand side."],
                        "formula": r"y_p=\frac{1}{\phi(D)}f(x)",
                    },
                    {
                        "heading": "Step 4 — final solution",
                        "colour": "purple",
                        "points": ["Combine both parts and substitute the result into the original equation to check it."],
                        "formula": r"\left[y=y_c+y_p\right]",
                    },
                ],
                "remember": ["C.F. solves the homogeneous equation.", "P.I. accounts for f(x).", "The complete solution is y_c + y_p."],
            },
            {
                "title": "General Method for a First-Order Equation",
                "sections": [
                    {
                        "heading": "Given form",
                        "colour": "blue",
                        "points": ["The notes demonstrate the first-order linear equation with constant m."],
                        "formula": r"\frac{dy}{dx}-my=f(x)",
                    },
                    {
                        "heading": "Integrating factor",
                        "colour": "green",
                        "points": ["Multiply throughout by the integrating factor e^{-mx}."],
                        "formula": r"\mathrm{I.F.}=e^{\int -m\,dx}=e^{-mx}",
                    },
                    {
                        "heading": "Integrate",
                        "colour": "orange",
                        "points": ["The left side becomes the derivative of y e^{-mx}. Integrate both sides."],
                        "formula": r"\frac{d}{dx}(ye^{-mx})=e^{-mx}f(x)",
                    },
                    {
                        "heading": "Solution",
                        "colour": "purple",
                        "points": ["Multiply by e^{mx} to obtain y."],
                        "formula": r"y=e^{mx}\left[\int e^{-mx}f(x)\,dx+C\right]",
                    },
                ],
                "remember": ["Use the integrating factor for a first-order linear equation.", "The constant of integration is part of the complementary function."],
            },
            {
                "title": "General PI by Inverse Operator",
                "sections": [
                    {
                        "heading": "Starting formula",
                        "colour": "blue",
                        "points": ["For a constant-coefficient equation, write P.I. as the inverse operator acting on f(x)."],
                        "formula": r"y_p=\frac{1}{\phi(D)}f(x)",
                    },
                    {
                        "heading": "Factor the operator",
                        "colour": "green",
                        "points": ["When possible, factor phi(D) into simpler operators and apply them successively."],
                        "formula": r"\phi(D)=(D-a)(D-b)",
                    },
                    {
                        "heading": "Integration form",
                        "colour": "orange",
                        "points": ["For a first-order factor D-a, the inverse operator can be evaluated by integration."],
                        "formula": r"\frac{1}{D-a}f(x)=e^{ax}\int e^{-ax}f(x)\,dx",
                    },
                ],
                "remember": ["Keep the operator order clear.", "Evaluate the integrations carefully; use integration by parts when needed."],
            },
        ],
    },
    {
        "name": "Shortcut Methods",
        "colour": "orange",
        "cards": [
            {
                "title": "Shortcut 1: Exponential e^{ax}",
                "sections": [
                    {
                        "heading": "Direct substitution",
                        "colour": "blue",
                        "points": ["For f(x) = e^{ax}, replace D by a in phi(D), provided phi(a) is not zero."],
                        "formula": r"y_p=\frac{e^{ax}}{\phi(a)},\qquad\phi(a)\ne0",
                    },
                    {
                        "heading": "Failure case: simple root",
                        "colour": "orange",
                        "points": ["If phi(a) = 0 and a is a simple root, use the modified formula."],
                        "formula": r"y_p=\frac{x e^{ax}}{\phi'(a)},\qquad\phi'(a)\ne0",
                    },
                    {
                        "heading": "Repeated root",
                        "colour": "green",
                        "points": ["If a is a root of multiplicity r, use the r-th derivative of phi."],
                        "formula": r"y_p=\frac{x^r e^{ax}}{r!\,\phi^{(r)}(a)}",
                    },
                ],
                "remember": ["First check phi(a).", "Never divide by zero."],
            },
            {
                "title": "Shortcut 2: Exponential e^{ax}v",
                "sections": [
                    {
                        "heading": "Shift rule",
                        "colour": "blue",
                        "points": ["When the right-hand side is e^{ax} times a function v(x), shift D to D+a."],
                        "formula": r"\frac{1}{\phi(D)}\left(e^{ax}v\right)=e^{ax}\frac{1}{\phi(D+a)}v",
                    },
                    {
                        "heading": "Why it works",
                        "colour": "green",
                        "points": ["Move the exponential outside, then operate on v(x) using the shifted operator."],
                        "formula": "e^{-ax}D e^{ax}=D+a",
                    },
                ],
                "remember": ["This is the shift rule shown in the notes.", "Replace every D in phi(D) by D+a."],
            },
            {
                "title": "Shortcut 3: Exponential a^x",
                "sections": [
                    {
                        "heading": "Convert the base",
                        "colour": "blue",
                        "points": ["Write a^x as an exponential with exponent x log(a)."],
                        "formula": r"a^x=e^{x\log a}",
                    },
                    {
                        "heading": "Substitution",
                        "colour": "green",
                        "points": ["Replace D by log(a), provided the denominator is non-zero."],
                        "formula": r"y_p=\frac{a^x}{\phi(\log a)}",
                    },
                ],
                "remember": ["Use log(a), not a, when the forcing term is a^x."],
            },
            {
                "title": "Shortcut 4: Constant Function",
                "sections": [
                    {
                        "heading": "Direct substitution",
                        "colour": "blue",
                        "points": ["For a constant right-hand side k, replace D by zero."],
                        "formula": r"f(x)=k\quad\Longrightarrow\quad y_p=\frac{k}{\phi(0)},\quad\phi(0)\ne0",
                    },
                    {
                        "heading": "Condition",
                        "colour": "orange",
                        "points": ["If phi(0) = 0, the direct formula fails and a modified method is required."],
                        "formula": r"\phi(0)=0",
                    },
                ],
                "remember": ["A constant corresponds to D = 0."],
            },
            {
                "title": "Shortcut 5: Sine and Cosine",
                "sections": [
                    {
                        "heading": "Even polynomial rule",
                        "colour": "blue",
                        "points": ["For an even polynomial in D, replace D squared by minus a squared."],
                        "formula": r"\phi(D)=g(D^2)\quad\Longrightarrow\quad D^2=-a^2",
                    },
                    {
                        "heading": "Direct formula",
                        "colour": "green",
                        "points": ["Use this when g(-a^2) is non-zero."],
                        "formula": r"y_p=\frac{\sin ax}{g(-a^2)}\quad\mathrm{or}\quad y_p=\frac{\cos ax}{g(-a^2)}",
                    },
                    {
                        "heading": "Failure case",
                        "colour": "orange",
                        "points": ["If g(-a squared) = 0 for a simple root, use the modified resonance formula; sine and cosine have different phases."],
                        "formula": r"\sin ax:\ y_p=-\frac{x\cos ax}{2a\,g'(-a^2)},\qquad \cos ax:\ y_p=\frac{x\sin ax}{2a\,g'(-a^2)}",
                    },
                ],
                "remember": ["The D squared substitution applies to an even polynomial in D.", "Check the denominator before using the shortcut."],
            },
            {
                "title": "Shortcut 6: Polynomial Right-Hand Side",
                "sections": [
                    {
                        "heading": "Polynomial rule",
                        "colour": "blue",
                        "points": ["For f(x) = x^n, expand the inverse operator in ascending powers of D when the expansion is valid."],
                        "formula": r"y_p=\frac{1}{\phi(D)}x^n",
                    },
                    {
                        "heading": "Expansion idea",
                        "colour": "green",
                        "points": ["Rewrite the denominator in the form 1 + X and use the geometric expansion."],
                        "formula": r"\frac{1}{1+X}=1-X+X^2-X^3+\cdots",
                    },
                    {
                        "heading": "Stop the expansion",
                        "colour": "orange",
                        "points": ["Because repeated differentiation eventually makes a polynomial zero, stop when the next derivative vanishes."],
                        "formula": "D^{n+1}x^n=0",
                    },
                ],
                "remember": ["Apply D successively to the polynomial.", "Do not keep terms whose derivatives are zero."],
            },
            {
                "title": "Shortcut Methods: Quick Selection",
                "sections": [
                    {
                        "heading": "Identify f(x)",
                        "colour": "blue",
                        "points": ["Choose the rule from the form of the right-hand side."],
                        "formula": r"e^{ax}:D\to a,\quad a^x:D\to\log a,\quad k:D\to0,\quad \sin ax,\cos ax:D^2\to-a^2,\quad x^n:\mathrm{finite\ D-expansion}",
                    },
                    {
                        "heading": "Check first",
                        "colour": "orange",
                        "points": ["If the substituted denominator is zero, use the corresponding failure or resonance rule."],
                        "formula": r"\phi(a)=0\quad\mathrm{or}\quad g(-a^2)=0",
                    },
                ],
                "remember": ["Identify the forcing function before choosing a shortcut.", "Check all non-zero conditions."],
            },
        ],
    },
    {
        "name": "Variation of Parameters",
        "colour": "purple",
        "cards": [
            {
                "title": "Variation of Parameters: Idea",
                "sections": [
                    {
                        "heading": "Standard second-order equation",
                        "colour": "blue",
                        "points": ["First divide by the coefficient of y double-prime so its coefficient becomes one."],
                        "formula": "y''+P(x)y'+Q(x)y=f(x)",
                    },
                    {
                        "heading": "Complementary function",
                        "colour": "green",
                        "points": ["Find two linearly independent solutions y_1 and y_2 of the homogeneous equation."],
                        "formula": "y_c=C_1y_1+C_2y_2",
                    },
                    {
                        "heading": "Assume a particular integral",
                        "colour": "orange",
                        "points": ["Replace the constants C_1 and C_2 by functions u(x) and v(x)."],
                        "formula": "y_p=u y_1+v y_2",
                    },
                ],
                "remember": ["Variation of parameters is used to find P.I.", "The constants in C.F. are varied into functions."],
            },
            {
                "title": "Wronskian W",
                "sections": [
                    {
                        "heading": "Definition",
                        "colour": "blue",
                        "points": ["The Wronskian is the determinant formed from the two independent solutions and their first derivatives."],
                        "formula": "W=y_1y_2'-y_2y_1'",
                    },
                    {
                        "heading": "Use",
                        "colour": "green",
                        "points": ["Calculate W before evaluating u and v."],
                        "formula": r"W\ne0",
                    },
                ],
                "remember": ["Use the same y_1 and y_2 found from the homogeneous equation."],
            },
            {
                "title": "Variation of Parameters: Find u and v",
                "sections": [
                    {
                        "heading": "Formula for u",
                        "colour": "blue",
                        "points": ["Integrate minus y_2 times f(x), divided by W."],
                        "formula": r"u=-\int\frac{y_2 f(x)}{W}\,dx",
                    },
                    {
                        "heading": "Formula for v",
                        "colour": "green",
                        "points": ["Integrate y_1 times f(x), divided by W."],
                        "formula": r"v=\int\frac{y_1 f(x)}{W}\,dx",
                    },
                    {
                        "heading": "Particular integral",
                        "colour": "purple",
                        "points": ["Substitute u and v into the assumed form."],
                        "formula": "y_p=u y_1+v y_2",
                    },
                ],
                "remember": ["The minus sign belongs in the formula for u.", "Do not add separate constants of integration to u and v; they are absorbed into C.F."],
            },
            {
                "title": "Variation of Parameters: Full Procedure",
                "sections": [
                    {
                        "heading": "Steps",
                        "colour": "blue",
                        "points": ["1. Write the equation in standard form.", "2. Solve the homogeneous equation to obtain y_1 and y_2.", "3. Find the Wronskian W.", "4. Calculate u and v using the two integrals.", "5. Form y_p = u y_1 + v y_2."],
                        "formula": "",
                    },
                    {
                        "heading": "Complete solution",
                        "colour": "green",
                        "points": ["Add the particular integral to the complementary function."],
                        "formula": "y=y_c+y_p=C_1y_1+C_2y_2+u y_1+v y_2",
                    },
                ],
                "remember": ["Standard form is essential.", "The two homogeneous solutions must be linearly independent."],
            },
        ],
    },
    {
        "name": "Engineering Applications",
        "colour": "red",
        "cards": [
            {
                "title": "Mass-Spring System",
                "sections": [
                    {
                        "heading": "Restoring force",
                        "colour": "blue",
                        "points": ["A spring exerts a restoring force opposite to displacement x."],
                        "formula": "F_s=-kx",
                    },
                    {
                        "heading": "Equation of motion",
                        "colour": "green",
                        "points": ["By Newton's second law, mass times acceleration equals the net force. For free undamped motion:"],
                        "formula": r"m\frac{d^2x}{dt^2}+kx=0",
                    },
                    {
                        "heading": "Natural frequency",
                        "colour": "orange",
                        "points": ["The natural angular frequency depends on spring stiffness and mass."],
                        "formula": r"\omega_n=\sqrt{\frac{k}{m}}",
                    },
                ],
                "remember": ["m is mass, k is spring constant, and x is displacement.", "The model is a second-order homogeneous linear DE."],
            },
            {
                "title": "Damped and Forced Spring System",
                "sections": [
                    {
                        "heading": "Full equation",
                        "colour": "blue",
                        "points": ["Damping force opposes velocity; F(t) is an external applied force."],
                        "formula": "m x''+c x'+kx=F(t)",
                    },
                    {
                        "heading": "Meaning of terms",
                        "colour": "green",
                        "points": ["m x double-prime is the inertia term; c x-prime is damping; kx is the spring restoring term."],
                        "formula": r"m\frac{d^2x}{dt^2}+c\frac{dx}{dt}+kx=F(t)",
                    },
                    {
                        "heading": "Free and forced motion",
                        "colour": "orange",
                        "points": ["Free motion has no external force; forced motion has a non-zero applied force."],
                        "formula": r"F(t)=0\quad\mathrm{(free)},\qquad F(t)\ne0\quad\mathrm{(forced)}",
                    },
                ],
                "remember": ["c is the damping coefficient.", "The equation is second order because acceleration is the highest derivative."],
            },
            {
                "title": "Electrical Circuit: Basic Relations",
                "sections": [
                    {
                        "heading": "Current and charge",
                        "colour": "blue",
                        "points": ["Current is the rate of change of charge."],
                        "formula": r"i=\frac{dq}{dt}",
                    },
                    {
                        "heading": "Resistor",
                        "colour": "green",
                        "points": ["Voltage across a resistor is resistance multiplied by current."],
                        "formula": "V_R=Ri",
                    },
                    {
                        "heading": "Inductor and capacitor",
                        "colour": "orange",
                        "points": ["Inductor voltage depends on the rate of change of current; capacitor voltage depends on charge."],
                        "formula": r"V_L=L\frac{di}{dt},\qquad V_C=\frac{q}{C}",
                    },
                ],
                "remember": ["R is resistance, L is inductance, and C is capacitance.", "Use i = dq/dt to convert between charge and current."],
            },
            {
                "title": "Series RL Circuit",
                "sections": [
                    {
                        "heading": "Kirchhoff's voltage law",
                        "colour": "blue",
                        "points": ["The sum of the resistor and inductor voltage drops equals the applied voltage E(t)."],
                        "formula": r"L\frac{di}{dt}+Ri=E(t)",
                    },
                    {
                        "heading": "Order",
                        "colour": "green",
                        "points": ["The highest derivative is the first derivative of current, so this is a first-order DE."],
                        "formula": r"\frac{di}{dt}",
                    },
                ],
                "remember": ["L is inductance; R is resistance; E(t) is the source voltage."],
            },
            {
                "title": "Series RC Circuit",
                "sections": [
                    {
                        "heading": "Equation in charge",
                        "colour": "blue",
                        "points": ["Use i = dq/dt and capacitor voltage q/C."],
                        "formula": r"R\frac{dq}{dt}+\frac{q}{C}=E(t)",
                    },
                    {
                        "heading": "Order",
                        "colour": "green",
                        "points": ["The equation is first order in charge q."],
                        "formula": r"i=\frac{dq}{dt}",
                    },
                ],
                "remember": ["The equation models charging and discharging of a capacitor."],
            },
            {
                "title": "Series RLC Circuit",
                "sections": [
                    {
                        "heading": "Equation in charge",
                        "colour": "blue",
                        "points": ["Apply Kirchhoff's voltage law to the resistor, inductor and capacitor."],
                        "formula": r"L\frac{d^2q}{dt^2}+R\frac{dq}{dt}+\frac{q}{C}=E(t)",
                    },
                    {
                        "heading": "Order",
                        "colour": "green",
                        "points": ["The highest derivative is the second derivative of charge."],
                        "formula": r"\frac{d^2q}{dt^2}",
                    },
                ],
                "remember": ["The series RLC equation is second order.", "The current is the first derivative of charge."],
            },
            {
                "title": "Kirchhoff's Voltage Law",
                "sections": [
                    {
                        "heading": "Law",
                        "colour": "blue",
                        "points": ["The algebraic sum of voltage drops around a closed loop equals the applied source voltage."],
                        "formula": "V_R+V_L+V_C=E(t)",
                    },
                    {
                        "heading": "Substitute element relations",
                        "colour": "green",
                        "points": ["Use the resistor, inductor and capacitor voltage relations to form the circuit DE."],
                        "formula": r"Ri+L\frac{di}{dt}+\frac{q}{C}=E(t)",
                    },
                ],
                "remember": ["KVL is the starting point for series RL, RC and RLC circuit equations."],
            },
        ],
    },
]