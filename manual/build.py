"""Builds the manual from the same files the apps use, so that it cannot say something else.

    python manual/build.py          writes manual/index.html
    python manual/build.py --pdf    also writes manual/COYPU-manual.pdf, needs Chrome or Chromium

Values come from tokens/, rules from docs/ and logo/README.md, parts from web/parts.html, pictures from design/.
Only the order of the pages and short captions are written here.
"""
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
T = json.loads((ROOT / "tokens/coypu.tokens.json").read_text())
APPS = (("speed", "Speed", "Převýšení, rychlost a jízdní doba", "Cant, speed and running time", "Python, Qt", "Drawn, the first to convert"),
        ("feeder", "Feeder", "OpenStreetMap na osu koleje", "From OpenStreetMap to a track axis", "Python, Qt", "Logo and shared parts"),
        ("karto", "Karto", "Mapy jízdních dob", "Maps of running times", "Web", "Logo and shared parts"),
        ("builder", "Builder", "3D model, výkresy a IFC", "3D model, drawings and IFC", "Godot", "Drawn, desktop and VR"),
        ("cadastre", "Cadastre", "Dotčené pozemky a zábory", "Affected plots and land take", "Rust, web", "Drawn as a proposal"),
        ("designer", "Designer", "Železniční spodek", "Railway substructure", "Rust", "Logo and shared parts"),
        ("launcher", "Launcher", "Instalace, projekty a návody", "Installing, projects and guides", "Tauri, web", "Drawn as a proposal"))


# ---------------------------------------------------------------- text from the documents

def inline(text):
    keep = []

    def code(m):
        keep.append(f"<code>{html.escape(m[1])}</code>")
        return f"\0{len(keep) - 1}\0"
    text = html.escape(re.sub(r"`([^`]+)`", code, text), quote=False)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", to_page, text)
    text = re.sub(r'(?<![=\w])"([^"<>]*)"', "\u201c\\1\u201d", text)
    text = re.sub(r"(?<=\w)'(?=\w)", "\u2019", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*([^*\s][^*]*)\*(?!\*)", r"<i>\1</i>", text)
    return re.sub(r"\0(\d+)\0", lambda m: keep[int(m[1])], text)


def to_page(m):
    """A link to a file of this repository becomes a page of the manual, or only its name."""
    title = {"research.md": "Sources", "principles.md": "The signature", "language.md": "Language", "handoff.md": "Converting an app", "habits.md": "Habits to avoid",
             "History.png": "How COYPU got its look", "Logo.png": "Colours of the apps", "#properties-of-qt-widgets": "Setting up Qt",
             "#the-first-window": "The first window", "models.md": "Linked drawings and models"}.get(m[2].split("/")[-1])
    if not title:
        return m[1]
    return f'<a href="#p@{title}@">{"page @" + title + "@" if m[1].endswith(".md") or m[2].startswith("#properties") or m[2].endswith("Logo.png") else m[1]}</a>'


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def markdown(text, level=3):
    out, lines, i = [], text.strip().split("\n"), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif m := re.match(r"(#+) (.*)", line):
            out.append(f"<h{level}>{inline(m[2])}</h{level}>")
            i += 1
        elif line.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append(cells(lines[i]))
                i += 1
            head, body = block[0], block[2:]
            top = "<thead><tr>" + "".join(f'<th scope="col">{inline(c)}</th>' for c in head) + "</tr></thead>" if any(head) else ""
            out.append(f"<table>{top}<tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table>")
        elif m := re.match(r"(-|\d+\.) ", line):
            tag, items = "ul" if m[1] == "-" else "ol", []
            while i < len(lines) and re.match(r"(-|\d+\.) |  +\S", lines[i]):
                if n := re.match(r"(?:-|\d+\.) (.*)", lines[i]):
                    items.append(n[1])
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            items = [re.sub(r"^\[[ x]\] ", "", x) for x in items]
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
        elif line.startswith("```"):
            end = lines.index("```", i + 1)
            code = re.sub(r"(?<=\S) {2,}(?=#|//|<!--)", "   ", chr(10).join(lines[i + 1:end]))  # the letters are not equally wide, so a column of notes would be crooked
            out.append(f"<pre>{html.escape(code)}</pre>")
            i = end + 1
        else:
            words = []
            while i < len(lines) and lines[i].strip() and not re.match(r"#|\||```|- |\d+\. ", lines[i]):
                words.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(words))}</p>")
    return "".join(out)


def doc(path, heading=None, title=None, drop=()):
    """One section of a document. title=False leaves out its heading, a text replaces it."""
    text = (ROOT / path).read_text()
    if heading is None:
        body = re.split(r"^#+ .*$", text, flags=re.M)[1]
    else:
        m = re.search(rf"^(#+) {re.escape(heading)}[^\n]*\n(.*?)(?=^#+ |\Z)", text, flags=re.M | re.S)
        if not m:
            sys.exit(f"{path} has no section '{heading}'")
        body = m[2]
    for words in drop:
        if words not in body:
            sys.exit(f"{path}: '{words}' not found")
        body = "\n".join(x for x in body.split("\n") if words not in x)
    name = title if title is not None else heading
    return f'<section class="m-text">{f"<h2>{inline(name)}</h2>" if name else ""}{markdown(body)}</section>'


# ---------------------------------------------------------------- parts, logos, pictures

PARTS = (ROOT / "web/parts.html").read_text()
LAYOUT = re.search(r"/\* Only the layout of this page.*?\*/\n(.*?)</style>", PARTS, re.S)[1]


