# main.py: shared flashcard app for Units 1 to 4.
# Unit content stays in unit1.py, unit2.py, unit3.py and unit4.py.
# Keyboard: Left/Right = previous/next, Esc = home, B = bookmark.

import html
import importlib
import importlib.util
import json
import os
import re
import sys
from io import BytesIO

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QFontDatabase, QKeySequence, QPixmap, QShortcut
from PySide6.QtWidgets import (
    QApplication, QFrame, QGridLayout, QHBoxLayout, QLabel,
    QPushButton, QScrollArea, QSizePolicy, QVBoxLayout, QWidget
)

# Matplotlib MathText draws the LaTeX-style formulas (no LaTeX install needed).
# Setup: pip install PySide6 matplotlib
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

# ---------- Original dark theme colours ----------
BG = "#12161C"
PANEL = "#1C222B"
LINE = "#2A323E"
TXT = "#E8ECF2"
MUTED = "#8A94A3"
PAPER = "#FCFBF6"
INK = "#1B1F3B"

# Pastel colours matching the reference flashcard.
PINK = "#F9E9EB"
LAVENDER = "#F0EAF8"
MINT = "#EAF4ED"
YELLOW = "#FBF5DE"

# Section colours matching the blue, green and purple boxes in the reference.
COLOURS = {
    "blue": ("#3885FF", "#EEF5FF"),
    "green": ("#16A85B", "#EEFAF2"),
    "orange": ("#D99A52", "#FBF0E1"),
    "purple": ("#8955FF", "#F4EFFF"),
    "red": ("#D77F8A", "#F9E9EB"),
    "yellow": ("#C5A64E", "#FBF5DE"),
}

SAVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "flashcard_progress.json")
FONT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Bladge.ttf")


def load_units():
    """Load whichever unit files are present beside main.py."""
    units = {}
    for number in range(1, 5):
        name = f"unit{number}"
        if importlib.util.find_spec(name) is None:
            continue
        unit = importlib.import_module(name)
        for topic in unit.TOPICS:
            for card in topic["cards"]:
                card["id"] = f"u{number}|{topic['name']}|{card['title']}"
                card["topic"] = topic["name"]
        units[number] = unit
    return units


def load_state():
    """Read saved card progress. Return an empty dictionary if none exists."""
    try:
        with open(SAVE, encoding="utf-8") as file:
            return json.load(file)
    except (OSError, ValueError):
        return {}


def save_state(state):
    """Save progress in a small JSON file."""
    try:
        with open(SAVE, "w", encoding="utf-8") as file:
            json.dump(state, file, indent=2)
    except OSError as error:
        print("Could not save progress:", error)


def label(text, css="", align=None):
    """Create a text label and apply its visual style."""
    item = QLabel(text)
    item.setTextFormat(Qt.PlainText)
    item.setWordWrap(True)
    item.setStyleSheet("background:transparent;border:none;" + css)
    if align is not None:
        item.setAlignment(align)
    return item


def rich(text):
    """Turn plain text such as y_c, m_{12}, e^{ax}, e^(2x) and phi into small rich text.

    Subscripts, superscripts and the Greek letter phi are shown properly.
    Everything else is escaped, so ordinary text is displayed exactly as written.
    """
    text = html.escape(text, quote=False)
    text = re.sub(r"\bphi\b", "\u03c6", text)
    text = re.sub(
        r"\^\{([^{}]*)\}|\^\(([^()]*)\)|\^(\w)",
        lambda m: "<sup>" + (m.group(1) or m.group(2) or m.group(3)) + "</sup>", text)
    text = re.sub(
        r"_\{([^{}]*)\}|_(\w)",
        lambda m: "<sub>" + (m.group(1) or m.group(2)) + "</sub>", text)
    return text


def rich_label(text, css="", align=None):
    """Like label(), but shows subscripts and superscripts (see rich())."""
    item = label("", css, align)
    item.setTextFormat(Qt.RichText)
    item.setText(rich(text))
    return item


