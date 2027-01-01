# Handoff: converting an app

One series of pull requests for each app. Suggested order: COYPU Speed, Feeder, which shares its theme, Launcher, Karto, Builder in stages, then Cadastre. Designer starts with the system from its first window.

## Read first

1. [principles.md](principles.md): what must be the same and what is free.
2. The page of the app in `docs/apps/`: findings and the plan. Speed, Builder, Launcher and Cadastre have their own, Feeder, Karto and Designer are together in `other.md`. An app that links drawings or models also reads [models.md](models.md).
3. `web/parts.html`: every part in every state, with its rule. If a part is there, use it and do not draw a new one.
4. `design/<screen>.png`: a proposal of the screen, where there is one. It shows the intent. Real content and real commands win over the picture.
5. [language.md](language.md).

## Order of work

1. **Bring in the values.** Copy the file for your toolkit from `dist/`, the font with its licence, the icons and signs you need from `icons/`, and the logo from `logo/`. Note the version from `coypu.tokens.json`. Do not edit the copy.
2. **Replace the old colours and sizes** through one place in the app. Behaviour stays as it is. This is the first pull request, and it can be released alone.
3. **Text:** size, weight, sentence case, units, words of the trade.
4. **The main screen. First a proposal, then the code.** Draw two or three layouts with these parts and with real content of the app, in light and dark, and say what each one is good for. Put them into a pull request as pictures and **stop there until the maintainer has approved one**. This holds also where this manual already shows a screen: that picture is a starting point, not a decision. Then build only what was approved. Steps 1 to 3 do not have to wait.
5. **Other windows**, one by one.
6. **States:** empty, working, out of date, refused, failed.
7. **English and German.**

## Keyboard and focus

These rules are the same in every app and every toolkit. `web/parts.html` shows the look, this list says the behaviour.

| Part | Behaviour |
|---|---|
| Window for a decision | Focus goes in when it opens: to the first field, or to the safe button if there is none. Tab stays inside. Esc means "Zrušit". After closing, focus returns to the place that opened the window. |
| Deleting and other losses | The safe button has the focus, so Enter by mistake does nothing bad. |
| Menu and list | Arrows move, Enter chooses, Esc closes and returns the focus. Typing the first letters jumps to an item. |
| Esc in the drawing | Takes back one step of the tool. With no tool active it clears the selection. |
| Tooltip | Appears after 500 ms with the mouse and at once with keyboard focus. Esc hides it. It names the command and its shortcut, and never holds the only copy of important information. |
| Not available | A command stays in its place and can be reached by keyboard. Its tooltip says why it is not available. On the web use `aria-disabled="true"`, which keeps the focus, and let the code ignore the click. A disabled widget in Qt shows its tooltip under the mouse, but takes no focus, so say the reason in the status bar as well. |
| Command field, Ctrl K | Opens from everywhere, with the focus in the text. Arrows move, Enter runs the command or jumps to the place, Esc empties the text and a second Esc returns to where you were. Works without accents: "prevyseni" finds "převýšení". |
| Ribbon | Tab enters it once, arrows move inside. |
| Splitter | Arrows move it by 8 px once it has the focus. A double click returns the first size. |
| Undo | Ctrl Z and Ctrl Y everywhere. The name of the step is in the tooltip and in the status bar. |
| Saving | Ctrl S. After success only the status bar says so. After a failure a message stays above the work until it is solved, and the changes stay. A window appears only if the app is just being closed. |

## Done means