def part(name, bare=False):
    """bare leaves out the heading and the rule, for a page that already says both."""
    m = re.search(rf'<section class="part( wide)?"><h3 class="title">{re.escape(name)}</h3>.*?</section>', PARTS, re.S)
    if not m:
        sys.exit(f"web/parts.html has no part '{name}'")
    # a picture of the part, not a second working copy: nothing in it takes the focus or leads anywhere
    body = re.sub(r' tabindex="0"', "", m[0]).replace("<h3", "<h2").replace("</h3>", "</h2>").replace(' href="#"', "")
    if bare:
        body = re.sub(r"<h2.*?</h2>(<p.*?</p>)?", "", body, count=1).replace('class="part', 'class="m-bare part', 1)
    return f'<div class="m-specimen" inert>{body}</div>'


def logo(name, height, label=""):
    text = (ROOT / f"logo/{name}.svg").read_text()
    w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', text).groups())
    says = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return re.sub(r"<svg [^>]*>", f'<svg {says} width="{height * w / h:.1f}" height="{height}" viewBox="0 0 {w:g} {h:g}">', text, count=1).strip()


def icon(name, size=20):
    text = (ROOT / f"icons/{name}.svg").read_text()
    inner = re.sub(r"</?svg[^>]*>", "", text).strip()
    return f'<svg class="icon" aria-hidden="true" style="width: {size}px; height: {size}px" viewBox="0 0 24 24">{inner}</svg>'


def picture(name, text, marks=(), kind=""):
    dots = "".join(f'<i class="m-dot" style="left: {x / 14.4:.2f}%; top: {y / 8.6:.2f}%">{n}</i>' for n, (x, y) in enumerate(marks, 1))
    return f'<div class="m-picture {kind}"><img src="../design/{name}.png" alt="{html.escape(text)}">{dots}</div><p class="m-full">In full size: design/{name}.png</p>'


def crop(name, x, y, w, h, text_):
    """A detail of a picture in its real size, in the pixels of the interface."""
    return f'<div class="m-crop" style="width: {w}px; height: {h}px"><img src="../design/{name}.png" alt="{html.escape(text_)}" style="width: 1440px; margin: {-y}px 0 0 {-x}px"></div>'


def light(hex_):
    c = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def ratio(a, b):
    a, b = sorted((light(a), light(b)), reverse=True)
    return (a + .05) / (b + .05)


def side(theme):
    return "dark" if theme == "dark" else "light"


def variables(theme="light", accent="blue", series="calm"):
    s = side(theme)
    v = {re.sub(r"([A-Z])", lambda m: "-" + m[1].lower(), k): x for k, x in T["themes"][theme].items()}
    v |= T["accents"][accent][s]
    v |= {re.sub(r"([A-Z])", lambda m: "-" + m[1].lower(), k): x for k, x in T["status"][s].items()}
    v |= {f"series-{i}": x for i, x in enumerate(T["series"][series][s], 1)} | {"series-area": T["series"]["area"][series][s]}
    return ";".join(f"--{k}:{x}" for k, x in v.items()) + f";color-scheme:{s};background:var(--surface);color:var(--ink)"


# ---------------------------------------------------------------- pages

PAGES = []


def page(chapter, title, lead, *body, plain=False):
    PAGES.append((chapter, title, lead, "".join(body), plain))


def columns(*boxes, ratio_="1fr 1fr"):
    return f'<div class="m-columns" style="grid-template-columns: {ratio_}">' + "".join(f"<div>{b}</div>" for b in boxes) + "</div>"


def text(title, body):
    return f'<section class="m-text">{f"<h2>{title}</h2>" if title else ""}{body}</section>'


