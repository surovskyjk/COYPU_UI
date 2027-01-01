"""All parts of the interface on real Qt widgets, in the same order as web/parts.html.

    python examples/qt_parts.py [light|paper|dark|contrast] [blue|teal|violet|graphite] [picture.png]
"""
import ast
import math
import operator
import sys
from pathlib import Path

from PySide6.QtCore import QByteArray, QPoint, QRect, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QFontDatabase, QIcon, QImage, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QComboBox, QFormLayout, QFrame, QGridLayout, QHBoxLayout, QHeaderView,
                               QLabel, QLineEdit, QMenu, QProgressBar, QPushButton, QRadioButton, QScrollArea, QSlider, QSpinBox,
                               QTableWidget, QTableWidgetItem, QTabBar, QToolBar, QToolButton, QTreeWidget, QTreeWidgetItem, QVBoxLayout,
                               QWidget)

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "dist"), str(ROOT / "icons")]
from build import SIGNS, sign, svg  # noqa: E402
from coypu_tokens import palette, style_sheet, tokens  # noqa: E402

RIGHT = Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
SIGN_COLOURS = {"accepted": "inkSoft", "outdated": "ink", "done": "accent", "running": "accent", "waiting": "lineStrong"}  # the others have a colour of their own name
STEPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def calculate(text):
    """300+64 or 900/2, with a comma or a point. Raises ValueError for anything else. Never use eval() for this."""
    text = text.replace("\u202f", "").replace("\xa0", "").replace(" ", "").replace(",", ".").replace("\u2212", "-")

    def value(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -value(node.operand)
        if isinstance(node, ast.BinOp) and type(node.op) in STEPS:
            return STEPS[type(node.op)](value(node.left), value(node.right))
        raise ValueError(text)
    try:
        if len(text) > 60:
            raise ValueError(text)
        result = value(ast.parse(text, mode="eval").body)
        if not math.isfinite(result):
            raise ValueError(text)
        return result
    except (SyntaxError, ZeroDivisionError, OverflowError) as fault:
        raise ValueError(text) from fault


def mark(widget, **properties):
    for name, value in properties.items():
        widget.setProperty(name, value)
    return widget


def strong(text):
    """Semi-bold; <b> would ask for bold, which the family does not use."""
    return f'<span style="font-weight: 600">{text}</span>'


def draw(source, size):
    scale = 2
    picture = QImage(size * scale, size * scale, QImage.Format.Format_ARGB32_Premultiplied)
    picture.fill(0)
    painter = QPainter(picture)
    QSvgRenderer(QByteArray(source.encode())).render(painter)
    painter.end()
    result = QPixmap.fromImage(picture)
    result.setDevicePixelRatio(scale)
    return result


class LimitBar(QWidget):
    """A value beside its limit. The scale goes to 200, the limit is a line."""

    def __init__(self, t, value, limit, scale=200):
        super().__init__()
        self.t, self.value, self.limit, self.scale = t, value, limit, scale
        self.setFixedHeight(14)

    def paintEvent(self, _event):
        painter = QPainter(self)
        width = self.width() / self.scale
        painter.fillRect(QRectF(0, 3, self.width(), 8), QColor(self.t["hover"]))
        painter.fillRect(QRectF(0, 3, self.value * width, 8), QColor(self.t["warning" if self.value > self.limit else "inkSoft"]))
        painter.fillRect(QRectF(self.limit * width - 1, 0, 2, 14), QColor(self.t["ink"]))
        painter.end()


class Parts:
    def __init__(self, t):
        self.t = t

    @staticmethod
    def steady(picture):
        """Qt tints the icon of a selected line. A sign must keep its colour."""
        icon = QIcon()
        for mode in (QIcon.Mode.Normal, QIcon.Mode.Selected, QIcon.Mode.Active):
            icon.addPixmap(picture, mode)
        return icon

    def icon(self, name, colour="ink"):
        return self.steady(draw(svg(name, self.t[colour]), 20))

    def sign(self, name):
        label = QLabel()
        label.setPixmap(draw(sign(name, self.t[SIGN_COLOURS.get(name, name)]), 16))
        return label

    def button(self, text, icon=None, enabled=True, **properties):
        b = mark(QPushButton(text), **properties)
        if icon:
            b.setIcon(self.icon(icon, "onFill" if properties.get("primary") else "ink"))
            b.setIconSize(QSize(20, 20))
        b.setEnabled(enabled)
        return b

    def tool(self, text, icon, on=None, enabled=True, **properties):
        b = mark(QToolButton(text=text), ribbon=True, **properties)
        b.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        b.setIcon(self.icon(icon, "onFill" if properties.get("primary") else "ink" if enabled else "inkOff"))
        b.setIconSize(QSize(20, 20))
        b.setEnabled(enabled)
        if on is not None:
            b.setCheckable(True)
            b.setChecked(on)
        return b

    def message(self, kind, title, text, action=None):
        frame = mark(QFrame(), message=kind)
        line = QHBoxLayout(frame)
        line.setContentsMargins(12, 9, 12, 9)
        if kind in SIGNS:
            line.addWidget(self.sign(kind), 0, Qt.AlignmentFlag.AlignTop)
        head = f'<span style="color: {self.t["inkSoft"]}">{title}</span>' if kind == "outdated" else strong(title)
        words = f"{head}<br>{text}"
        if action and kind != "outdated":
            words += f'<br><a href="#" style="color:{self.t["accent"]}">{action}</a>'
        line.addWidget(QLabel(words), 1)
        if action and kind == "outdated":
            line.addWidget(self.button(action), 0, Qt.AlignmentFlag.AlignVCenter)
        return frame


def column_of(*widgets, gap=4):
    box = QWidget()
    column = QVBoxLayout(box)
    column.setContentsMargins(0, 0, 0, 0)
    column.setSpacing(gap)
    for w in widgets:
        column.addWidget(w)
    return box


def row(*widgets, right=False, joined=False):
    box = QWidget()
    line = QHBoxLayout(box)
    line.setContentsMargins(0, 0, 0, 0)
    if joined:
        line.setSpacing(0)
    if right:
        line.addStretch()
    for w in widgets:
        line.addWidget(w)
    if not right:
        line.addStretch()
    return box


def section(title, *widgets):
    box = QWidget()
    column = QVBoxLayout(box)
    column.setContentsMargins(0, 0, 0, 0)
    column.setSpacing(10)
    column.addWidget(mark(QLabel(title), role="title"))
    for w in widgets:
        column.addWidget(w)
    column.addStretch()
    return box


def fit_first_window(window, width, height):
    """Opens a window in the size that the app asks for, or smaller where the screen has less room. Call it before show()."""
    window.winId()  # the system makes the window, so its title bar and edges are known before it is shown
    frame = window.windowHandle().frameMargins()
    room = window.screen().availableGeometry().marginsRemoved(frame)  # without the taskbar and without the frame
    room.adjust(0, 0, -2, -2)  # at 125 % Windows rounds the edges and the window would end 1 to 2 px under the taskbar
    size = QSize(width, height).boundedTo(room.size())
    window.setMinimumSize(window.minimumSize().boundedTo(size))
    window.resize(size)
    corner = room.center() - QRect(QPoint(0, 0), size).center()
    window.move(corner - QPoint(frame.left(), frame.top()))  # move() counts with the frame


def window(t):
    p = Parts(t)
    page = QWidget(objectName="page")
    page.setStyleSheet(f"#page {{ background: {t['surface']}; }}")
    grid = QGridLayout(page)
    grid.setContentsMargins(32, 22, 32, 24)
    grid.setHorizontalSpacing(48)
    grid.setVerticalSpacing(24)
    grid.setColumnStretch(0, 1)
    grid.setColumnStretch(1, 1)

    tabs = QTabBar(expanding=False)
    for name in ("Projekt", "Geometrie", "Simulace", "Dávka", "Zobrazení"):
        tabs.addTab(name)
    tabs.setCurrentIndex(2)
    ribbon = QToolBar()
    for tool in (p.tool("Spočítat jízdu", "calculate", primary=True), p.tool("Vozidla…", "vehicle"), p.tool("Zastávky…", "stop"),
                 p.tool("Opačný směr", "direction", on=True), p.tool("Report…", "report", enabled=False),
                 p.tool("Export…", "export", enabled=False)):
        ribbon.addWidget(tool)
    head = QWidget()
    lines = QVBoxLayout(head)
    lines.setContentsMargins(0, 0, 0, 0)
    lines.setSpacing(0)
    lines.addWidget(tabs)
    lines.addWidget(ribbon)
    grid.addWidget(section("Karty a pás příkazů", head), 0, 0, 1, 2)

    focused = p.button("Klávesnicí")
    grid.addWidget(section("Tlačítka", row(p.button("Spočítat jízdu", "calculate", primary=True), p.button("Vozidla…"), focused,
                                           p.button("Exportovat", enabled=False))), 1, 0)

    profile = QButtonGroup(page)
    segments = []
    for name in ("V100", "V130", "V150"):
        b = mark(QPushButton(name, checkable=True, checked=name == "V150"), segment={"V100": "first", "V150": "last"}.get(name, "middle"))
        profile.addButton(b)
        segments.append(b)
    off = QCheckBox("Sklon", checked=True)
    off.setEnabled(False)
    grid.addWidget(section("Zapnuto a vypnuto", row(*segments, joined=True), row(QCheckBox("Rychlost", checked=True), QCheckBox("Převýšení"), off),
                           row(QRadioButton("Celá trať", checked=True), QRadioButton("Jen výběr"))), 1, 1)

    form_box = QWidget()
    form = QFormLayout(form_box)
    form.setContentsMargins(0, 0, 0, 0)
    form.setVerticalSpacing(8)

    def field(text, unit, state=None, hint=None):
        edit = mark(QLineEdit(text), number=True, **({"state": state} if state else {}))
        edit.setFixedWidth(104)
        edit.setAlignment(RIGHT)
        parts = [edit, mark(QLabel(unit), role="note")]
        note = QLabel(hint or "")
        parts += ([p.sign(state)] if state else []) + [note]

        def leave():
            if any(c in edit.text().lstrip("-\u2212") for c in "+-\u2212*/"):
                try:
                    note.setText(f"= {calculate(edit.text()):g} {unit}".replace(".", ","))
                except ValueError:
                    note.setText("Zadejte číslo nebo součet, třeba 300+64.")
        edit.editingFinished.connect(leave)
        leave()
        return row(*parts)
    form.addRow("Poloměr <i>R</i>", field("300+64", "m"))
    form.addRow("Převýšení <i>D</i>", field("164", "mm", "warning", "Nad 150 mm. Zapíše se do reportu."))
    form.addRow("Délka <i>L</i>", field("−50", "m", "error", "Zadejte kladnou délku."))
    deficiency = mark(QLineEdit("134", readOnly=True), number=True)
    deficiency.setFixedWidth(104)
    deficiency.setAlignment(RIGHT)
    form.addRow("Nedostatek <i>I</i>", row(deficiency, mark(QLabel("z 150 mm"), role="note"), mark(QLabel("výpočet"), role="note")))
    old = field("134", "z 150 mm", "outdated", "Neaktuální, změnil se R.")
    old.findChild(QLineEdit).setReadOnly(True)
    form.addRow("Nedostatek <i>I</i>", old)
    speed = QSpinBox(minimum=0, maximum=200, value=110)
    speed.setFixedWidth(104)
    speed.setAlignment(RIGHT)
    form.addRow("Rychlost <i>V</i>", row(speed, mark(QLabel("km/h"), role="note")))
    vehicle = QComboBox()
    vehicle.addItems(["MJ 650 (ČD 840)", "Lokomotiva a 5 vozů"])
    form.addRow("Vozidlo", vehicle)
    search = QLineEdit(placeholderText="řada nebo název")
    form.addRow("Hledat", search)
    slider = QSlider(Qt.Orientation.Horizontal, minimum=300, maximum=600, value=420)
    radius = QSpinBox(minimum=300, maximum=600, value=420)
    radius.setFixedWidth(72)
    radius.setAlignment(RIGHT)
    slider.valueChanged.connect(radius.setValue)
    radius.valueChanged.connect(slider.setValue)
    pair = QWidget()
    line = QHBoxLayout(pair)
    line.setContentsMargins(0, 0, 0, 0)
    for w in (slider, radius, mark(QLabel("m"), role="note")):
        line.addWidget(w)
    form.addRow("Poloměr", pair)
    grid.addWidget(section("Pole v panelu vlastností", form_box), 2, 0)

    grid.addWidget(section("Zprávy", p.message("warning", "Zkontrolujte prvek 19, km 6,363", "V150 klesá ze 120 na 45 km/h v délce 10 m.", "Přejít na km 6,363"),
                           p.message("error", "Projekt se neuložil", "Disk D: je plný. Vaše změny jsou zatím jen v paměti.", "Uložit jinam…"),
                           p.message("ok", "Report je uložen", "trat-092-report.pdf"),
                           p.message("outdated", "Jízdní doba 19:19 min:s", "Neaktuální. Po výpočtu se změnil prvek 15.", "Spočítat znovu")), 2, 1)

    table = QTableWidget(5, 5)
    table.verticalHeader().hide()
    table.setShowGrid(False)
    table.setHorizontalHeaderLabels(["Prvek", "Od [km]", "R [m]", "D [mm]", "Stav"])
    for r, line in enumerate((("14, přechodnice", "3,471", "–", "0 až 100", ""), ("15, oblouk vlevo", "3,521", "364", "100", ""),
                              ("16, přechodnice", "3,752", "–", "100 až 0", ""), ("17, přímá", "3,802", "∞", "0", ""),
                              ("19, oblouk vpravo", "6,363", "314", "0", "Ke kontrole"))):
        for c, text in enumerate(line):
            item = QTableWidgetItem(text)
            if 0 < c < 4:
                item.setTextAlignment(RIGHT)
            if c == 4 and text:
                item.setIcon(p.steady(p.sign("warning").pixmap()))
            table.setItem(r, c, item)
    for c in (1, 2, 3):
        table.horizontalHeaderItem(c).setTextAlignment(RIGHT)
    table.horizontalHeaderItem(0).setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
    table.horizontalHeaderItem(4).setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
    table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
    table.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    table.resizeColumnsToContents()
    table.horizontalHeader().setStretchLastSection(True)
    table.selectRow(1)
    table.setFixedHeight(188)
    grid.addWidget(section("Tabulka", table), 3, 0)

    tree = QTreeWidget(headerHidden=True, columnCount=2)
    tree.setIndentation(28)
    tree.header().setStretchLastSection(False)
    tree.header().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
    tree.header().setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
    tree.header().resizeSection(1, 36)
    for name, children in (("Koleje", ("Kolej 1", "Kolej 2, návrh")), ("Stavby", ("Nástupiště 1", "Názvy budov"))):
        parent = QTreeWidgetItem(tree, [name])
        for child in children:
            item = QTreeWidgetItem(parent, [child])
            if child == "Nástupiště 1":
                item.setIcon(1, p.steady(p.sign("warning").pixmap()))
                item.setToolTip(1, "Ke kontrole")
            if child == "Názvy budov":
                item.setIcon(1, p.icon("hide", "inkSoft"))
                item.setToolTip(1, "Skrytá vrstva")
                item.setForeground(0, QColor(t["inkSoft"]))
    tree.expandAll()
    tree.setCurrentItem(tree.topLevelItem(1).child(0))
    tree.setFixedHeight(188)
    tree.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    grid.addWidget(section("Vrstvy", tree), 3, 1)

    menu = QMenu(page)
    menu.addAction(p.icon("edit"), "Upravit prvek…\tEnter")
    menu.addAction(p.icon("copy"), "Kopírovat hodnoty\tCtrl+C")
    menu.addSeparator()
    menu.addAction(p.icon("delete", "inkSoft"), "Smazat prvek, používá ho jízda Os\tDel").setEnabled(False)
    menu.setWindowFlags(Qt.WindowType.Widget)
    menu.setActiveAction(menu.actions()[0])
    grid.addWidget(section("Nabídka", row(menu)), 4, 0)

    progress = QProgressBar(value=35, textVisible=False)
    progress.setMinimumWidth(200)
    decision = mark(QFrame(), message="news")
    column = QVBoxLayout(decision)
    column.addWidget(QLabel(strong("Uložit změny?") + "<br>Od posledního uložení jste změnili 3 prvky."))
    column.addWidget(row(p.button("Uložit", primary=True), p.button("Neukládat"), p.button("Zrušit"), right=True))
    grid.addWidget(section("Průběh a rozhodnutí", row(QLabel("Počítám jízdu, prvek 23 z 65"), progress), decision), 4, 1)

    def limited(name, symbol, value, limit=150):
        head = QHBoxLayout()
        if value > limit:
            head.addWidget(p.sign("warning"))
        head.addWidget(QLabel(name))
        head.addStretch()
        for w in (QLabel(f"<i>{symbol}</i>"), mark(QLabel(str(value)), role="value"), mark(QLabel(f"z {limit} mm"), role="note")):
            head.addWidget(w)
        box = QWidget()
        lines = QVBoxLayout(box)
        lines.setContentsMargins(0, 0, 0, 0)
        lines.setSpacing(3)
        lines.addLayout(head)
        lines.addWidget(LimitBar(t, value, limit))
        return box
    check = mark(QFrame(), message="news")
    lines = QVBoxLayout(check)
    lines.addWidget(QLabel(strong("Nedostatek převýšení, prvek 23")))
    lines.addWidget(QLabel("<i>I</i> = 11,8 · <i>V</i>² / <i>R</i> − <i>D</i>"))
    lines.addWidget(QLabel("11,8 · 110² / 845 − 64 = 104,97, po zaokrouhlení " + strong("105 mm")))
    lines.addWidget(mark(QLabel("Zaokrouhluje se až výsledek, na celé mm."), role="note"))
    grid.addWidget(section("Hodnota a mez, ověření výpočtu", limited("Nedostatek", "I", 134), limited("Převýšení", "D", 164), check), 5, 0)

    form_window = mark(QFrame(), message="news")
    lines = QVBoxLayout(form_window)
    lines.addWidget(QLabel(strong("Přidat vozidlo")))
    lines.addWidget(column_of(QLabel("Název"), QLineEdit("MJ 650 (ČD 840)")))
    lines.addWidget(column_of(QLabel("Hmotnost <i>m</i>"), field("0", "t", "error", "Zadejte hmotnost nad 0.")))
    lines.addWidget(row(p.button("Přidat vozidlo", enabled=False), p.button("Zrušit"), right=True))
    grid.addWidget(section("Okno s formulářem, popisky nad poli", form_window), 5, 1)

    area = QScrollArea(widgetResizable=True)
    area.setFrameShape(QFrame.Shape.NoFrame)
    area.setWidget(page)
    area.resize(1180, 1478)
    area.setWindowTitle("COYPU, části rozhraní")
    menu.show()
    focused.setFocus()
    return area


if __name__ == "__main__":
    app = QApplication(sys.argv[:1])
    app.setStyle("Fusion")
    for font in (ROOT / "fonts").glob("*.ttf"):
        QFontDatabase.addApplicationFont(str(font))
    t = tokens(*(sys.argv[1:3] or ["light"]))
    app.setPalette(palette(t))
    app.setStyleSheet(style_sheet(t))
    w = window(t)
    if len(sys.argv) <= 3:  # a picture keeps its full size
        fit_first_window(w, w.width(), w.height())
    w.show()
    if len(sys.argv) > 3:
        app.processEvents()
        w.grab().save(sys.argv[3])
    else:
        sys.exit(app.exec())
