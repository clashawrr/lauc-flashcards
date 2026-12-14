"""
Eigenvalues & Eigenvectors – Revision Flash Cards (PySide6 / Qt version)

Setup (once):   pip3 install PySide6
Run:            python3 eigen_flashcards.py

Keys: Left/Right = prev/next, Esc = back, B = bookmark
Progress is saved in eigen_progress.json next to this file
(separate from demo.py, so the two decks never overwrite each other).
"""
import json
import os
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QFontDatabase, QShortcut, QKeySequence
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout, QLabel,
                               QPushButton, QScrollArea, QStackedWidget, QVBoxLayout, QWidget)

# ───────────────────────────── THEME ─────────────────────────────
BG = "#12161C"; PANEL = "#1C222B"; PANEL_LINE = "#2A323E"
TXT = "#E8ECF2"; MUTED = "#8A94A3"; ACCENT = "#6EA8FF"
PAPER = "#FCFBF6"; INK = "#1B1F3B"
BLUE = ("#3B82F6", "#EEF5FF"); GREEN = ("#22A55B", "#EEFAF2")
ORANGE = ("#F08C1A", "#FFF4E3"); PURPLE = ("#8B5CF6", "#F4EFFF")
RED = ("#E5484D", "#FFF0F0"); YELLOW = ("#EAB308", "#FFFBE6")