def table(head, rows, kind=""):
    return (f'<table class="{kind}"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table>")


def proportions():
    source = (ROOT / "logo/wide/coypu.svg").read_text()
    w = float(re.search(r'viewBox="0 0 ([\d.]+)', source)[1])
    inner = re.sub(r"</?svg[^>]*>", "", source).strip()
    pink = "#B0206E"
    rule = "".join(f'<path d="M-10 {y}L{w + 10:.0f} {y}"/>' for y in (16.4, 66, 74, 82)) + '<path d="M-6 16.4L-6 66"/>'
    words = "".join(f'<text x="{x}" y="{y}" text-anchor="{a}">{t}</text>' for x, y, a, t in
                    ((-12, 43.5, "end", "6"), (-12, 72.3, "end", "1"), (-12, 80.3, "end", "1"), (-24.8, -11.5, "start", "free space 3 on every side")))
    return (f'<svg role="img" aria-label="Wide logo with its proportions in units" width="100%" viewBox="-27 -19 {w + 54:.0f} 128">'
            f'<rect x="-24.8" y="-8.4" width="{w + 49.6:.1f}" height="115.2" fill="none" stroke="{pink}" stroke-width=".5" stroke-dasharray="3 2"/>{inner}'
            f'<g fill="none" stroke="{pink}" stroke-width=".5">{rule}</g><g font-size="6.4" fill="{pink}">{words}</g></svg>')


def swatch(colour, name, note=""):
    return f'<li><span style="background: {colour}"></span><b>{name}</b><small>{colour}{"<br>" + note if note else ""}</small></li>'


def disc(app):
    """The colour of an app, read from its logo."""
    return re.search(r'fill="(#\w{6})"', (ROOT / f"logo/icon/{app}.svg").read_text())[1]


def cover():
    names = "".join(f'<li><i style="background: {disc(k)}"></i><b>COYPU</b> {n}</li>' for k, n, *_ in APPS)
    strip = re.search(r'<svg class="strip drawing".*?</svg>', PARTS, re.S)[0]
    page("", "", "", f'''<div class="m-cover">{logo("wide/coypu", 258, "COYPU")}
<div><h1>Manual of the logo and the interface</h1><p>For the family of open-source railway engineering apps.</p></div>
<ul class="m-family">{names}</ul>
<div class="m-line" lang="cs">{strip}</div>
<p class="m-state">Version {T["version"]}. The text and the drawings are open source under the MIT License, the font under the SIL Open Font License.</p></div>''', plain=True)


def family():
    rows = [(logo("icon/" + k, 40), f"<b>COYPU {n}</b>", f'<span lang="cs">{cs}</span><br><span class="soft">{en}</span>', kit, state) for k, n, cs, en, kit, state in APPS]
    letters = "".join(f"<li><b>{a}</b>{b}</li>" for a, b in (("C", "Cant"), ("O", "Optimizer for"), ("Y", "Yielding"), ("P", "Potential and"), ("U", "Utilization")))
    page("The family", "One family, seven apps", "COYPU alone means the family. An app always has both words: COYPU Speed. The Czech line is the source, the English one its translation.",
         table(("", "App", "What it does", "Built in", "In this manual"), rows, "m-apps"),
         columns(text("What the letters mean", f'<ul class="m-letters">{letters}</ul><p>Coypu is English for nutria, <span lang="cs">nutrie</span> in Czech. The words behind the letters stay in English in every language. They stand in the About window of every app.</p>'),
                 doc("docs/principles.md", "Who it is for")))


def logo_pages():
    page("Logo", "The logo", "A coypu rises out of the rail. Blunt muzzle, long whiskers and orange teeth say which animal it is. The whiskers are drawn like tracks that leave a turnout.",
         f'<div class="m-figure">{proportions()}</div>',
         columns(doc("logo/README.md", "Proportions"), doc("logo/README.md", "Letters")),
         text("Two drawings, not one inverted", '<p>On light ground the head is dark and the muzzle light. On dark ground the head is light and a line marks the muzzle. A simple inversion would give a dark muzzle.</p>'
              f'<div class="m-heads">{logo("mark/head", 150, "Head on light ground")}{logo("mark/head-black", 150, "Head in black")}<span class="m-night">{logo("mark/head-on-dark", 150, "Head on dark ground")}</span>{logo("mark/badge-black", 132, "Badge in black")}</div>'))
    row = lambda folder, size: '<span class="row">' + "".join(logo(f"{folder}/{k}", size) for k, *_ in APPS) + "</span>"
    page("Logo", "Which logo where", "Colour tells the apps apart, so the name stands beside the badge. The files are in the folder logo.",
         f'''<div class="m-badges"><div>{row("icon", 72)}<p>Badge over 32 px</p></div><div>{row("icon-small", 32)}<p>32 px: larger eye, no nostrils, whiskers on one side</p></div>
<div>{row("icon-small", 24)}<p>24 px: the same drawing</p></div><div>{row("icon-16", 16)}<p>16 px: no whiskers</p></div>
<div>{row("icon-window", 28)}<p>In the header of a working window: no orange, because orange there means a warning</p></div><div><span class="m-night small">{row("icon-window-on-dark", 28)}</span><p>The same in a dark window</p></div></div>''',
         doc("logo/README.md", "Which file"), doc("logo/README.md", "Rules"))
    source = (ROOT / "logo/README.md").read_text()
    colours = {}
    for name, a, b in re.findall(r"\| (COYPU [^|]+) \| `(#\w{6})` \| (`#\w{6}`|the same) \|", source):
        colours[name.split("COYPU ")[-1].strip().lower()] = (a, a if b == "the same" else b.strip("`"))
    surface = T["themes"]["dark"]["surface"]
    rows = []
    for k, n, *_ in APPS:
        a, b = colours[k]
        rows.append((logo("icon/" + k, 36), f"COYPU {n}", f"<code>{a}</code>", f"{ratio(a, '#FFFFFF'):.1f}:1", f'<span class="m-night small">{logo("icon-window-on-dark/" + k, 28)}</span>',
                     f"<code>{b}</code>", f"{ratio(b, '#FFFFFF'):.1f}:1", f"{ratio(b, surface):.1f}:1"))
    page("Logo", "Colours of the apps", "Seven discs, the same white head. The dark column shows the icon of a window header, so its teeth are not orange. These colours belong to the icons. The interface has its own colours, and they do not change with the app.",
         table(("", "App", "Disc", "to white", "", "On dark", "to white", "to a dark window"), rows, "m-apps m-numbers"),
         text("", "<p>The head carries the shape, so white on the disc has at least 3:1 everywhere. The dark disc of Launcher is quieter against the window than the others. Its white head is what the eye finds there.</p>"),
         columns(doc("logo/README.md", "Do not"), text("About window", '<p>The large head, the name, what the app does, and COYPU spelled out letter by letter. Then version, licences and the link to the source. The same window in every app. A detailed illustration of the app may stand here and nowhere else.</p>')),
         f'<div class="m-about" lang="cs"><div class="m-bar">O aplikaci</div><div class="m-inside">{logo("mark/head", 150, "Hlava nutrie")}<div><h3><b>COYPU</b> Speed</h3><p>Převýšení, rychlost a jízdní doba</p>'
         '<ul class="m-letters" lang="en"><li><b>C</b>Cant</li><li><b>O</b>Optimizer for</li><li><b>Y</b>Yielding</li><li><b>P</b>Potential and</li><li><b>U</b>Utilization</li></ul>'
         '<p>Verze 0.4.0</p><p class="soft">Coypu je anglicky nutrie. Licence MIT, písmo IBM Plex Sans (<span style="white-space: nowrap">SIL OFL</span>).</p></div></div>'
         '<div class="m-buttons" inert><button type="button" class="button">Zdrojový kód</button><button type="button" class="button">Licence</button><button type="button" class="button">Zavřít</button></div></div>')


ROLES = (("ground", "Behind panels"), ("surface", "Panels, fields, sheet"), ("sunken", "Ribbon, head of a table, calculated value"), ("hover", "Under the pointer"), ("line", "Dividers, basic grid"),
         ("lineStrong", "Edges of controls"), ("gridMinor", "Fine grid, thin lines"), ("gridMajor", "Fine grid, main lines"), ("ink", "Text, axes, limits"), ("inkSoft", "Notes, units"), ("inkOff", "Not available"))


def chip(c):
    return f'<span class="m-chipline"><i style="background: {c}"></i><code>{c}</code></span>'


def colour_names():
    a, s = T["accents"]["blue"], T["status"]
    rows = [(k, use, a["light"][k], a["dark"][k]) for k, use in
            (("accent", "Links, edge of what is selected, finished steps, cursor"), ("fill", "Ground of the filled button"), ("soft", "Ground of what is selected, with normal text on it"))]
    rows.insert(2, ("onFill", "Text and icon on the filled button", T["onFill"], T["onFill"]))
    rows += [(k, use, s["light"][k], s["dark"][k]) for k, use in
             (("warning", "Sign and edge of a warning"), ("warningSoft", "Ground of a warning"), ("error", "Sign and edge of an error"), ("errorSoft", "Ground of an error"),
              ("ok", "Tick and edge of a success"), ("okSoft", "Ground of a success"))]
    return table(("Name", "Job", "Light, blue accent", "Dark, blue accent"), [(f"<b>{n}</b>", use, chip(x), chip(y)) for n, use, x, y in rows], "m-tight")


def chart_colours():
    rows = [(f'<span lang="cs">{cz}</span>, {name}', ground, *(chip(c) for c in T["series"][name][s]), chip(T["series"]["area"][name][s]))
            for name, cz in (("calm", "Klid"), ("colourful", "Barvy"), ("mono", "ČB")) for s, ground in (("light", "light"), ("dark", "dark"))]
    return table(("Palette", "Ground", "Series 1", "2", "3", "4", "Area"), rows, "m-tight")


def value_pages():
    page("Values", "The signature", "What makes two different windows look like one family. These points are the same in every app. The rest is free.",
         part("The alignment strip"), doc("docs/principles.md", "The signature: must be the same in every app", title="The same everywhere").replace(" See the logo manual.", "").replace(" Picture: <code>design/Logo.png</code>.", ""),
         doc("docs/principles.md", "Free: decided while converting", title="Free"))
    page("Values", "The strip in every app", "Railway drawings already have a sign of their own: the line of curvature. People recognise the family by something useful. The data is line 092, Neratovice – Kralupy.",
         picture("Signature", "The alignment strip in Speed, Builder, Karto, a study aid and on the website", kind="m-cut"))
    boxes = ""
    for name, cz in (("light", "Světlý"), ("paper", "Papír"), ("dark", "Tmavý"), ("contrast", "Kontrast")):
        t = T["themes"][name]
        boxes += (f'<div class="m-theme" style="{variables(name)}"><b lang="cs">{cz}</b><div class="row"><span class="value">845</span><span class="soft">m</span><a>Přejít na km 6,363</a></div>'
                  f'<div class="row" inert lang="cs"><span class="button main">Spočítat jízdu</span><span class="button">Vozidla…</span></div>'
                  f'<div class="row" lang="cs"><span class="m-tag m-warn">{sign("warning")}Ke kontrole</span><span class="m-tag m-bad">{sign("error")}Chyba</span></div>'
                  f'<small>text {ratio(t["ink"], t["surface"]):.1f}:1, grey text {ratio(t["inkSoft"], t["surface"]):.1f}:1</small></div>')
    rows = []
    for role, use in ROLES:
        rows.append((f"<b>{role}</b>", use, *(f'<span class="m-chipline"><i style="background: {T["themes"][n][role]}"></i><code>{T["themes"][n][role]}</code></span>' for n in ("light", "paper", "dark", "contrast"))))
    page("Values", "Four themes", "Light is the default. Paper is warmer and softer, dark serves 3D and night work, contrast is for hard light and weak eyes. Every colour has a name that says its job. These change with the theme, the rest is on the next page.",
         f'<div class="m-themes">{boxes}</div>', table(("Name", "Job", "Light", "Paper", "Dark", "Contrast"), rows),
         text("How it is kept", "<p>A script checks every pair in every theme and with every accent: text has at least 4.5:1, edges, icons and lines of charts 3:1. What is not available, <b>inkOff</b>, may be paler and has 3:1. Dividers and grids are left out, because they must stay behind the data.</p><p>The values are changed in one place, <code>tokens/coypu.tokens.json</code>. The files in <code>dist/</code> are made from it, and an app copies them from there. In CSS the names have dashes: <code>--line-strong</code>.</p>"))
    st = "".join(f'<div style="{variables(n)}" class="m-status">' + "".join(
        f'<p style="background: var(--{k}-soft); border-color: var(--{k})">{sign(k)}<b>{w}</b><small>{T["status"][side(n)][k]}</small></p>' for k, w in (("warning", "Zkontrolujte"), ("error", "Chyba"), ("ok", "Uloženo"))) + "</div>" for n in ("light", "dark"))
    ac = "".join(f'<li><span class="m-pair"><i style="background: {v["light"]["accent"]}"></i><i style="background: {v["dark"]["accent"]}"></i></span><b>{cz}</b><small>{v["light"]["accent"]}<br>{v["dark"]["accent"]}</small></li>'
                 for (k, v), cz in zip(T["accents"].items(), ("Modrý, výchozí", "Tyrkysový", "Fialový", "Grafitový")))
    page("Values", "Status, accent and chart colours", "The user chooses the accent and the chart colours. Nobody changes the colours of a status, so orange always means the same thing.",
         columns(text("Status", f'<div class="m-statuses" lang="cs">{st}</div><p>Always with a shape and with words: triangle for a warning, octagon for an error, tick for success. No chart uses orange or red.</p>'),
                 text("Accent", f'<ul class="m-swatches" lang="cs">{ac}</ul><p>The accent marks what is selected, what can be done and which steps are finished. The first value is for light grounds, the second for dark.</p>')),
         text("Names of these colours", colour_names()), text("Chart colours", chart_colours()), part("Chart colours", bare=True))
    page("Values", "Text, space and movement", "IBM Plex Sans in two weights. It has all Czech and German letters, digits of equal width, and I, l, 1 and O, 0 that cannot be confused.",
         columns(part("Text"), part("Space and size"), ratio_="1.35fr 1fr"),
         columns(text("Rules of text", "<ul><li>14 px in windows, 16 px for reading, 12 px at the very least. Everything scales to 200%.</li><li>Regular for text and labels, semi-bold for values, headings, the selected tab and the main button. No other weight.</li><li>Italics only for symbols of quantities, such as <i>R</i> and <i>D</i>.</li><li>Sentence case. No words in capitals, no added space between letters.</li><li>Lines of reading text up to 68 characters.</li></ul>"),
                 text("Movement", f'<p>Movement only shows what changed: {T["motionMs"]["fast"]} ms for a colour, {T["motionMs"]["max"]} ms at most for a position. With reduced motion set in the system there is none. Nothing blinks and nothing moves by itself.</p>')
                 + text("Other sizes", f'<p>Value in a panel {T["sizePx"]["value"]} px, icon {T["control"]["icon"]} px, sign {16} px. Corners of controls and panels {T["radius"]["control"]} px, of a window over the page {T["radius"]["floating"]} px.</p>')
                 + text("Sizes in VR", f'<p>Text {T["vr"]["textDeg"]}°, notes {T["vr"]["noteDeg"]:g}°, targets {T["vr"]["targetDeg"]}°. Reading panels stand at {T["vr"]["readM"]} m, panels in the room at {T["vr"]["roomM"]:g} m.</p>')))
    signs = "".join(f"<span>{sign(k, c)}<b>{k}</b>{w}</span>" for k, c, w in (("warning", "warning", "To be checked"), ("error", "error", "Did not work"), ("done", "accent", "Step finished"), ("ok", "ok", "Success"), ("accepted", "ink-soft", "Accepted with a reason"),
                                                                              ("outdated", "ink", "Out of date"), ("running", "accent", "Running"), ("waiting", "line-strong", "Waiting")))
    page("Values", "Icons", "56 icons on one grid. An icon stands beside its name. Alone it needs a tooltip and a spoken name.",
         part("Icons", bare=True), text("Signs of a state", f'<div class="m-signs" lang="en">{signs}</div>'), doc("docs/handoff.md", "Signs of a state", title=False), columns(doc("docs/handoff.md", "Icons", title="Using and adding icons"),
                                text("How they were tested", "<p>Every icon except save-as, which was added later, was shown without its name to a reader who did not know it. Those that could not be guessed were drawn again, among them overhead line, platform, turnout, signal, level crossing, scenario and guide.</p><p>The turnout shows the Czech indicator of a switch and its lever, the overhead line (catenary) a mast with its arm, the level crossing (crossing) the cross with two lights. In a country with other signs these may need another drawing. The platform and the turnout are the hardest to guess, so they are at least 20 px large and always have a name.</p>")))


def sign(kind, colour=None):
    text = (ROOT / f"icons/signs/{kind}.svg").read_text()
    inner = re.sub(r"</?svg[^>]*>", "", text).strip()
    return f'<svg class="sign" viewBox="0 0 16 16" aria-hidden="true" style="color: var(--{colour or kind})">{inner}</svg>'


def part_pages():
    where = (("Header", "Badge without orange at 28 px, name of the app as text, tabs, the open project, undo and the command field."), ("Ribbon", "One row. At most one filled button, the most common next step. An ellipsis means that a window opens."),
             ("Workflow", "The order of the work with the result of every step. The state has its own shape."), ("Column of names", "Name, symbol, unit and live value of every row, so that nothing lies over the data."),
             ("One cursor", "Map, curvature, cant, vertical alignment and speed show the same place. It has the accent colour and a handle at its top. Drag it in any row."), ("Fixed scale and limit", "Cant always has the scale from 0 to 160 mm. The limit, 150 mm, is a thin line named in the column on the left."),
             ("Element at the cursor", "Symbol, value, unit, and the limit beside the value. Arrows go to the element before and after."), ("What to check", "What is wrong, where, and a button that goes there."),
             ("What is in the sheet", "Rows can be switched off, the grid has three steps."), ("Status bar", "Saved or calculated, coordinates, standard, number of warnings."))
    legend = "".join(f"<li><b>{a}.</b> {b}</li>" for a, b in where)
    page("Parts", "A window and its places", "COYPU Speed in the light theme. The same places are used in every app that needs them. A small app has fewer of them, not smaller ones.",
         picture("Speed", "COYPU Speed, a running time calculated on line 092", ((640, 20), (1150, 75), (190, 130), (345, 235), (700, 300), (396, 372), (1330, 131), (1426, 424), (170, 490), (520, 848))),
         f'<ol class="m-legend">{legend}</ol>')
    page("Parts", "Commands", "Every command has a name in words. What is not available stays in its place and says why.",
         part("Tabs and ribbon"), columns(part("Buttons") + part("Command field"), part("On and off") + part("Menu, list and tooltip")))
    page("Parts", "Fields and numbers", "The most common work in all the apps is typing a number. It has to be obvious what can be typed, what was calculated and what is wrong.",
         columns(part("Numbers") + part("Value and limit"), part("Text, lists and files")),
         text("Three kinds of value that must not be confused", '<table><thead><tr><th scope="col">Look</th><th scope="col">Meaning</th></tr></thead><tbody><tr><td>White field with an edge</td><td>It can be typed</td></tr><tr><td>Grey ground without an edge, with the word “výpočet”</td><td>It was calculated and cannot be typed</td></tr>'
              '<tr><td>Dashed edge, a circular arrow and a thinner grey number</td><td>It was calculated, but something has changed since then</td></tr></tbody></table>'))
    page("Parts", "States and messages", "Done, successful, to be checked, accepted with a reason, out of date, running, failed and waiting are eight different things. Each has its own shape, see page @Icons@.",
         columns(part("Workflow") + part("Out of date and progress"), part("Messages") + part("More things to check")))
    page("Parts", "Tables and panels", "Names on the left, numbers on the right in digits of equal width, units in the head.",
         part("Table"), part("Panel and properties"))
    page("Parts", "Places, layers and lists", "The ways to move in an app without a ribbon, in a large model, and in a list of things to open.",
         part("Places and layers"), part("List with actions"))
    page("Parts", "Linked drawings and models", "For an app that takes objects from drawings and IFC models. What is counted, what decided it, and which file is missing. The example is the sample project of COYPU Cadastre 0.7.0.",
         part("Tree of sources"), doc("docs/models.md", "Tree of sources", title="How the tree works").replace('class="m-text"', 'class="m-text two"'))
    page("Parts", "Files and placement", "Where the files behind a source are, and where a model without coordinates belongs.",
         columns(part("External references"), part("Placement by two points")), doc("docs/models.md", "External references", title="States of a file", drop=("Every file behind",)))
    page("Parts", "Rules for layers", "How hundreds of layers get their meaning, and how a model finds its place.",
         part("Rules for layers"), doc("docs/models.md", "Rules for layers", title="How the rules work").replace('class="m-text"', 'class="m-text two"'), doc("docs/models.md", "Placement by two points", title="How the placement works"))
    page("Parts", "Findings", "What a check found in a large model, sorted so that the worst comes first.",
         part("List of findings"), doc("docs/models.md", "List of findings", title="How the list works").replace('class="m-text"', 'class="m-text two"'))
    page("Parts", "The sheet", "Curvature, cant and speed on one chainage, in COYPU Speed also the map and the vertical alignment. This is the view people should remember COYPU by.",
         part("The sheet", bare=True), doc("docs/principles.md", "Charts and the sheet", title="Rules for the sheet").replace('class="m-text"', 'class="m-text two"'))
    page("Parts", "Maps, changes and results", "People see a change before they make it, and they can check a result after it was calculated.",
         columns(part("Map"), part("Before and after")), columns(part("How it was calculated"), part("Head of a report")), doc("docs/principles.md", "Results that can be checked", title="Rules for results").replace('class="m-text"', 'class="m-text two"'))
    page("Parts", "Windows", "A window opens only when a decision or a form is needed. From a window only the choice of a file may open.",
         part("Windows for a decision"), part("Windows with a form or a fault"), columns(part("First start"), part("Nothing here yet"), ratio_="1fr 1fr"))
    page("Parts", "Keyboard and focus", "Everything can be done from the keyboard, and it is always visible where you are.",
         doc("docs/handoff.md", "Keyboard and focus", title=False))


def rule_pages():
    page("Rules", "Rules for screens", "A checklist. When a rule makes one screen worse, break it there and write down why.",
         doc("docs/principles.md", "Rules for screens", title=False).replace('class="m-text"', 'class="m-text two"'), doc("docs/principles.md", "Do not", title="Do not use"))
    page("Rules", "Habits to avoid", "Eighteen habits that make software look machine-made or harder to trust.", doc("docs/habits.md", "Habits to avoid", title=False))
    page("Rules", "Habits to keep", "Ten practices of good engineering, industrial and railway software, and what each means here.",
         doc("docs/habits.md", "Habits to keep", title=False), doc("docs/principles.md", "Customisation", title="What the user can set"))
    page("Rules", "Dark theme and long days", "People work in these apps for hours. Dark is an equal choice, not a special mode, and the meaning of colours does not change in it.",
         picture("SpeedDark", "COYPU Speed in the dark theme"), doc("docs/principles.md", "Long working days"))
    page("Rules", "Language", "Czech first, then English and German. Czech is the source text: write it, check it, then translate.",
         doc("docs/language.md", "Text", title=False).replace('class="m-text"', 'class="m-text two"'), part("Three languages"))
    page("Rules", "Numbers and units", "A number without a unit is not a result. The same number looks the same in every app.", doc("docs/language.md", "Numbers", title=False).replace('class="m-text"', 'class="m-text two"'))


def app_pages():
    page("Apps", "COYPU Speed", "The first app to convert. The screen is a proposal, shown with the settings of the look and with the calculation of cant deficiency open.",
         picture("SpeedOpen", "COYPU Speed with the panels Vzhled and Ověřit výpočet open"), doc("docs/apps/speed.md", "The screen").replace('class="m-text"', 'class="m-text two"'))
    page("Apps", "COYPU Speed, close up", "Details in their real size. Text is 14 px, labels 13 px, notes 12 px, nothing is smaller.",
         crop("Speed", 0, 0, 822, 42, "Header") + crop("Speed", 0, 43, 868, 64, "Ribbon"),
         f'<div class="m-crops">{crop("Speed", 0, 108, 206, 640, "Workflow and rows of the sheet")}{crop("Speed", 206, 108, 326, 640, "Names, units and live values beside the sheet")}{crop("Speed", 1177, 108, 263, 640, "Element, warning and summary")}</div>',
         f'<div class="m-crops"><p>The sign says the state of a step, the note its result. Below it the rows of the sheet and the grid.</p><p>Every row has its name, symbol, unit and live value here, so nothing lies over the data. The limit is a thin line with its value.</p><p>Symbol, value, unit, and the limit beside the value. The warning says what, where and why, and leads there.</p></div>')
    page("Apps", "See it before you change it", "Drag the radius or type 300+64. The old state is dashed, the new one solid, and nothing changes until it is confirmed.",
         picture("Working", "A curve before and after a change of its radius, the command field, unavailable commands and an outdated result"),
         text("What it shows", "<ul><li>The number, the curve and the consequences change together: speed, cant deficiency, shift of the axis, land.</li><li>Nothing is hidden: a command that cannot be used yet says what is missing.</li><li>The old running time stays on the screen, but it says that it is out of date, and it cannot be exported.</li></ul>"))
    page("Apps", "COYPU Speed, what changes", "What the app does today, what it will do, and how the names in its code map to the shared values. The names on the right are explained on pages @Four themes@ and @Status, accent and chart colours@.",
         doc("docs/apps/speed.md", "What changes"), doc("docs/apps/speed.md", "Where to start", title="Where to start in the code"))
    page("Apps", "COYPU Builder", "Layers left, properties right, timeline below. The app is very large, so it is converted in stages. The screen is a proposal.",
         picture("Builder", "COYPU Builder with a platform in a curve"), doc("docs/apps/builder.md", "Stages"), doc("docs/apps/builder.md", "Keep"))
    page("Apps", "COYPU Builder in VR", "The same panels, larger and always dark. Judge the sizes in the headset, not on a monitor.",
         picture("BuilderVR", "Panel of COYPU Builder in VR"), doc("docs/apps/builder.md", "VR", title=False))
    page("Apps", "COYPU Launcher", "One of two proposals for the first screen. Which one is built is decided in the project of the Launcher.",
         picture("Launcher", "COYPU Launcher"), doc("docs/apps/launcher.md", title="Rules", drop=("Picture:",)).replace('class="m-text"', 'class="m-text two"'))
    page("Apps", "COYPU Cadastre", "The arrangement approved for the main screen, with the sources, rules and findings of version 0.7.0. The screen is a proposal.",
         picture("Cadastre", "COYPU Cadastre with the tree of sources under the map"), doc("docs/apps/cadastre.md", "The screen").replace('class="m-text"', 'class="m-text two"'))
    page("Apps", "COYPU Cadastre, what changes", "What stays as it is, and what version 0.7.0 does today.",
         doc("docs/apps/cadastre.md", "What to change in 0.7.0", title="What changes"), doc("docs/apps/cadastre.md", "Keep"))
    names = "".join(f"<span>{logo('name/' + k, 44, 'COYPU ' + k.title())}</span>" for k in ("feeder", "karto", "designer"))
    words = re.split(r"yet\..*?\n", (ROOT / "docs/apps/other.md").read_text(), maxsplit=1)[1]
    page("Apps", "Feeder, Karto and Designer", "No screens are drawn for these yet. The rules, values, parts and logos already apply.",
         f'<div class="m-names wide">{names}</div>', text("", markdown(words)))


def handoff_pages():
    page("Implementation", "Converting an app", "One series of pull requests for each app. Order: COYPU Speed, Feeder, which shares its theme, Launcher, Karto, Builder in stages, then Cadastre. Designer starts with the system from its first window.",
         doc("docs/handoff.md", "Order of work"), doc("docs/handoff.md", "Done means"))
    page("Implementation", "Files for each toolkit", "Where the shared theme for your app is, how Rust uses it, and what was tested.",
         doc("docs/handoff.md", "Files by toolkit", title=False), doc("docs/handoff.md", "Setting up Rust"), doc("docs/handoff.md", "Tested so far"))
    page("Implementation", "The first window", "An app opens in a window that fits the screen, also on a small laptop with larger text.",
         doc("docs/handoff.md", "The first window", title=False))
    page("Implementation", "The same parts in Qt", "Real Qt widgets with the shared theme, to compare with pages @Commands@, @Fields and numbers@ and @States and messages@. A native menu or list may differ a little. What can be typed, what is a warning and what is out of date may not.",
         picture("Qt", "All parts as Qt widgets in the light theme"))
    page("Implementation", "Setting up Qt", "Copy the files, set the theme once, then choose the look of each widget by a property.",
         doc("docs/handoff.md", "Setting up Qt", title=False), doc("docs/handoff.md", "Properties of Qt widgets", title="Properties of widgets"))
    page("Implementation", "Setting up the web", "Two style sheets, three attributes for the choice of the user, and a class for each part.",
         doc("docs/handoff.md", "Setting up the web", title=False), doc("docs/handoff.md", "Classes of web parts", title="Classes of parts"))
    page("Implementation", "Setting up Godot", "The theme is one function. The picture shows real controls of Godot 4.4.",
         picture("Godot", "Buttons, fields, messages and layers as controls of Godot"), doc("docs/handoff.md", "Setting up Godot", title=False))
    page("Implementation", "The repository", "Everything in this manual comes from these folders. Change it there, then build the manual again.",
         doc("README.md", title=False, drop=("The shared look", "COYPU is the name", "Everything in one", "Each app is")), text("", "<p>What is not done yet stands in <code>BACKLOG.md</code>.</p>"))
    page("Implementation", "Sources", "How far each source was read is stated, because it matters. “Summary” means that only a summary or an abstract was read, not the whole text.",
         doc("docs/research.md", "Long sessions and reading"), doc("docs/research.md", "Text in VR"), doc("docs/research.md", "Engineering interfaces"),
         doc("docs/research.md", "Habits that make software", title="Habits that make software look machine-made"), doc("docs/research.md", "Worth reading in full"))
    source = (ROOT / "design/History.html").read_text()
    body = re.search(r"<body>(.*?)</body>", source, re.S)[1]
    style = re.search(r"<style>(.*?)</style>", source, re.S)[1]
    style = "\n".join(x for x in style.split("\n") if x.startswith((".r[data-theme=\"light\"]{", ".r{", ".r *", ".r a", ".r ul")))
    page("History", "", "", f'<div class="m-history">{body}</div>', plain=True)
    return style


WHO = (("You want the idea", ("The signature", "A window and its places", "Rules for screens")), ("You need a logo", ("Which logo where", "Colours of the apps")),
       ("You design a screen", ("Commands", "Fields and numbers", "States and messages", "Windows", "Rules for screens", "Language")),
       ("You write the code", ("Converting an app", "Files for each toolkit", "Keyboard and focus")), ("You check calculations", ("The sheet", "Maps, changes and results", "Numbers and units")))
WORDS = (("Spočítat jízdu", "calculate a run"), ("Převýšení", "cant"), ("Nedostatek", "cant deficiency"), ("Dovolená rychlost", "permitted speed"), ("Staničení", "chainage"), ("Oblouk vpravo", "curve to the right"),
         ("Přechodnice", "transition curve"), ("Ke kontrole", "to be checked"), ("Neaktuální", "out of date"), ("Ověřit výpočet", "check the calculation"), ("Použít změnu", "apply the change"), ("Zrušit", "cancel"))


def assemble():
    cover()
    page("", "Contents", "", "", plain=False)
    family()
    logo_pages()
    value_pages()
    part_pages()
    rule_pages()
    app_pages()
    history_style = handoff_pages()
    number = {title: i for i, (_, title, *_) in enumerate(PAGES, 1)}
    number["How COYPU got its look"] = len(PAGES)
    groups = {}
    for i, (chapter, title, *_) in enumerate(PAGES, 1):
        if chapter:
            groups.setdefault(chapter, []).append((title or "How COYPU got its look", i))
    lists = "".join(f'<section><h2>{c}</h2><ol>' + "".join(f'<li><a href="#p{n}"><span>{t}</span><b>{n}</b></a></li>' for t, n in items) + "</ol></section>" for c, items in groups.items())
    start = table(("If", "Read first"), [(f"<b>{a}</b>", " · ".join(f'<a href="#p{number[x]}">{x}, {number[x]}</a>' for x in b)) for a, b in WHO])
    PAGES[1] = ("", "Contents", "The manual shows how COYPU looks, how it behaves and why. It is made for everybody who designs, converts or checks one of the apps.",
                '<div class="m-start">' + text("Where to start", start) + "</div>" + f'<div class="m-contents">{lists}</div>' + text("Words in the pictures",
                "<p>The screens are in Czech, the source language. More terms are on page @Language@, pictures in full size in <code>design/</code>.</p>"
                + '<ul class="m-words">' + "".join(f'<li><b lang="cs">{a}</b>{b}</li>' for a, b in WORDS) + "</ul>"), False)
    out = []
    for i, (chapter, title, lead, body, plain) in enumerate(PAGES, 1):
        lead = f'<p class="m-lead">{inline(lead)}</p>' if lead else ""
        head = "" if plain else f'<header><p class="m-where">{chapter or "COYPU manual"}</p><h1>{title}</h1>{lead}</header>'
        foot = "" if i == 1 else f'<footer><span>COYPU manual {T["version"]}</span><span>{i}</span></footer>'
        out.append(f'<article class="page{" plain" if plain else ""}" id="p{i}">{head}<div class="m-body">{body}</div>{foot}</article>')
    everything = re.sub(r"@([^@<>]{4,40})@", lambda m: str(number[m[1]]), "\n".join(out))
    # a number and its unit stay on one line
    unit = r"(\d) (?=(?:px|pt|ms|min|mm|m|km|km/h|s|‰)(?![\w]))"
    everything = re.sub(r">[^<>]+<", lambda m: re.sub(unit, "\\1\u00a0", m[0]), everything)
    return everything, history_style


STYLE = (HERE / "manual.css").read_text()


def write():
    pages, history = assemble()
    fonts = "".join(f'@font-face {{ font-family: "IBM Plex Sans"; font-weight: {w}; font-style: {s}; src: url("../fonts/IBMPlexSans-{f}.ttf"); }}\n'
                    for w, s, f in ((400, "normal", "Regular"), (600, "normal", "SemiBold"), (400, "italic", "Italic")))
    text_ = f'''<!doctype html>
<html lang="en" data-theme="light" data-accent="blue" data-series="calm">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>COYPU, manual of the logo and the interface</title>
<!-- Generated by manual/build.py. Do not edit. -->
<link rel="stylesheet" href="../dist/coypu.css">
<link rel="stylesheet" href="../web/parts.css">
<style>
{fonts}{LAYOUT}{history}
{STYLE}</style>
</head>
<body class="coypu book">
{pages}
</body>
</html>
'''
    (HERE / "index.html").write_text(text_)
    print(f"ok   manual/index.html, {len(PAGES)} pages")


def pdf():
    chrome = next((p for p in map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome")) if p), None)
    if not chrome:
        sys.exit("Chrome or Chromium was not found. Open manual/index.html and print it to PDF: A4, no margins, with backgrounds.")
    subprocess.run([chrome, "--headless", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={HERE / 'COYPU-manual.pdf'}", (HERE / "index.html").as_uri()],
                   check=True, stderr=subprocess.DEVNULL, timeout=300)
    print("ok   manual/COYPU-manual.pdf")


if __name__ == "__main__":
    write()
    if "--pdf" in sys.argv:
        pdf()
