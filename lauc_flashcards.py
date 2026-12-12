
# LAUC - Linear Differential Equations Flash Cards
# Setup: pip3 install PySide6 matplotlib
# Run:   python3 lauc_flashcards.py
# Keys: Left/Right = Previous/Next, Esc = Home, B = Bookmark
# Progress is saved in flashcard_progress.json.
# Equations are rendered with Matplotlib MathText (LaTeX-style notation).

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

# Equation strings are converted to LaTeX MathText before they are displayed.
TOPICS = [
    {
        "name": "Fundamentals", "accent": "#3B82F6",
        "cards": [
            {
                "title": "Linear Differential Equation",
                "sections": [
                    ("Definition", BLUE, [
                        "A differential equation linear in the dependent variable and its derivatives.",
                        "The dependent variable and derivatives occur only to the first power.",
                        "Products of y and its derivatives are not allowed."
                    ], None),
                    ("Standard form", GREEN, [
                        "The coefficients may be constants or functions of x."
                    ], "a0(x)y^(n) + a1(x)y^(n-1) + ... + an(x)y = X(x)")
                ],
                "remember": [
                    "The highest derivative determines the order.",
                    "The equation must be linear in y and its derivatives."
                ]
            },
            {
                "title": "Order and Degree",
                "sections": [
                    ("Order", BLUE, [
                        "Order is the highest derivative present.",
                        "The highest derivative in this example is the third derivative."
                    ], r"y^{(3)} + 2y^{(2)} + y = 0\quad\Rightarrow\quad \text{Order}=3"),
                    ("Degree", GREEN, [
                        "Degree is the power of the highest derivative after making the equation polynomial in derivatives.",
                        "The highest derivative is squared, so the degree is 2."
                    ], r"(y^{(2)})^2 + y^{(1)} + y = 0\quad\Rightarrow\quad \text{Degree}=2")
                ],
                "remember": [
                    "Order depends on the highest derivative.",
                    "Degree may be undefined if the equation cannot be made polynomial in derivatives."
                ]
            },
            {
                "title": "Nth Order Linear DE",
                "sections": [
                    ("General form", BLUE, [
                        "An nth order equation contains derivatives up to y^(n).",
                        "Its coefficients may depend on x."
                    ], "a0(x)y^(n) + ... + an(x)y = X(x)"),
                    ("Homogeneous equation", GREEN, [
                        "The right-hand side is identically zero."
                    ], "a0*y^(n) + ... + an*y = 0"),
                    ("Non-homogeneous equation", ORANGE, [
                        "The right-hand side is a non-zero function."
                    ], "a0*y^(n) + ... + an*y = X(x)")
                ],
                "remember": [
                    "Homogeneous means X(x) = 0.",
                    "Non-homogeneous means X(x) is not identically zero."
                ]
            },
            {
                "title": "General Solution",
                "sections": [
                    ("Complete solution", BLUE, [
                        "The general solution of an nth order equation normally contains n arbitrary constants."
                    ], "y = CF + PI"),
                    ("Complementary function", GREEN, [
                        "CF is the general solution of the associated homogeneous equation."
                    ], "f(D)y = 0"),
                    ("Particular integral", ORANGE, [
                        "PI is one particular solution of the non-homogeneous equation."
                    ], "f(D)y = X(x)")
                ],
                "remember": [
                    "The complete solution combines the complementary function and particular integral.",
                    "An nth order equation normally has n arbitrary constants."
                ]
            }
        ]
    },
    {
        "name": "Constant Coefficients", "accent": "#22A55B",
        "cards": [
            {
                "title": "Differential Operator D",
                "sections": [
                    ("Meaning", BLUE, [
                        "D represents differentiation with respect to x.",
                        "D^2 means the second derivative; D^3 means the third derivative."
                    ], "D = d/dx"),
                    ("Operator form", GREEN, [
                        "A constant-coefficient equation can be written as a polynomial in D."
                    ], "f(D)y = X(x)")
                ],
                "remember": [
                    "D^n*y means the nth derivative of y.",
                    "Operator notation makes equations easier to solve."
                ]
            },
            {
                "title": "Auxiliary Equation",
                "sections": [
                    ("How to form it", BLUE, [
                        "Write the homogeneous equation in operator form.",
                        "Replace D with m to form the auxiliary equation."
                    ], "f(D)y = 0  ->  f(m) = 0"),
                    ("Example", ORANGE, [
                        "For y'' - 5y' + 6y = 0:"
                    ], "m^2 - 5m + 6 = 0")
                ],
                "remember": [
                    "The roots of the auxiliary equation determine CF.",
                    "Find every root, including repeated roots."
                ]
            },
            {
                "title": "Distinct Real Roots",
                "sections": [
                    ("Rule", BLUE, [
                        "If the auxiliary equation has distinct real roots m1, m2, ..., mn:"
                    ], "CF = C1*exp(m1*x) + C2*exp(m2*x) + ..."),
                    ("Example", GREEN, [
                        "For roots 2 and 3:"
                    ], "CF = C1*exp(2*x) + C2*exp(3*x)")
                ],
                "remember": [
                    "Each distinct real root contributes one exponential term.",
                    "Each term has its own arbitrary constant."
                ]
            },
            {
                "title": "Repeated Real Roots",
                "sections": [
                    ("Rule", BLUE, [
                        "If m is a repeated root of multiplicity r:"
                    ], "CF = exp(m*x)*(C1 + C2*x + ... + Cr*x^(r-1))"),
                    ("Example", ORANGE, [
                        "For a repeated root m = 2 of multiplicity 2:"
                    ], "CF = (C1 + C2*x)*exp(2*x)")
                ],
                "remember": [
                    "Multiply successive terms by increasing powers of x.",
                    "Multiplicity determines the number of terms."
                ]
            },
            {
                "title": "Complex Roots",
                "sections": [
                    ("Complex conjugates", BLUE, [
                        "For roots m = a + bi and m = a - bi, use a real-valued CF."
                    ], "CF = exp(a*x)*(C1*cos(b*x) + C2*sin(b*x))"),
                    ("Example", GREEN, [
                        "For roots 2 + 3i and 2 - 3i:"
                    ], "CF = exp(2*x)*(C1*cos(3*x) + C2*sin(3*x))")
                ],
                "remember": [
                    "Complex roots occur in conjugate pairs for real coefficients.",
                    "Use both sine and cosine terms."
                ]
            },
            {
                "title": "Particular Integral",
                "sections": [
                    ("Definition", BLUE, [
                        "PI is a particular solution of the non-homogeneous equation."
                    ], "PI = [1/f(D)]*X(x)"),
                    ("General solution", GREEN, [
                        "Add the particular integral to the complementary function."
                    ], "y = CF + PI")
                ],
                "remember": [
                    "CF is found from the homogeneous equation.",
                    "PI accounts for the forcing function X(x)."
                ]
            }
        ]
    },
    {
        "name": "General and Shortcut Methods", "accent": "#F08C1A",
        "cards": [
            {
                "title": "General Method for PI",
                "sections": [
                    ("Operator method", BLUE, [
                        "Write the equation in standard operator form: f(D)y = X(x).",
                        "Set X(x) = 0 and solve f(m) = 0 to obtain the complementary function (CF).",
                        "Use the roots of the auxiliary equation to write CF, including repeated or complex-root cases.",
                        "Find a particular integral (PI) by applying the inverse operator 1/f(D) to X(x).",
                        "The complete solution is the sum of the complementary function and particular integral.",
                        "Check your result by substituting it into the original differential equation."
                    ], "PI = [1/f(D)]*X(x)"),
                    ("Final solution", GREEN, [
                        "Combine CF and PI."
                    ], "y = CF + PI")
                ],
                "remember": [
                    "CF comes from the associated homogeneous equation.",
                    "PI is one solution that accounts for the non-zero right-hand side.",
                    "The complete general solution is CF + PI."
                ]
            },
            {
                "title": "PI for Exponential Functions",
                "sections": [
                    ("Standard result", BLUE, [
                        "For X(x) = exp(a*x), replace D by a if f(a) is not zero."
                    ], "PI = exp(a*x)/f(a)"),
                    ("Example", GREEN, [
                        "For (D^2 - 5D + 6)y = exp(4*x):",
                        "f(4) = 16 - 20 + 6 = 2."
                    ], "PI = exp(4*x)/2"),
                    ("Resonance case", ORANGE, [
                        "If f(a) = 0 and a is a simple root, use the modified rule."
                    ], "PI = x*exp(a*x)/f'(a)")
                ],
                "remember": [
                    "Check the denominator before using the shortcut.",
                    "If f(a) = 0, do not divide by zero."
                ]
            },
            {
                "title": "PI for Sine and Cosine",
                "sections": [
                    ("When the shortcut applies", BLUE, [
                        "If f(D) contains only even powers of D, replace D^2 by -a^2.",
                        "Then divide the given sine or cosine by the resulting non-zero number."
                    ], "f(D) = g(D^2)  ->  g(-a^2)"),
                    ("Important condition", ORANGE, [
                        "The denominator must not be zero.",
                        "If odd powers of D are present, use the full operator or complex-number method."
                    ], "g(-a^2) != 0")
                ],
                "remember": [
                    "Use D^2 = -a^2 only for an even polynomial in D.",
                    "If the denominator is zero, use a modified method."
                ]
            },
            {
                "title": "PI for Polynomial Functions",
                "sections": [
                    ("Polynomial forcing", BLUE, [
                        "For X(x) = x^n, expand the inverse operator when the expansion is valid."
                    ], "PI = [1/f(D)]*x^n"),
                    ("Finite expansion", GREEN, [
                        "Higher derivatives of a polynomial eventually become zero.",
                        "Stop when the next derivative is zero."
                    ], "D^(n+1)*x^n = 0")
                ],
                "remember": [
                    "Apply derivatives carefully.",
                    "Only keep terms that are non-zero."
                ]
            },
            {
                "title": "Shortcut Methods: Quick Review",
                "sections": [
                    ("Identify the forcing function", BLUE, [
                        "For exp(a*x), substitute D = a.",
                        "For sin(a*x) or cos(a*x), substitute D^2 = -a^2.",
                        "For x^n, use a finite derivative expansion."
                    ], None),
                    ("Check the condition", ORANGE, [
                        "Check whether the resulting denominator is zero.",
                        "If it is zero, use the appropriate modified rule."
                    ], None)
                ],
                "remember": [
                    "Identify X(x) before choosing a shortcut.",
                    "Check all formula conditions."
                ]
            }
        ]
    },
    {
        "name": "Variation of Parameters", "accent": "#8B5CF6",
        "cards": [
            {
                "title": "Variation of Parameters",
                "sections": [
                    ("Purpose", BLUE, [
                        "A method for finding PI of a non-homogeneous differential equation.",
                        "It replaces arbitrary constants in CF with functions."
                    ], None),
                    ("Second-order standard form", GREEN, [
                        "First divide through so the coefficient of y'' is 1."
                    ], "y'' + P(x)*y' + Q(x)*y = R(x)")
                ],
                "remember": [
                    "First find two independent homogeneous solutions.",
                    "This method is useful when other PI methods are difficult."
                ]
            },
            {
                "title": "Wronskian and PI Formula",
                "sections": [
                    ("Homogeneous solutions", BLUE, [
                        "Let y1 and y2 be independent solutions of the homogeneous equation."
                    ], "CF = C1*y1 + C2*y2"),
                    ("Wronskian", GREEN, [
                        "The Wronskian is used in the variation of parameters formula."
                    ], "W = y1*y2' - y2*y1'"),
                    ("Particular integral", PURPLE, [
                        "For y'' + P(x)*y' + Q(x)*y = R(x), use:"
                    ], "PI = -y1*Integral(y2*R/W) + y2*Integral(y1*R/W)")
                ],
                "remember": [
                    "The equation must first be in standard form.",
                    "The two homogeneous solutions must be independent."
                ]
            },
            {
                "title": "Steps in Variation of Parameters",
                "sections": [
                    ("Procedure", BLUE, [
                        "1. Convert the equation to standard form.",
                        "2. Find y1 and y2 from the homogeneous equation.",
                        "3. Calculate the Wronskian W.",
                        "4. Substitute into the PI formula.",
                        "5. Evaluate both integrals."
                    ], None),
                    ("Final answer", GREEN, [
                        "Add PI to the complementary function."
                    ], "y = C1*y1 + C2*y2 + PI")
                ],
                "remember": [
                    "Divide by the coefficient of y'' first.",
                    "Integration constants are included in CF."
                ]
            }
        ]
    },
    {
        "name": "Engineering Applications", "accent": "#E5484D",
        "cards": [
            {
                "title": "Electrical Circuit Applications",
                "sections": [
                    ("Basic idea", BLUE, [
                        "Differential equations describe changing current, charge and voltage.",
                        "Circuit elements introduce derivatives and integrals."
                    ], None),
                    ("Circuit elements", GREEN, [
                        "Resistor: V_R = R*i",
                        "Inductor: V_L = L*(di/dt)",
                        "Capacitor: V_C = q/C"
                    ], None)
                ],
                "remember": [
                    "Current i = dq/dt.",
                    "Inductors and capacitors introduce differential terms."
                ]
            },
            {
                "title": "RL Circuit",
                "sections": [
                    ("Series RL circuit", BLUE, [
                        "Apply Kirchhoff's voltage law to the series circuit."
                    ], "L*(di/dt) + R*i = E(t)"),
                    ("Symbols", GREEN, [
                        "L = inductance; R = resistance.",
                        "E(t) = applied voltage; i = current."
                    ], None)
                ],
                "remember": [
                    "An RL circuit gives a first-order differential equation.",
                    "Current changes with time."
                ]
            },
            {
                "title": "RC Circuit",
                "sections": [
                    ("Series RC circuit", BLUE, [
                        "Use q for the charge stored in the capacitor.",
                        "Current is i = dq/dt."
                    ], "R*(dq/dt) + q/C = E(t)"),
                    ("Symbols", GREEN, [
                        "R = resistance; C = capacitance.",
                        "E(t) = applied voltage."
                    ], None)
                ],
                "remember": [
                    "RC circuits describe capacitor charging and discharging.",
                    "The equation is first order in charge."
                ]
            },
            {
                "title": "RLC Circuit",
                "sections": [
                    ("Series RLC circuit", BLUE, [
                        "Apply Kirchhoff's voltage law around the series loop."
                    ], "L*q'' + R*q' + q/C = E(t)"),
                    ("Symbols", GREEN, [
                        "L = inductance; R = resistance.",
                        "C = capacitance; q = charge.",
                        "The first derivative of charge is current; its second derivative is the rate of change of current."
                    ], None)
                ],
                "remember": [
                    "A series RLC circuit gives a second-order DE.",
                    "The equation describes circuit transients."
                ]
            },
            {
                "title": "Kirchhoff's Voltage Law",
                "sections": [
                    ("KVL", BLUE, [
                        "The algebraic sum of voltages around a closed loop is zero.",
                        "It is used to construct circuit differential equations."
                    ], "V_R + V_L + V_C = E(t)"),
                    ("Application", GREEN, [
                        "Write voltage drops across R, L and C.",
                        "Equate their sum to the source voltage."
                    ], None)
                ],
                "remember": [
                    "Resistor voltage = R*i.",
                    "Inductor voltage = L*(di/dt).",
                    "Capacitor voltage = q/C."
                ]
            }
        ]
    }
]