# ───────────────────────────── CONTENT ─────────────────────────────
# section = (heading, colour, [bullet lines], formula-or-None)
TOPICS = [
    {
        "name": "Core Definitions", "accent": "#F08C1A",
        "cards": [
            {"title": "The Eigenvalue Equation", "sections": [
                ("Starting point", BLUE, [
                    "For an n × n matrix A and a non-zero column vector X (n × 1):",
                    "A X = λ X  rearranges to  (A − λI) X = 0."],
                 "A X = λ X,    X ≠ 0"),
                ("Condition for X ≠ 0", ORANGE, [
                    "A non-trivial solution exists if and only if (A − λI) is singular."],
                 "| A − λI | = 0"),
            ], "remember": ["Eigenvectors are never the zero vector.",
                            "Singular (A − λI) is what makes X ≠ 0 possible."]},
            {"title": "Characteristic Matrix, Polynomial & Equation", "sections": [
                ("Characteristic matrix", BLUE, [
                    "The matrix (A − λI)."], None),
                ("Characteristic polynomial P(λ)", GREEN, [
                    "Degree-n polynomial from expanding |A − λI|."],
                 "P(λ) = (−1)ⁿ [λⁿ − α₁λⁿ⁻¹ + α₂λⁿ⁻² − … + (−1)ⁿ αₙ]"),
                ("Characteristic equation", ORANGE, [
                    "Set |A − λI| = 0. Its roots λ₁, λ₂, …, λₙ are the eigenvalues.",
                    "Also called characteristic roots or latent values."],
                 "λⁿ − α₁λⁿ⁻¹ + α₂λⁿ⁻² − … + αₙ = 0"),
            ], "remember": ["Matrix → polynomial → equation → roots.",
                            "Eigenvalues = characteristic roots = latent values."]},
            {"title": "Eigenvector, Spectrum & Spectral Shift", "sections": [
                ("Eigenvector (characteristic vector)", BLUE, [
                    "Any non-zero column vector X (n × 1) with A X = λ X for some scalar λ."], None),
                ("Spectrum & spectral matrix", GREEN, [
                    "Spectrum of A: the set of all eigenvalues of A.",
                    "Spectral matrix: diagonal matrix D of order n whose diagonal entries are the eigenvalues of A."], None),
                ("Spectral shift", PURPLE, [
                    "The matrix (A − kI) has eigenvalues λ₁ − k, λ₂ − k, …, λₙ − k."],
                 "eig(A − kI) = λᵢ − k"),
            ], "remember": ["Spectrum = the set of eigenvalues.",
                            "Shifting A by kI shifts every eigenvalue by k."]},
        ]},
    {
        "name": "Properties of Eigenvalues", "accent": "#6EA8FF",
        "cards": [
            {"title": "Special Matrices, Trace & Determinant", "sections": [
                ("Triangular / diagonal", BLUE, [
                    "For upper triangular, lower triangular or diagonal matrices, the eigenvalues are the main diagonal elements."], None),
                ("Trace", GREEN, [
                    "Trace(A) = a₁₁ + a₂₂ + … + aₙₙ",
                    "It equals the sum of the eigenvalues."],
                 "Σ λᵢ = Trace(A)"),
                ("Determinant", ORANGE, [
                    "The product of the eigenvalues equals |A|."],
                 "λ₁ × λ₂ × … × λₙ = |A|"),
            ], "remember": ["Quick check: trace = sum, determinant = product.",
                            "Triangular matrix → just read the diagonal."]},
            {"title": "Eigenvalues of Related Matrices", "sections": [
                ("If A has eigenvalues λ₁, …, λₙ", BLUE, [
                    "A⁻¹ :  1/λ₁, 1/λ₂, …, 1/λₙ",
                    "kA (k ≠ 0) :  kλ₁, kλ₂, …, kλₙ",
                    "Aᵐ :  λ₁ᵐ, λ₂ᵐ, …, λₙᵐ",
                    "adj(A) :  |A|/λ₁, |A|/λ₂, …, |A|/λₙ"], None),
                ("Transpose", GREEN, [
                    "A and Aᵀ have the same eigenvalues."],
                 "eig(Aᵀ) = eig(A)"),
            ], "remember": ["adj(A) = |A| · A⁻¹, hence |A|/λ.",
                            "Same eigenvalues does not mean same eigenvectors."]},
            {"title": "Singular vs Non-singular", "sections": [
                ("Singular  (|A| = 0)", RED, [
                    "If and only if at least one eigenvalue is 0."], None),
                ("Non-singular  (|A| ≠ 0)", GREEN, [
                    "If and only if all eigenvalues are non-zero (λⱼ ≠ 0)."],
                 "|A| = Πλ ≠ 0  ⇔  every λⱼ ≠ 0"),
            ], "remember": ["An eigenvalue MAY be zero.",
                            "A zero eigenvalue means A is not invertible."]},
        ]},
    {
        "name": "Eigenvectors", "accent": "#22A55B",
        "cards": [
            {"title": "Properties of Eigenvectors", "sections": [
                ("Not unique", BLUE, [
                    "If X is an eigenvector for λ, then kX is also one, for any non-zero scalar k."], None),
                ("Zero or not?", ORANGE, [
                    "An eigenvalue may be zero.",
                    "An eigenvector must NOT be zero."], None),
                ("Distinct eigenvalues", GREEN, [
                    "Their eigenvectors are linearly independent.",
                    "Two distinct eigenvalues cannot share the same eigenvector."], None),
                ("Repeated eigenvalues", PURPLE, [
                    "Linearly independent eigenvectors may or may not exist.",
                    "An n × n matrix has at most n linearly independent eigenvectors."], None),
            ], "remember": ["Eigenvectors are directions, not fixed vectors.",
                            "Distinct λ ⇒ independent eigenvectors."]},
            {"title": "Orthogonal Eigenvectors", "sections": [
                ("Definition", BLUE, [
                    "Two eigenvectors X₁ and X₂ are orthogonal when their dot product is zero."],
                 "X₁ᵀ X₂ = 0"),
            ], "remember": ["Orthogonal means perpendicular.",
                            "Symmetric matrices guarantee this for distinct λ."]},
            {"title": "Symmetric vs Non-symmetric", "sections": [
                ("Non-symmetric (order n)", ORANGE, [
                    "Eigenvalues can be real and complex.",
                    "Eigenvectors are linearly independent.",
                    "Repeated eigenvalue: (n − r) independent eigenvectors, where r = rank of the coefficient matrix.",
                    "That count may be fewer than n."],
                 "independent X = n − r"),
                ("Symmetric (order n)", GREEN, [
                    "Eigenvalues are real.",
                    "Eigenvectors are linearly independent and orthogonal for distinct eigenvalues.",
                    "Orthogonal eigenvectors can also be found for repeated eigenvalues."], None),
            ], "remember": ["Symmetric = real eigenvalues + orthogonal eigenvectors.",
                            "Non-symmetric may have too few eigenvectors."]},
        ]},
    {
        "name": "Formulas & Methods", "accent": "#8B5CF6",
        "cards": [
            {"title": "Cramer's Rule (Two Equations, Three Unknowns)", "sections": [
                ("Setup", BLUE, [
                    "Homogeneous system:",
                    "a₁x + b₁y + c₁z = 0",
                    "a₂x + b₂y + c₂z = 0"], None),
                ("Solution ratios", GREEN, [
                    "Each ratio uses a 2 × 2 determinant from the coefficients; note the minus sign on the middle term."],
                 "x / |b₁ c₁; b₂ c₂|  =  −y / |a₁ c₁; a₂ c₂|  =  z / |a₁ b₁; a₂ b₂|"),
            ], "remember": ["Cover one column at a time to get each determinant.",
                            "Don't forget the minus sign on y."]},
            {"title": "Characteristic Equation: 2 × 2 and 3 × 3", "sections": [
                ("2 × 2 matrix", BLUE, [
                    "S₁ = Trace(A) = a₁₁ + a₂₂",
                    "|A| = a₁₁a₂₂ − a₁₂a₂₁"],
                 "λ² − S₁λ + |A| = 0"),
                ("3 × 3 matrix", ORANGE, [
                    "S₁ = a₁₁ + a₂₂ + a₃₃  (trace)",
                    "S₂ = M₁₁ + M₂₂ + M₃₃  (sum of order-2 minors of the diagonal elements)"],
                 "λ³ − S₁λ² + S₂λ − |A| = 0"),
            ], "remember": ["Signs alternate: + − + − .",
                            "S₂ uses minors of the diagonal elements only."]},
            {"title": "Finding Eigenvalues & Eigenvectors (3 × 3)", "sections": [
                ("Steps", GREEN, [
                    "1. Find λ₁, λ₂, λ₃ from the characteristic equation.",
                    "2. Set up (A − λI) X = 0.",
                    "3. For each distinct λᵢ, find Xᵢ using Cramer's rule on two distinct equations of the system.",
                    "4. Check whether A is symmetric or non-symmetric, and whether the eigenvalues are repeated or distinct, then apply the matching case rules."], None),
            ], "remember": ["Pick two independent equations for Cramer's rule.",
                            "Case rules depend on symmetry and repetition."]},
            {"title": "Symmetric 3 × 3 with Repeated Eigenvalues", "sections": [
                ("Get X₃ orthogonally", PURPLE, [
                    "1. Find X₁ (for the non-repeated eigenvalue) and X₂ (one independent vector for the repeated eigenvalue).",
                    "2. Let X₃ = (l, m, n) and apply the orthogonality conditions.",
                    "3. Solve the two equations to get X₃."],
                 "X₁ᵀ X₃ = 0   and   X₂ᵀ X₃ = 0"),
            ], "remember": ["Result: three independent, mutually orthogonal vectors.",
                            "Only works this way for symmetric matrices."]},
        ]},
]

