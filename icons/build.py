#!/usr/bin/env python3
"""Writes the shared line icons and the signs of a state as SVG. Standard library only.

    python icons/build.py                       in the colour of the text around them (web)
    python icons/build.py "#FFFFFF" my/folder   in one colour into another folder (Godot, or any app that does not know currentColor)

Icons: grid 24 px, stroke 1.75 px, round ends. Signs, in the folder signs: grid 16 px, one colour.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ICONS = {
    # what the app does
    "calculate": '<circle cx="12" cy="12" r="9"/><path d="M10 8l6 4-6 4z"/>',
    "open": '<path d="M3 19V5h6l2 2h8v3"/><path d="M3 19l3-9h16l-3 9z"/>',
    "save": '<path d="M4 4h12l4 4v12H4z"/><path d="M8 4v5h7V4"/><path d="M8 20v-6h8v6"/>',
    "save-as": '<path d="M20 9V8l-4-4H4v16h5"/><path d="M8 4v5h7V4"/><path d="M8 20v-6h4"/><path d="M12.2 21l.8-3.1 5.4-5.4 2.3 2.3-5.4 5.4z"/>',
    "import": '<path d="M12 3v11"/><path d="M8 10l4 4 4-4"/><path d="M4 15v5h16v-5"/>',
    "export": '<path d="M12 14V3"/><path d="M8 7l4-4 4 4"/><path d="M4 15v5h16v-5"/>',
    "print": '<path d="M7 9V3h10v6"/><path d="M7 17H3V9h18v8h-4"/><path d="M7 14h10v7H7z"/>',
    "undo": '<path d="M8 5L4 9l4 4"/><path d="M4 9h10a5 5 0 0 1 0 10H9"/>',
    "redo": '<path d="M16 5l4 4-4 4"/><path d="M20 9H10a5 5 0 0 0 0 10h5"/>',
    "edit": '<path d="M4 20l1-4L16 5l3 3L8 19z"/><path d="M13.5 7.5l3 3"/>',
    "copy": '<path d="M8 8h12v12H8z"/><path d="M16 8V4H4v12h4"/>',
    "delete": '<path d="M4 7h16"/><path d="M9 7V4h6v3"/><path d="M6 7l1 13h10l1-13"/>',
    "add": '<path d="M12 5v14"/><path d="M5 12h14"/>',
    "remove": '<path d="M5 12h14"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
    "filter": '<path d="M4 6h16"/><path d="M7 12h10"/><path d="M10 18h4"/>',
    "settings": '<path d="M4 7h9"/><path d="M19 7h1"/><circle cx="16" cy="7" r="3"/><path d="M4 17h1"/><path d="M11 17h9"/><circle cx="8" cy="17" r="3"/>',
    "help": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .8-1 1.7"/><path d="M12 16.8v.2"/>',
    "more": '<g fill="currentColor"><circle cx="5" cy="12" r=".8"/><circle cx="12" cy="12" r=".8"/><circle cx="19" cy="12" r=".8"/></g>',
    "close": '<path d="M5 5l14 14"/><path d="M19 5L5 19"/>',
    "check": '<path d="M5 12l5 5 9-10"/>',
    "down": '<path d="M6 9l6 6 6-6"/>',
    "right": '<path d="M9 6l6 6-6 6"/>',
    "left": '<path d="M15 6l-6 6 6 6"/>',
    "link": '<path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M18 14v6H4V6h6"/>',
    # the view
    "select": '<path d="M6 3l12 9-6 1-2 6z"/>',
    "measure": '<path d="M3 16L16 3l5 5L8 21z"/><path d="M7 12l2 2"/><path d="M10 9l3 3"/><path d="M13 6l2 2"/>',
    "fit": '<path d="M4 9V4h5"/><path d="M15 4h5v5"/><path d="M20 15v5h-5"/><path d="M9 20H4v-5"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "show": '<path d="M2.5 12c1-3 4.5-7 9.5-7s8.5 4 9.5 7c-1 3-4.5 7-9.5 7s-8.5-4-9.5-7z"/><circle cx="12" cy="12" r="3"/>',
    "hide": '<path d="M4 4l16 16"/><path d="M9.5 5.3A9.8 9.8 0 0 1 12 5c5 0 8.5 4 9.5 7a12 12 0 0 1-2.5 4"/><path d="M6 7.5A12 12 0 0 0 2.5 12c1 3 4.5 7 9.5 7a9.5 9.5 0 0 0 4-1"/>',
    "camera": '<path d="M4 7h12v10H4z"/><path d="M16 11l5-3v8l-5-3"/>',
    "play": '<path d="M7 4l12 8-12 8z"/>',
    "pause": '<path d="M9 5v14"/><path d="M15 5v14"/>',
    "vr": '<path d="M3 8h18v9h-5l-2-3h-4l-2 3H3z"/><path d="M7 8V6h10v2"/>',
    # the railway
    "alignment": '<circle cx="5" cy="19" r="2"/><circle cx="19" cy="5" r="2"/><path d="M7 19c6 0 4-14 10-14"/>',
    "turnout": '<path d="M9 3h12v11H9z"/><path d="M17.5 10.5l-5-5"/><path d="M12.5 9V5.5H16"/><path d="M15 14v7"/><path d="M11 21h8"/><path d="M15 19l-8-4"/><circle cx="5" cy="14" r="2"/>',
    "platform": '<path d="M2.5 20h6"/><path d="M4 15h3"/><path d="M5.5 15v5"/><path d="M12.5 20v-8.5H11V8h10.5v12z"/>',
    "signal": '<path d="M8.5 5.5a3 3 0 0 1 3-3h1a3 3 0 0 1 3 3v8a3 3 0 0 1-3 3h-1a3 3 0 0 1-3-3z"/><g fill="currentColor"><circle cx="12" cy="5.9" r=".4"/><circle cx="12" cy="9.5" r=".4"/><circle cx="12" cy="13.1" r=".4"/></g><path d="M12 16.5V21"/><path d="M8.5 21h7"/>',
    "catenary": '<path d="M5 21V3"/><path d="M3 21h4"/><path d="M5 4.5h15.5"/><path d="M5 12.5l15.5-8"/><path d="M12.5 8.75h7.5"/><path d="M16.5 12.5l-3.5 4.5h3.5l-2.5 4"/>',
    "crossing": '<path d="M4.5 2.5l15 8"/><path d="M19.5 2.5l-15 8"/><path d="M12 6.5V21"/><path d="M9.5 15.5h5"/><circle cx="7.25" cy="15.5" r="2.25"/><circle cx="16.75" cy="15.5" r="2.25"/>',
    "vehicle": '<path d="M5 6h14a2 2 0 0 1 2 2v7H3V8a2 2 0 0 1 2-2z"/><path d="M3 11h18"/><circle cx="8" cy="18" r="2"/><circle cx="16" cy="18" r="2"/>',
    "stop": '<path d="M12 21c-4-5-6-8.5-6-12a6 6 0 0 1 12 0c0 3.5-2 7-6 12z"/><circle cx="12" cy="9" r="2"/>',
    "time": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "direction": '<path d="M4 8h14"/><path d="M14 4l4 4-4 4"/><path d="M20 16H6"/><path d="M10 12l-4 4 4 4"/>',
    "scenario": '<path d="M3 12h5"/><path d="M8 12c3 0 3-5 6-5h3"/><path d="M8 12c3 0 3 5 6 5h3"/><circle cx="19" cy="7" r="2"/><circle cx="19" cy="17" r="2"/>',
    "model": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5l8 4.5 8-4.5"/><path d="M12 12v9"/>',
    "parcel": '<path d="M4 5h16v14H4z"/><path d="M10 5l2 14"/><path d="M4 13l7-1"/><path d="M11 10l9-1"/>',
    # places in the family
    "home": '<path d="M4 11l8-7 8 7v9H4z"/><path d="M10 20v-6h4v6"/>',
    "tools": '<path d="M4 4h6v6H4z"/><path d="M14 4h6v6h-6z"/><path d="M4 14h6v6H4z"/><path d="M14 14h6v6h-6z"/>',
    "project": '<path d="M3 6h6l2 2h10v11H3z"/>',
    "file": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/>',
    "report": '<path d="M5 3h9l5 5v13H5z"/><path d="M14 3v5h5"/><path d="M9 13h6"/><path d="M9 17h6"/>',
    "library": '<path d="M4 4h4v16H4z"/><path d="M10 4h4v16h-4z"/><path d="M16 5l4 15"/>',
    "guide": '<path d="M12 6v14"/><path d="M12 6C10 4.5 7 4 3 4v14c4 0 7 .5 9 2 2-1.5 5-2 9-2V4c-4 0-7 .5-9 2z"/>',
    "academy": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 3 9 3 12 0v-5"/>',
}


FILLED = '<path fill="currentColor" fill-rule="evenodd" d="%s"/>'
LINE = 'fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"'
SIGNS = {
    "warning": FILLED % "M8 1L15.5 14.75H.5ZM8.88 5.75H7.12V10H8.88ZM8.88 11.5H7.12V13H8.88Z",
    "error": FILLED % "M3.8 .4H12.2L15.6 3.8V12.2L12.2 15.6H3.8L.4 12.2V3.8ZM5.87 4.63L4.63 5.87L6.76 8L4.63 10.13L5.87 11.37L8 9.24L10.13 11.37L11.37 10.13L9.24 8L11.37 5.87L10.13 4.63L8 6.76Z",
    "done": FILLED % "M16 8C16 12.42 12.42 16 8 16C3.58 16 0 12.42 0 8C0 3.58 3.58 0 8 0C12.42 0 16 3.58 16 8ZM5.21 7.49L3.79 8.91L7.04 12.15L12.24 6.37L10.76 5.03L6.96 9.25Z",
    "ok": f'<path {LINE} stroke-width="2.25" d="M3 8.5L6.5 12L13 4.5"/>',
    "accepted": f'<path {LINE} stroke-width="1.5" d="M8 1.75L15 14.25H1ZM5.6 10.2L7.4 12L10.6 8.4"/>',
    "outdated": f'<path {LINE} stroke-width="2" d="M13.5 9.7A5.6 5.6 0 1 1 12.7 5.4M13 1.8V5.4H9.4"/>',
    "running": f'<circle {LINE} stroke-width="1.25" cx="8" cy="8" r="6.9"/><path fill="none" stroke="currentColor" stroke-width="3.5" d="M8 1.9A6.1 6.1 0 0 1 8 14.1"/>',
    "waiting": f'<circle {LINE} stroke-width="1.5" cx="8" cy="8" r="4"/>',
}


def sign(name, colour="currentColor", size=16):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 16 16">'
            f'{SIGNS[name].replace("currentColor", colour)}</svg>\n')


def svg(name, colour="currentColor", size=24):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="{colour}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{ICONS[name].replace("currentColor", colour)}</svg>\n')


if __name__ == "__main__":
    colour = sys.argv[1] if len(sys.argv) > 1 else "currentColor"
    folder = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE
    if colour != "currentColor" and folder == HERE:
        sys.exit("Give a folder for icons in one colour. The files here keep the colour of the text.")
    (folder / "signs").mkdir(parents=True, exist_ok=True)
    if folder == HERE:
        for old in (*HERE.glob("*.svg"), *HERE.glob("signs/*.svg")):
            old.unlink()
    for name in ICONS:
        (folder / f"{name}.svg").write_text(svg(name, colour), encoding="utf-8")
    for name in SIGNS:
        (folder / "signs" / f"{name}.svg").write_text(sign(name, colour), encoding="utf-8")