# Organize the syllabus into the five sections shown inside Unit 4.
_old_topics = TOPICS
# Keep the original progress IDs so existing bookmarks and revision marks survive.
for _old_topic_index, _old_topic in enumerate(_old_topics):
    for _old_card_index, _old_card in enumerate(_old_topic["cards"]):
        _old_card["_stable_id"] = f"{_old_topic_index}-{_old_card_index}"
_fundamentals = next(t for t in _old_topics if t["name"] == "Fundamentals")["cards"]
_constant = next(t for t in _old_topics if t["name"] == "Constant Coefficients")["cards"]
_general_shortcuts = next(t for t in _old_topics if t["name"] == "General and Shortcut Methods")["cards"]
_variation = next(t for t in _old_topics if t["name"] == "Variation of Parameters")["cards"]
_engineering = next(t for t in _old_topics if t["name"] == "Engineering Applications")["cards"]

_mass_spring_cards = [
    {
        "title": "Mass-Spring System",
        "sections": [
            ("Physical model", BLUE, [
                "A mass attached to a spring moves when displaced from its equilibrium position.",
                "The spring exerts a restoring force opposite to displacement: F = -kx.",
                "Newton's second law gives mass times acceleration equal to the net force."
            ], "m*x'' + k*x = 0"),
            ("Meaning of symbols", GREEN, [
                "Here, m denotes mass, k denotes spring stiffness, and x is displacement from equilibrium.",
                "x'' is acceleration. The equation describes free, undamped vibration."
            ], None)
        ],
        "remember": [
            "The restoring force is proportional to displacement and acts in the opposite direction.",
            "The undamped free mass-spring model is a second-order linear DE."
        ]
    },
    {
        "title": "Damped and Forced Spring System",
        "sections": [
            ("Full model", BLUE, [
                "A damper adds a force proportional to velocity, opposing motion.",
                "An external force F(t) can drive the system."
            ], "m*x'' + c*x' + k*x = F(t)"),
            ("Types of motion", GREEN, [
                "Here, m is mass, c is the damping coefficient, and k is spring stiffness.",
                "F(t) is the applied force, x' is velocity, and x'' is acceleration.",
                "With F(t) = 0 the motion is free; with F(t) not zero it is forced."
            ], None),
            ("Why it matters", ORANGE, [
                "The solution predicts displacement over time and helps study vibration and resonance.",
                "The characteristic roots describe whether motion is underdamped, critically damped or overdamped."
            ], None)
        ],
        "remember": [
            "Mass contributes the second derivative, damping the first derivative, and the spring the displacement term.",
            "This is a direct engineering application of a second-order linear DE."
        ]
    }
]