for ti, t in enumerate(TOPICS):
    for ci, c in enumerate(t["cards"]):
        c["id"] = f"{ti}-{ci}"
        c["topic"] = t["name"]


SAVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "eigen_progress.json")


def load_state():
    try:
        with open(SAVE) as f:
            return json.load(f)
    except Exception:
        return {}


def save_state(s):
    try:
        with open(SAVE, "w") as f:
            json.dump(s, f)
    except Exception:
        pass


def pick_font(*names):
    have = set(QFontDatabase.families())
    return next((n for n in names if n in have), "Helvetica")


HAND = "Helvetica"  # set once the QApplication exists


def label(text, css="", wrap=True, align=None):
    l = QLabel(text)
    l.setWordWrap(wrap)
    l.setStyleSheet("background:transparent;border:none;" + css)
    if align:
        l.setAlignment(align)
    return l


class Click(QFrame):
    def __init__(self, cb):
        super().__init__()
        self.cb = cb
        self.setCursor(Qt.PointingHandCursor)

    def mousePressEvent(self, e):
        self.cb()


class Window(QWidget):
    def __init__(self):
        super().__init__()
        global HAND
        HAND = pick_font("Segoe Print", "Ink Free", "Bradley Hand", "Chalkboard SE", "Noteworthy",
                         "Marker Felt", "Comic Sans MS", "Comic Neue")
        self.setWindowTitle("Eigenvalues • Revision Flash Cards")
        self.resize(440, 860)
        self.setMinimumSize(400, 700)
        self.setStyleSheet(f"QWidget{{background:{BG};color:{TXT};font-family:Helvetica;}}")
        self.state = load_state()
        self.stack = QStackedWidget()
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.addWidget(self.stack)
        self.mode = "home"
        self.deck, self.idx = [], 0
        QShortcut(QKeySequence(Qt.Key_Left), self, lambda: self.step(-1))
        QShortcut(QKeySequence(Qt.Key_Right), self, lambda: self.step(1))
        QShortcut(QKeySequence(Qt.Key_Escape), self, self.show_home)
        QShortcut(QKeySequence(Qt.Key_B), self, self.toggle_bm)
        self.show_home()

    # ── state
    def st(self, cid):
        return self.state.setdefault(cid, {"seen": False, "revise": False, "memo": False, "bm": False})

    def all_cards(self):
        return [c for t in TOPICS for c in t["cards"]]

    def filtered(self, kind):
        cs = self.all_cards()
        if kind == "revise":
            return [c for c in cs if self.st(c["id"])["revise"]]
        if kind == "bm":
            return [c for c in cs if self.st(c["id"])["bm"]]
        if kind == "unseen":
            return [c for c in cs if not self.st(c["id"])["seen"]]
        return cs

    def set_page(self, w):
        while self.stack.count():
            old = self.stack.widget(0)
            self.stack.removeWidget(old)
            old.deleteLater()
        self.stack.addWidget(w)

    # ───────────── HOME ─────────────
    def show_home(self):
        self.mode = "home"
        page = QWidget()
        v = QVBoxLayout(page)
        v.setContentsMargins(18, 22, 18, 12)
        v.setSpacing(4)
        v.addWidget(label("Eigenvalues & Eigenvectors", "font-size:24px;font-weight:bold;", False))
        v.addWidget(label(f"{len(TOPICS)} Topics  •  {len(self.all_cards())} Formula Cards available",
                          f"color:{MUTED};font-size:13px;", False))
        v.addSpacing(14)

        row = QHBoxLayout()
        row.setSpacing(8)
        for ic, name, kind, col in [("☰", "All Formulae", "all", ACCENT), ("↺", "Revise", "revise", "#FF6B6B"),
                                    ("★", "Bookmarks", "bm", "#6EA8FF"), ("◉", "Not Seen", "unseen", "#F5B83D")]:
            n = len(self.filtered(kind))
            t = Click(lambda k=kind, nm=name: self.open_filter(k, nm))
            t.setStyleSheet(f"QFrame{{background:{PANEL};border:1px solid {PANEL_LINE};border-radius:16px;}}")
            t.setFixedHeight(100)
            tl = QVBoxLayout(t)
            tl.setSpacing(3)
            tl.addWidget(label(ic, f"color:{col};font-size:22px;font-weight:bold;", False, Qt.AlignCenter))
            tl.addWidget(label(name, "font-size:11px;font-weight:bold;", False, Qt.AlignCenter))
            tl.addWidget(label(f"{n} Cards", f"color:{MUTED};font-size:11px;", False, Qt.AlignCenter))
            row.addWidget(t)
        v.addLayout(row)
        v.addSpacing(16)
        v.addWidget(label("All Topics", "font-size:18px;font-weight:bold;", False))
        v.addSpacing(6)

        grid = QGridLayout()
        grid.setSpacing(14)
        for i, t in enumerate(TOPICS):
            grid.addWidget(self.deck_tile(t), i // 2, i % 2, Qt.AlignTop)
        v.addLayout(grid)
        v.addStretch(1)
        self.toast = label("", f"color:#F5B83D;font-size:12px;", False, Qt.AlignCenter)
        v.addWidget(self.toast)
        self.set_page(page)

    def deck_tile(self, t):
        w = Click(lambda: self.open_deck(t["cards"]))
        w.setStyleSheet("QFrame{border:none;}")
        v = QVBoxLayout(w)
        v.setContentsMargins(0, 0, 0, 0)
        v.setSpacing(6)
        prev = QFrame()
        prev.setFixedHeight(170)
        prev.setStyleSheet(f"QFrame{{background:{PAPER};border:2px solid {t['accent']};border-radius:16px;}}")
        pl = QVBoxLayout(prev)
        pl.setContentsMargins(10, 8, 10, 8)
        pl.setSpacing(6)
        c0 = t["cards"][0]
        pl.addWidget(label(c0["title"], f"color:{INK};font-family:'{HAND}';font-size:13px;font-weight:bold;"))
        for head, (col, tint), lines, _ in c0["sections"][:2]:
            b = QFrame()
            b.setStyleSheet(f"QFrame{{background:{tint};border:1px solid {col};border-radius:8px;}}")
            bl = QVBoxLayout(b)
            bl.setContentsMargins(6, 3, 6, 3)
            bl.setSpacing(0)
            bl.addWidget(label(head, f"color:{col};font-family:'{HAND}';font-size:10px;font-weight:bold;", False))
            bl.addWidget(label(lines[0], f"color:{INK};font-family:'{HAND}';font-size:9px;"))
            pl.addWidget(b)
        pl.addStretch(1)
        v.addWidget(prev)
        v.addWidget(label(t["name"], "font-size:14px;font-weight:bold;"))
        v.addWidget(label(f"{len(t['cards'])} cards", f"color:{MUTED};font-size:12px;", False))
        return w

    def open_filter(self, kind, name):
        cards = self.filtered(kind)
        if not cards:
            self.toast.setText(f"No cards in “{name}” yet.")
            return
        self.open_deck(cards)

    # ───────────── VIEWER ─────────────
    def open_deck(self, cards):
        self.deck, self.idx = cards, 0
        self.mode = "viewer"
        page = QWidget()
        v = QVBoxLayout(page)
        v.setContentsMargins(14, 14, 14, 12)
        v.setSpacing(6)

        top = QHBoxLayout()
        self.counter = label("", "background:#3A424E;color:white;border-radius:8px;padding:3px 10px;"
                                 "font-size:12px;font-weight:bold;", False)
        top.addWidget(self.counter, 0, Qt.AlignLeft)
        top.addStretch(1)
        x = QPushButton("✕")
        x.setCursor(Qt.PointingHandCursor)
        x.setStyleSheet(f"QPushButton{{border:none;font-size:20px;color:{TXT};background:transparent;}}")
        x.clicked.connect(self.show_home)
        top.addWidget(x)
        v.addLayout(top)

        self.prog = QHBoxLayout()
        self.prog.setSpacing(6)
        v.addLayout(self.prog)
        self.crumb = label("", f"color:{MUTED};font-size:13px;", False)
        v.addWidget(self.crumb)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setStyleSheet(f"QScrollArea{{background:{PAPER};border-radius:12px;}}"
                                  "QScrollBar:vertical{width:8px;background:transparent;}"
                                  "QScrollBar::handle:vertical{background:#C9C9C9;border-radius:4px;}"
                                  "QScrollBar::add-line,QScrollBar::sub-line{height:0;}")
        v.addWidget(self.scroll, 1)

        bar = QHBoxLayout()
        bar.setSpacing(8)
        self.b_rev = self.pill("Need Revision", "#FF6B6B", self.need_revision)
        self.b_mem = self.pill("Memorize", "#34C77B", self.memorize)
        self.b_bm = self.pill("★", TXT, self.toggle_bm)
        self.b_bm.setFixedWidth(52)
        bar.addWidget(self.b_rev, 1)
        bar.addWidget(self.b_mem, 1)
        bar.addWidget(self.b_bm)
        v.addLayout(bar)
        self.set_page(page)
        self.render_card()

    def pill(self, text, col, cb):
        b = QPushButton(text)
        b.setFixedHeight(48)
        b.setCursor(Qt.PointingHandCursor)
        b.setStyleSheet(f"QPushButton{{border:2px solid {col};border-radius:24px;color:{col};"
                        f"font-size:14px;font-weight:bold;background:{BG};}}"
                        f"QPushButton:hover{{background:{PANEL};}}")
        b.clicked.connect(cb)
        return b

    def render_card(self):
        card = self.deck[self.idx]
        s = self.st(card["id"])
        s["seen"] = True
        save_state(self.state)
        n = len(self.deck)
        self.counter.setText(f"{self.idx + 1}/{n}")
        self.crumb.setText(f"{card['topic']}  •  {card['title']}")
        while self.prog.count():
            it = self.prog.takeAt(0)
            if it.widget():
                it.widget().deleteLater()
        for i in range(n):
            seg = QFrame()
            seg.setFixedHeight(6)
            col = "#FFFFFF" if i == self.idx else ("#8A94A3" if i < self.idx else "#3A424E")
            seg.setStyleSheet(f"background:{col};border-radius:3px;")
            self.prog.addWidget(seg)
        self.b_bm.setStyleSheet(self.b_bm.styleSheet().replace(
            f"background:{BG};", "background:#27406B;") if s["bm"] else
            self.b_bm.styleSheet().replace("background:#27406B;", f"background:{BG};"))
        self.scroll.setWidget(self.build_card(card))
        self.scroll.verticalScrollBar().setValue(0)

    def build_card(self, card):
        F = f"font-family:'{HAND}';"
        w = QWidget()
        w.setStyleSheet(f"background:{PAPER};")
        v = QVBoxLayout(w)
        v.setContentsMargins(16, 20, 16, 20)
        v.setSpacing(8)
        v.addWidget(label(card["title"], F + f"color:{INK};font-size:24px;font-weight:bold;", True, Qt.AlignCenter))
        ul = QFrame()
        ul.setFixedHeight(3)
        ul.setStyleSheet("background:#C9B6FF;border-radius:1px;margin:0 70px;")
        v.addWidget(ul)
        v.addSpacing(8)

        for n, (head, (col, tint), lines, formula) in enumerate(card["sections"], 1):
            h = QHBoxLayout()
            h.setSpacing(10)
            num = QLabel(str(n))
            num.setFixedSize(30, 30)
            num.setAlignment(Qt.AlignCenter)
            num.setStyleSheet(f"border:2px solid {col};border-radius:15px;color:{INK};"
                              f"background:{PAPER};font-weight:bold;font-size:13px;")
            h.addWidget(num)
            h.addWidget(label(head, F + f"color:{INK};font-size:17px;font-weight:bold;", False))
            h.addStretch(1)
            v.addLayout(h)
            box = QFrame()
            box.setObjectName("box")
            box.setStyleSheet(f"QFrame#box{{background:{tint};border:2px solid {col};border-radius:14px;}}")
            bl = QVBoxLayout(box)
            bl.setContentsMargins(14, 10, 14, 10)
            bl.setSpacing(6)
            for ln in lines:
                bl.addWidget(label("•  " + ln, F + f"color:{INK};font-size:14px;"))
            if formula:
                fx = QFrame()
                fx.setObjectName("fx")
                fx.setStyleSheet(f"QFrame#fx{{background:#FFFFFF;border:1px solid {col};border-radius:10px;}}")
                fl = QVBoxLayout(fx)
                fl.setContentsMargins(10, 8, 10, 8)
                fl.addWidget(label(formula, f"color:{col};font-size:15px;font-weight:bold;", True, Qt.AlignCenter))
                bl.addWidget(fx)
            v.addWidget(box)
            v.addSpacing(6)

        # Remember
        badge = label("Remember", F + f"color:{INK};background:#FFE58A;border:1px solid #E0B800;"
                                      "border-radius:6px;padding:2px 12px;font-size:14px;font-weight:bold;", False)
        v.addWidget(badge, 0, Qt.AlignLeft)
        rb = QFrame()
        rb.setObjectName("rb")
        rb.setStyleSheet(f"QFrame#rb{{background:{PURPLE[1]};border:2px solid {PURPLE[0]};border-radius:14px;}}")
        rl = QVBoxLayout(rb)
        rl.setContentsMargins(14, 10, 14, 10)
        for ln in card["remember"]:
            rl.addWidget(label("✓  " + ln, F + f"color:{INK};font-size:14px;"))
        v.addWidget(rb)
        v.addStretch(1)
        return w

    # ── actions
    def step(self, d):
        if self.mode == "viewer" and 0 <= self.idx + d < len(self.deck):
            self.idx += d
            self.render_card()

    def advance(self):
        if self.idx + 1 < len(self.deck):
            self.idx += 1
            self.render_card()
        else:
            self.show_home()

    def need_revision(self):
        s = self.st(self.deck[self.idx]["id"])
        s["revise"], s["memo"] = True, False
        save_state(self.state)
        self.advance()

    def memorize(self):
        s = self.st(self.deck[self.idx]["id"])
        s["revise"], s["memo"] = False, True
        save_state(self.state)
        self.advance()

    def toggle_bm(self):
        if self.mode != "viewer":
            return
        s = self.st(self.deck[self.idx]["id"])
        s["bm"] = not s["bm"]
        save_state(self.state)
        self.render_card()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Window()
    win.show()
    sys.exit(app.exec())