class MathFormula(QLabel):
    """A formula drawn by Matplotlib MathText and shown as a sharp image.

    The formula is written in LaTeX, for example r"\\frac{dy}{dx}=\\lambda y".
    If Matplotlib cannot read a formula, the raw text is shown instead.
    """
    SCALE = 2.2          # image pixels per on-screen pixel, for a crisp result
    _cache = {}

    def __init__(self, source, colour):
        super().__init__()
        self.setAlignment(Qt.AlignCenter)
        self.setStyleSheet("background:transparent;border:none;")
        self.source_pixmap = self.draw(source, colour)
        if self.source_pixmap is None:
            self.setTextFormat(Qt.PlainText)
            self.setWordWrap(True)
            self.setText(source)
            self.setStyleSheet(
                f"background:transparent;border:none;color:{colour};font-size:14px;font-weight:bold;")
            return
        # Ignored width lets the formula shrink to fit a narrow window.
        self.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        self.setMinimumHeight(round(self.source_pixmap.height() / self.SCALE) + 6)
        self.fit()

    @classmethod
    def draw(cls, source, colour):
        key = (source, colour)
        if key not in cls._cache:
            cls._cache[key] = cls.render(source, colour)
        return cls._cache[key]

    @classmethod
    def render(cls, source, colour):
        try:
            figure = Figure(figsize=(1, 1), dpi=100)
            FigureCanvasAgg(figure)
            figure.text(0.5, 0.5, "$" + source.strip().strip("$") + "$",
                        ha="center", va="center", color=colour, fontsize=15)
            data = BytesIO()
            figure.savefig(data, format="png", dpi=int(100 * cls.SCALE),
                           transparent=True, bbox_inches="tight", pad_inches=0.06)
            pixmap = QPixmap()
            pixmap.loadFromData(data.getvalue(), "PNG")
            return None if pixmap.isNull() else pixmap
        except Exception as error:
            print("Could not draw formula:", source, "-", error)
            return None

    def fit(self):
        """Show the image at its natural size, or smaller if the window is narrow."""
        natural = self.source_pixmap.width() / self.SCALE
        width = max(40, min(natural, self.width() - 12))
        pixmap = self.source_pixmap.scaledToWidth(round(width * self.SCALE), Qt.SmoothTransformation)
        pixmap.setDevicePixelRatio(self.SCALE)
        self.setPixmap(pixmap)

    def resizeEvent(self, event):
        if self.source_pixmap is not None:
            self.fit()
        super().resizeEvent(event)


def box(fill, border, radius=14, thickness=1):
    """Create a rounded coloured box and its vertical layout."""
    frame = QFrame()
    frame.setObjectName("colourBox")
    frame.setStyleSheet(
        f"QFrame#colourBox{{background:{fill};border:{thickness}px solid {border};"
        f"border-radius:{radius}px;}}"
    )
    inside = QVBoxLayout(frame)
    inside.setContentsMargins(12, 10, 12, 10)
    inside.setSpacing(7)
    return frame, inside


def button(text, colour, action, fill="#FFFFFF"):
    """Create a button and connect its click to an action function."""
    item = QPushButton(text)
    item.setCursor(Qt.PointingHandCursor)
    item.setFocusPolicy(Qt.NoFocus)
    item.setMinimumHeight(42)
    item.setStyleSheet(
        f"QPushButton{{color:{colour};background:{fill};border:1px solid {colour};"
        "border-radius:18px;font-size:13px;font-weight:600;padding:7px 12px;}"
        f"QPushButton:hover{{background:{YELLOW};}}"
        "QPushButton:disabled{color:#B8B5B0;background:#F2F0EC;border-color:#E5E1DA;}"
    )
    item.clicked.connect(lambda: action())
    return item


def scroll_area(content, fill):
    """Put a widget inside an area that can scroll."""
    area = QScrollArea()
    area.setWidgetResizable(True)
    area.setFrameShape(QFrame.NoFrame)
    area.setFocusPolicy(Qt.NoFocus)
    area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    content.setObjectName("scrollPage")
    content.setStyleSheet(f"QWidget#scrollPage{{background:{fill};}}")
    area.setWidget(content)
    return area