TOPICS = [
    {"name": "Definition and Standard Form", "accent": "#3B82F6",
     "cards": _fundamentals + _constant[:2]},
    {"name": "General Method", "accent": "#22A55B",
     "cards": _constant[2:] + _general_shortcuts[:1]},
    {"name": "Shortcut Methods", "accent": "#F08C1A",
     "cards": _general_shortcuts[1:]},
    {"name": "Variation of Parameters", "accent": "#8B5CF6",
     "cards": _variation},
    {"name": "Engineering Applications", "accent": "#E5484D",
     "cards": _engineering + _mass_spring_cards}
]

# Give every card a unique ID and its topic name.
for topic_index, topic in enumerate(TOPICS):
    for card_index, card in enumerate(topic["cards"]):
        card["id"] = card.pop("_stable_id", f"mass-spring-{card_index}")
        card["topic"] = topic["name"]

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
    """Convert the app's compact equation notation into LaTeX MathText."""
    value = source.strip().strip('$')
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
    """Render only standalone equations, never fragments of normal prose.

    Explanatory sentences are always kept as plain text. An equation may be
    supplied on its own or after a short label ending in a colon.
    """
    text = line.strip()
    prefix = ""

    if ":" in text:
        possible_prefix, candidate = text.split(":", 1)
        candidate = candidate.strip().rstrip(".")
        # A colon is a safe boundary only when the text after it is an
        # equation by itself. This prevents words after '=' being swallowed.
        if candidate and "=" in candidate:
            prefix = possible_prefix.strip() + ":"
            text = candidate
        else:
            return None
    else:
        text = text.rstrip(".")

    # Require a compact expression on both sides of '='. No natural-language
    # words such as "has", "order", "degree", "and", or "substitute" pass.
    if "=" not in text or len(text) > 150:
        return None
    if re.search(r"[!?]", text):
        return None

    allowed_words = {"sin", "cos", "tan", "exp", "log", "ln", "CF", "PI"}
    words = re.findall(r"[A-Za-z]+", text)
    if any(word not in allowed_words and len(word) > 1 for word in words):
        return None

    # Equation must contain a mathematical operator or derivative notation;
    # this excludes accidental matches in ordinary sentences.
    if not re.search(r"[+*/^()'0-9]", text):
        return None

    return (prefix, text) if prefix else ("", text)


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

    # HOME PAGE: one entry point, as requested.
    def show_home(self):
        self.mode = "home"
        page = QWidget()
        v = QVBoxLayout(page)
        v.setContentsMargins(24, 28, 24, 24)
        v.addStretch(1)

        unit = Click(self.show_topics)
        unit.setStyleSheet(
            f"QFrame{{background:{PANEL};border:1px solid {PANEL_LINE};"
            "border-radius:22px;}"
            f"QFrame:hover{{border:2px solid #6EA8FF;}}"
        )
        unit.setMinimumHeight(230)
        uv = QVBoxLayout(unit)
        uv.setContentsMargins(24, 24, 24, 24)
        uv.addStretch(1)
        uv.addWidget(label("UNIT 4", "font-size:34px;font-weight:bold;", False, Qt.AlignCenter))
        uv.addWidget(label("Linear Differential Equations", f"color:{MUTED};font-size:15px;", False, Qt.AlignCenter))
        uv.addSpacing(12)
        uv.addWidget(label("Tap to open topics", "color:#6EA8FF;font-size:13px;font-weight:bold;", False, Qt.AlignCenter))
        uv.addStretch(1)
        v.addWidget(unit)
        v.addStretch(1)
        self.set_page(page)

    def show_topics(self):
        self.mode = "topics"
        page = QWidget()
        v = QVBoxLayout(page)
        v.setContentsMargins(18, 20, 18, 16)
        v.setSpacing(12)

        header = QHBoxLayout()
        back = QPushButton("← Unit 4")
        back.clicked.connect(self.show_home)
        back.setStyleSheet(self.nav_button_style())
        header.addWidget(back)
        header.addStretch(1)
        v.addLayout(header)
        v.addWidget(label("Unit 4 Topics", "font-size:24px;font-weight:bold;", False))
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
        close.clicked.connect(self.show_topics)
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