- No colour or font size is written in the app outside the theme.
- All four themes, four accents and three chart palettes work, and a warning is visible in each of them.
- Main work can be finished from the keyboard, with visible focus.
- Nothing is cut off at 1280 × 720, at 200% scaling and in German.
- The first window fits the usable area of the screen, see [the first window](#the-first-window).
- The About window spells out COYPU and names the licences, see [the picture](../design/Logo.png).
- Existing tests pass, calculated results are unchanged, and files from older versions open.
- Pictures before and after are in the pull request, in light and dark.
- Anything the system lacks or gets wrong is written into this repository, not only into the app.

## The first window

The size that an app asks for is a wish. When it starts, the whole window with its title bar and edges must fit the usable area of the screen on which it opens. If the wish is larger, the window gets smaller. It is never pushed under the taskbar, and its title bar is always within reach.

On a screen of 1920 × 1080 with the taskbar of Windows 11, which is 48 px high:

| Scaling | Whole screen | Usable area | Left inside the window |
|---|---|---|---|
| 100% | 1920 × 1080 | 1920 × 1032 | about 1000 px high |
| 125% | 1536 × 864 | 1536 × 816 | about 784 px high |
| 150% | 1280 × 720 | 1280 × 672 | about 640 px high |
| 200% | 960 × 540 | 960 × 492 | about 460 px high |

- All sizes are in the pixels of the interface. The title bar takes about 32 px.
- The smallest size of the window follows the same rule, because the system enforces it. 900 × 440 fits every row of the table. What does not fit into it scrolls inside its panel.
- A size remembered from the last time is checked again, because the screen may have changed.

| Toolkit | How |
|---|---|
| Qt | `fit_first_window()` in `examples/qt_parts.py`, called before `show()`. It leaves 2 px free, because Windows rounds the edges at 125%. A layout has a smallest size of its own, and Qt does not go below it: put tall panels into a `QScrollArea`. |
| Tauri | `"preventOverflow": true` beside `width` and `height` in `tauri.conf.json`. It counts the taskbar and the title bar. With `{ "width": 32, "height": 64 }` in its place some space stays around the window, in pixels of the screen. Launcher does this. Set `minWidth` and `minHeight` to 900 and 440 at most. |
| Godot | `DisplayServer.screen_get_usable_rect()` is the usable area. `window_get_size_with_decorations()` minus `window_get_size()` is the title bar with the edges. Both are in pixels of the screen. |
| Web | The browser has the window. Only the page must work at these sizes. |

## Files by toolkit

| Toolkit | File | How |
|---|---|---|
| Qt 6, Python with PySide6 | `dist/coypu_tokens.py` and the folder `dist/qt/` | `tokens()`, `palette()` and `style_sheet()`. Keep the folder beside the module, it holds the tick and the arrow. Use the Fusion style. The look of a widget is chosen by a property, see [Properties of Qt widgets](#properties-of-qt-widgets). `examples/qt_parts.py` shows all widgets. |
| Web, Tauri | `dist/coypu.css`, `web/parts.css`, `fonts/` | The first holds the values, the second the parts. The parts work inside `<body class="coypu">`. The font is not loaded by these files: copy the three `@font-face` rules from the head of `web/parts.html`. Set `data-theme="light"`, `data-accent` and `data-series` on `<html>`. Leave `data-theme` out only for a user who wants to follow the system. |
| Godot 4 | `dist/coypu_tokens.gd` | Class `CoypuTokens`: `theme()` makes the `Theme` for all controls, `colours()`, `series()` and `series_area()` give the values for drawing. `examples/godot/` shows them. |
| Rust | `dist/coypu_tokens.rs` | `colours(theme, accent)`, `series(theme, palette)` and constants for sizes, space, motion and VR. There is no ready theme for a toolkit of Rust. |

## Setting up Qt

```
from coypu_tokens import tokens, palette, style_sheet
app.setStyle("Fusion")
t = tokens("light", "blue", "calm")          # theme, accent, chart colours
app.setPalette(palette(t))
app.setStyleSheet(style_sheet(t))
button.setProperty("primary", True)          # the look of one widget
```

Load the three fonts from `fonts/` with `QFontDatabase.addApplicationFont` first. A property set after the window is shown needs `widget.style().unpolish(widget)` and `polish(widget)`. A field that takes 300+64 needs its own small function: `calculate()` in `examples/qt_parts.py` is one. Never use `eval()` for it.

Enter in a field must not press a button. In a `QDialog` with fields call `setAutoDefault(False)` on every button. Put the buttons of a window into a `QHBoxLayout`, because `QDialogButtonBox` orders and names them by the system. The words beside a sign are plain text, only the sign has a colour. `Parts.sign()` in the example draws it.

In Qt the edge of the focus takes the place of the edge of a state. The ground, the sign and the words stay.

## Properties of Qt widgets

| Widget | Property | Meaning |
|---|---|---|
| `QPushButton`, `QToolButton` | `primary=True` | The one filled button |
| `QToolButton` | `ribbon=True` | A command in the ribbon. Needs also `setToolButtonStyle(ToolButtonTextUnderIcon)` |
| `QPushButton` | `segment="first"`, `"middle"`, `"last"` | One of a few. Make the buttons checkable and the space between them 0 |
| `QLineEdit` | `number=True` | Digits of equal width, semi-bold |
| `QLineEdit` | `setReadOnly(True)` | A calculated value: grey ground, no edge |
| `QLineEdit` | `state="warning"`, `"error"` | A typed value over a limit, or an impossible one |
| `QLineEdit` | `setReadOnly(True)` and `state="outdated"` | A calculated value out of date. Both are needed, because it still cannot be typed |
| `QTableView` | `state="outdated"` | A table calculated before the last change |
| `QFrame` | `message="warning"`, `"error"`, `"ok"`, `"news"`, `"outdated"` | A message, or an outdated result |
| `QLabel` | `role="note"`, `"value"`, `"title"` | Size and weight of a text |

## Setting up the web

```
<html lang="cs" data-theme="light" data-accent="blue" data-series="calm">
<link rel="stylesheet" href="coypu.css">     <!-- from dist/, the values -->
<link rel="stylesheet" href="parts.css">     <!-- from web/, the parts -->
<body class="coypu">
```

The classes of every part are in `web/parts.html`. Copy the piece of HTML with them. Add the three `@font-face` rules from the head of the same page, copy the folder `fonts/`, and change the path in `url()` to where you put it. With a wrong path the browser shows a similar font and says nothing. Buttons in a form that do not send it need `type="button"`, so that Enter in a field does not press them. Rows and columns around the parts (`row`, `stack`, `two`, `three`) are the layout of that page, use your own.

The user's choice is three attributes. Save them, and set them before the first drawing of the page, so that a dark window does not flash white:

```
const root = document.documentElement
root.dataset.theme = "dark"                  // light, paper, dark, contrast
root.dataset.accent = "teal"                 // blue, teal, violet, graphite
root.dataset.series = "mono"                 // calm, colourful, mono
```

In print `parts.css` hides buttons, tabs, the ribbon and the status bar. What must stay on paper belongs in the text of the page.

## Classes of web parts

| Part | Classes |
|---|---|
| Button | `button`, with `main`, `plain` or `square` |
| One of a few, a tick | `segment` around buttons with `aria-pressed`, `choice` around the input and its words |
| Field | `field` around the label and `input`. A number: `input number` in `with-unit`. Words under it: `hint` |
| Field with a state | `input` with `warning`, `error` or `mixed`. With `readonly` it is calculated, with `outdated` out of date |
| Slider, value and limit | `slider` around the range and its field. `limit`, over the limit `limit over` |
| How it was calculated | `check` around `<header>` and `body`, the lines have `formula` |
| Properties of an element | `table class="properties"` with `symbol`, `value` and `unit` |
| Table | `table`, a long one `table long`. Cells `right`, `calculated`, `state` |
| Tabs, ribbon | `tabs`, `ribbon` with buttons `tool` and `tool main` |
| Workflow | `steps`, the current one with `aria-current="step"` |
| Side menu, layers | `places`, 208 px wide, and `tree` |
| Linked models | `table sources` with `node`, `--level` and `tick`. `references`, `place`, `table rules` with `order` and `when` |
| List with actions | `rows`, in each `li` the logo or an icon, `grow` with the name, `state` and a button |
| Panel, window | `panel` or `window` around `<header>` and `body`. A window has also a `<footer>`. `splitter` between panels |
| Message, things to check | `message` with `warning`, `error` or `ok`, and `issues` |
| Out of date, empty | `outdated` around the result, `table outdated` for a whole table. `empty` |
| Menu, command, tooltip | `menu`, `command`, `tip` |
| Status bar, progress | `status`, `progress` |
| Icon, sign of a state | `<svg class="icon">`, `<svg class="sign">` |
| Strip, sheet, chart | `strip` with `cursor` and `grip`. `sheet` with `live`. `series` with `one` to `four`, `area`, `thin` or `limit` |

## Setting up Godot

Copy `dist/coypu_tokens.gd` anywhere into the project. Its class name is known everywhere. In the first scene:

```
var regular := load("res://fonts/IBMPlexSans-Regular.ttf")
var strong := load("res://fonts/IBMPlexSans-SemiBold.ttf")
get_tree().root.theme = CoypuTokens.theme(&"light", &"blue", regular, strong)
```

A change of the theme is the same line again. The look of one control is its `theme_type_variation`:

| Control | Variation | Meaning |
|---|---|---|
| `Button` | `Primary` | The one filled button |
| `Button` | `Tool` | A command in the ribbon, icon on top |
| `LineEdit` | `Number` | Semi-bold digits. Align them right |
| `LineEdit` | `Warning`, `Error` | A value over a limit, an impossible one |
| `LineEdit` | none, `editable = false` | A calculated value |
| `LineEdit` | `Outdated`, `editable = false` | A calculated value out of date |
| `Label` | `Note`, `Value`, `Title` | Size and weight of a text |
| `PanelContainer` | `News`, `MessageWarning`, `MessageError`, `MessageOk`, `MessageOutdated` | Messages |

- For drawing on a canvas or in 3D take `CoypuTokens.colours(theme, accent)`, for example `[&"warning"]`, and `CoypuTokens.series(theme, palette)`.
- Godot imports an SVG once and does not know `currentColor`. Write white icons with `python icons/build.py "#FFFFFF" my/folder`. The theme then colours the icon of a button, and a sign gets its colour with `modulate`.
- The focus covers the edge of a state, as in Qt. The ground, the sign and the words stay.
- In VR count sizes from the angles `VR_TEXT_DEG`, `VR_NOTE_DEG`, `VR_TARGET_DEG` and the distances `VR_READ_M`, `VR_ROOM_M`.

## Setting up Rust

```
mod coypu_tokens;
use coypu_tokens::{colours, series, Accent, Palette, Theme};

let c = colours(Theme::Light, Accent::Blue);
let line = series(Theme::Light, Palette::Calm).lines[0];
let [_, r, g, b] = c.warning.to_be_bytes();  // colours are 0xRRGGBB
```

`colours` and `series` are `const fn`, so a theme can be a constant. An app with a web interface takes only `dist/coypu.css` and `web/parts.css`, and the Rust file just for reports and pictures drawn in Rust. For a toolkit such as egui or iced write one function that fills its style from `colours`, and send it back here.

## Icons

An SVG from `icons/` takes the colour of the text around it. Qt and Godot do not know `currentColor`, so replace that word with the colour before drawing: `svg(name, colour)` and, for a sign of a state, `sign(name, colour)` in `icons/build.py` do it. An icon stands beside its name. Alone it needs a tooltip and a spoken name.

A new icon has a 24 px grid, a 1.75 px line with round ends, and at least 2 px of free space around it. Add it to `icons/build.py`, so that all apps get it.

`save` writes the open file. `save-as`, the same disk with a pencil, asks for a new name or place. The command is "Uložit jako…", "Save as…", "Speichern unter…", with an ellipsis because a window opens. Do not use `save`, `copy` or `export` for it: `export` is for another format.

## Signs of a state

They are in `icons/signs/`, on a grid of 16 px, and each has one colour.

- Filled shapes with a mark cut out: `warning`, a triangle, and `error`, an octagon, in the colour of the same name, and `done`, a disc in the accent.
- Lines: `ok`, a thick tick in green, `accepted`, an empty triangle with a tick in grey, and `outdated`, a circular arrow in the colour of the text.
- Rings: `running`, half of it thick, in the accent, and `waiting`, small, in the colour of an edge.

`done` belongs to a step of the work, `ok` to an action that succeeded, `accepted` to a warning accepted with a reason. The icon `check` is only the tick in a menu, not a state. A sign never stands without words.

## Tested so far

The Qt theme in rendered windows, `fit_first_window()` on Windows 11 at 1920 × 1080 and 125% (before 2 px were taken off for rounding, after that only on a simulated screen), the CSS in all combinations of theme and accent, the tooltip of a disabled button in Qt, the Rust file by compiling it, and the Godot theme in Godot 4.4 on Linux in all four themes. **Nothing has been tried inside a real app, in a VR headset or by people outside the project yet.**