class Click(QFrame):
    """A frame that behaves like a button when clicked."""
    def __init__(self, action):
        super().__init__()
        self.action = action
        self.setCursor(Qt.PointingHandCursor)

    def mousePressEvent(self, event):
        self.action()


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Revision Flash Cards")
        self.resize(900, 780)
        self.setMinimumSize(620, 620)
        # Use Bladge for decorative headings when the font file is present.
        # Georgia is the fallback, so the app still works without Bladge.ttf.
        font_id = QFontDatabase.addApplicationFont(FONT_FILE)
        if font_id != -1:
            self.heading_font = QFontDatabase.applicationFontFamilies(font_id)[0]
        else:
            self.heading_font = "Georgia"

        # Use a clean font for explanations, formulas and buttons.
        available_fonts = QFontDatabase.families()
        self.body_font = "Segoe UI"
        for font_name in ["Aptos", "Segoe UI", "Arial"]:
            if font_name in available_fonts:
                self.body_font = font_name
                break
        self.setFont(QFont(self.body_font, 10))
        self.setStyleSheet(
            f"QWidget{{background:{BG};color:{TXT};font-family:'{self.body_font}';font-size:10pt;}}"
        )

        self.units = load_units()
        self.state = load_state()
        self.unit = 1
        self.deck = []
        self.index = 0
        self.viewing = False
        self.page = None

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)

        QShortcut(QKeySequence(Qt.Key_Left), self, lambda: self.step(-1))
        QShortcut(QKeySequence(Qt.Key_Right), self, lambda: self.step(1))
        QShortcut(QKeySequence(Qt.Key_Escape), self, self.show_home)
        QShortcut(QKeySequence(Qt.Key_B), self, self.toggle_bookmark)

        self.show_home()

    # ---------- Progress data ----------
    def status(self, card):
        """Get this card's saved status, creating default values if needed."""
        blank = {"seen": False, "revise": False, "memorized": False, "bookmark": False}
        saved = self.state.setdefault(card["id"], blank)
        saved.setdefault("memorized", False)
        return saved

    def topics(self):
        if self.unit in self.units:
            return self.units[self.unit].TOPICS
        return []

    def cards(self, kind="all"):
        """Return all cards, or only cards matching a progress category."""
        every = [card for topic in self.topics() for card in topic["cards"]]
        if kind == "revise":
            return [card for card in every if self.status(card)["revise"]]
        if kind == "memorized":
            return [card for card in every if self.status(card)["memorized"]]
        if kind == "bookmark":
            return [card for card in every if self.status(card)["bookmark"]]
        if kind == "unseen":
            return [card for card in every if not self.status(card)["seen"]]
        return every

    # ---------- Screen helpers ----------
    def new_page(self):
        """Remove the old screen and create a fresh screen area."""
        if self.page is not None:
            self.page.hide()
            self.page.deleteLater()
        self.page = QWidget()
        self.main_layout.addWidget(self.page)
        layout = QVBoxLayout(self.page)
        layout.setContentsMargins(28, 22, 28, 22)
        layout.setSpacing(13)
        return layout

    def title_banner(self, small_text):
        """Create the decorative app heading used on the home screen."""
        banner = QWidget()
        layout = QVBoxLayout(banner)
        layout.setContentsMargins(0, 0, 0, 4)
        layout.setSpacing(1)
        title = label("FLASHCARD", f"font-family:'{self.heading_font}';font-size:34px;font-weight:bold;color:{TXT};")
        title.setAlignment(Qt.AlignCenter)
        subtitle = label(small_text.upper(), "font-size:12px;font-weight:bold;letter-spacing:2px;color:#D77F8A;")
        subtitle.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        return banner

    def choose_unit(self, number):
        self.unit = number
        self.show_home()

    def show_home(self):
        self.viewing = False
        layout = self.new_page()
        layout.addWidget(self.title_banner("Study  •  Revise  •  Remember"))

        units_row = QHBoxLayout()
        units_row.setSpacing(8)
        for number in range(1, 5):
            chosen = number == self.unit
            units_row.addWidget(button(
                f"Unit {number}", "#FFFFFF" if chosen else MUTED,
                lambda n=number: self.choose_unit(n),
                "#6B5797" if chosen else PANEL
            ))
        layout.addLayout(units_row)

        if self.unit not in self.units:
            layout.addWidget(label("This unit has not been added yet.", f"font-size:18px;color:{MUTED};", Qt.AlignCenter), 1)
            return

        unit_title = label(self.units[self.unit].TITLE,
                           f"font-family:'{self.heading_font}';font-size:21px;font-weight:bold;color:{TXT};")
        unit_title.setAlignment(Qt.AlignCenter)
        layout.addWidget(unit_title)
        summary = label(f"{len(self.topics())} Topics     •     {len(self.cards())} Cards",
                        f"font-size:12px;color:{MUTED};")
        summary.setAlignment(Qt.AlignCenter)
        layout.addWidget(summary)

        # Small counters show how many cards are in each progress group.
        counters = QHBoxLayout()
        counters.setSpacing(9)
        counter_data = [
            ("All", "all", "#79AFFF", PANEL),
            ("Revise", "revise", "#F08D98", PANEL),
            ("Learned", "memorized", "#65B98A", PANEL),
            ("Saved", "bookmark", "#B69AEF", PANEL),
            ("New", "unseen", "#E9C96C", PANEL),
        ]
        for name, kind, colour, fill in counter_data:
            found = self.cards(kind)
            tile = Click(lambda deck=found: self.open_deck(deck))
            tile.setStyleSheet(f"QFrame{{background:{fill};border:1px solid {LINE};border-radius:13px;}}")
            inside = QVBoxLayout(tile)
            inside.setContentsMargins(5, 9, 5, 8)
            inside.addWidget(label(str(len(found)), f"font-size:21px;font-weight:bold;color:{colour};", Qt.AlignCenter))
            inside.addWidget(label(name, f"font-size:10px;font-weight:bold;color:{TXT};", Qt.AlignCenter))
            counters.addWidget(tile, 1)
        layout.addLayout(counters)

        # Topic cards are arranged in two columns.
        holder = QWidget()
        grid = QGridLayout(holder)
        grid.setContentsMargins(0, 5, 0, 0)
        grid.setHorizontalSpacing(14)
        grid.setVerticalSpacing(14)
        grid.setAlignment(Qt.AlignTop)
        for i, topic in enumerate(self.topics()):
            grid.addWidget(self.deck_tile(topic), i // 2, i % 2)
        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)
        layout.addWidget(scroll_area(holder, BG), 1)

    def deck_tile(self, topic):
        """Make a notebook-style preview tile for one topic."""
        colour, fill = COLOURS.get(topic.get("colour", "blue"), COLOURS["blue"])
        tile = Click(lambda: self.open_deck(topic["cards"]))
        tile.setStyleSheet(f"QFrame{{background:{PANEL};border:1px solid {LINE};border-radius:15px;}}")
        layout = QVBoxLayout(tile)
        layout.setContentsMargins(12, 11, 12, 11)
        layout.setSpacing(7)

        heading = label(topic["name"].upper(),
                        f"font-family:'{self.heading_font}';font-size:16px;font-weight:bold;color:{colour};")
        layout.addWidget(heading)
        line = QFrame()
        line.setFixedHeight(4)
        line.setStyleSheet(f"background:{fill};border:1px solid {colour};border-radius:2px;")
        layout.addWidget(line)

        first = topic["cards"][0]
        layout.addWidget(rich_label(first["title"], f"font-size:13px;font-weight:bold;color:{TXT};"))
        for section in self.sections(first)[:2]:
            border, section_fill = COLOURS.get(section.get("colour", "blue"), COLOURS["blue"])
            preview, inside = box(section_fill, border, 8, 1)
            inside.setContentsMargins(8, 5, 8, 5)
            inside.addWidget(label(section["heading"], f"font-size:11px;font-weight:bold;color:{border};"))
            layout.addWidget(preview)
        layout.addWidget(label(f"{len(topic['cards'])} study cards  →", f"font-size:11px;color:{MUTED};"))
        return tile

    def sections(self, card):
        """Support both full cards and the shorter points/formula card format."""
        short = [{"heading": "Key Points", "points": card.get("points", []), "formula": card.get("formula", "")}]
        return card.get("sections", short)

    # ---------- Flashcard screen ----------
    def open_deck(self, cards):
        if not cards:
            return
        self.deck = cards
        self.index = 0
        self.show_card()

    def show_card(self):
        self.viewing = True
        card = self.deck[self.index]
        status = self.status(card)
        status["seen"] = True
        save_state(self.state)
        layout = self.new_page()

        top = QHBoxLayout()
        top.addWidget(label(f"CARD {self.index + 1} OF {len(self.deck)}", f"font-size:12px;font-weight:bold;color:{MUTED};"))
        top.addStretch()
        top.addWidget(button("✕ Home", MUTED, self.show_home))
        layout.addLayout(top)

        # A simple progress strip shows the current position in the deck.
        progress = QHBoxLayout()
        progress.setSpacing(4)
        for i in range(len(self.deck)):
            bar = QFrame()
            bar.setFixedHeight(6)
            colour = "#D77F8A" if i <= self.index else LINE
            bar.setStyleSheet(f"background:{colour};border-radius:3px;")
            progress.addWidget(bar)
        layout.addLayout(progress)

        topic_label = rich_label(f"{card['topic']}  /  {card['title']}", f"font-size:12px;color:{MUTED};")
        layout.addWidget(topic_label)

        # The card background is set by scroll_area() below.
        paper = QWidget()
        page = QVBoxLayout(paper)
        page.setContentsMargins(22, 20, 22, 20)
        page.setSpacing(12)

        card_title = rich_label(card["title"],
                           f"font-family:'{self.heading_font}';color:{INK};font-size:24px;font-weight:bold;",
                           Qt.AlignCenter)
        page.addWidget(card_title)
        underline = QFrame()
        underline.setFixedHeight(5)
        underline.setStyleSheet(f"background:{PINK};border-radius:2px;")
        page.addWidget(underline)

        for number, section in enumerate(self.sections(card), 1):
            border, fill = COLOURS.get(section.get("colour", "blue"), COLOURS["blue"])
            section_title = label(f"{number}.  {section['heading']}",
                                  f"font-size:15px;font-weight:bold;color:{border};")
            page.addWidget(section_title)
            coloured, inside = box(fill, border, 11, 1)
            for point in section["points"]:
                inside.addWidget(rich_label("•  " + point, f"font-size:13px;color:{INK};"))
            if section.get("formula"):
                formula_box, formula_layout = box("#FFFFFF", border, 9, 1)
                formula_layout.addWidget(MathFormula(section["formula"], border))
                inside.addWidget(formula_box)
            page.addWidget(coloured)

        # Yellow Remember heading and a purple content box, matching the reference.
        remember_title = label(
            "Remember",
            "font-size:14px;font-weight:bold;color:#1B1F3B;"
        )
        remember_title.setStyleSheet(
            f"color:{INK};"
            "font-size:14px;"
            "font-weight:bold;"
            "background:#FFE58F;"
            "border:1px solid #E6B800;"
            "border-radius:7px;"
            "padding:7px 18px;"
        )
        remember_title.setMaximumWidth(135)
        page.addWidget(remember_title)

        remember, remember_layout = box("#F4EFFF", "#8955FF", 11, 2)
        for point in card.get("remember", []):
            remember_layout.addWidget(
                rich_label("✓  " + point, f"font-size:13px;color:{INK};")
            )
        page.addWidget(remember)

        page.addStretch()
        layout.addWidget(scroll_area(paper, PAPER), 1)

        if status["memorized"]:
            message, colour = "Status: Memorized", "#6DAB88"
        elif status["revise"]:
            message, colour = "Status: Needs revision", "#D77F8A"
        else:
            message, colour = "Status: Not marked yet", MUTED
        layout.addWidget(label(message, f"font-size:12px;font-weight:bold;color:{colour};", Qt.AlignCenter))

        navigation = QHBoxLayout()
        previous = button("← Previous", MUTED, lambda: self.step(-1))
        next_card = button("Next →", MUTED, lambda: self.step(1))
        previous.setEnabled(self.index > 0)
        next_card.setEnabled(self.index < len(self.deck) - 1)
        navigation.addWidget(previous, 1)
        navigation.addWidget(next_card, 1)
        layout.addLayout(navigation)

        actions = QHBoxLayout()
        actions.addWidget(button("Need Revision", "#B95F6D", lambda: self.mark(True), PINK), 1)
        actions.addWidget(button("Memorized ✓", "#6DAB88", lambda: self.mark(False), MINT), 1)
        marked = status["bookmark"]
        actions.addWidget(button("★ Saved" if marked else "☆ Save", "#C5A64E", self.toggle_bookmark, YELLOW))
        layout.addLayout(actions)

    # ---------- Button actions ----------
    def step(self, direction):
        new_index = self.index + direction
        if self.viewing and 0 <= new_index < len(self.deck):
            self.index = new_index
            self.show_card()

    def mark(self, revise):
        """Change the status but keep the current card open."""
        status = self.status(self.deck[self.index])
        status["revise"] = revise
        status["memorized"] = not revise
        save_state(self.state)
        self.show_card()

    def toggle_bookmark(self):
        if self.viewing:
            status = self.status(self.deck[self.index])
            status["bookmark"] = not status["bookmark"]
            save_state(self.state)
            self.show_card()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = Window()
    window.show()
    sys.exit(app.exec())