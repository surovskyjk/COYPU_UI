# Principles

## The signature: must be the same in every app

1. **The alignment strip.** Curvature drawn on a zero line, right curves above, left curves below, stations as rings, one cursor in the accent with a small handle at its top. It is navigation, not decoration. Where an app has a line to show, the strip is on screen.
2. **One chainage.** Map, strip, charts, tables and 3D view share one position. Moving it in one place moves it everywhere.
3. **Values as symbol, value, unit.** *R* **845** m. Symbol in italics, value semi-bold, unit in grey text. Live values stand beside a chart, never in a box over the data.
4. **Ink and one accent.** The screen is quiet. The accent marks what is selected, what can be done and which steps are finished. Orange always means "check this" and red "this did not work", so neither is used for decoration, and the logo in a window header has no orange teeth.
5. **Workflow with done marks**, on the left, where the work has an order.
6. **IBM Plex Sans** and the shared line icons (24 px grid, 1.75 px stroke).
7. **One logo**: the head of a coypu rising out of a rail. Apps differ only by the colour of the icon. See [the logo manual](../logo/README.md).
8. **One About window** (O aplikaci): the head of the coypu, name, what the app does, and COYPU spelled out letter by letter: *Cant Optimizer for Yielding Potential and Utilization*. Then version, licences and the link to the source. A detailed illustration of the app may stand here and nowhere else. Picture: `design/Logo.png`.

## Free: decided while converting

Window layout, panel sizes, which commands stand in the ribbon, file and class structure, toolkit, and every detail the proposed screens do not show. If a rule makes one screen worse, break it there and write down why in `docs/apps/<app>.md`.

## Rules for screens

- **At most one filled button in the main window, and one more in an open window or a preview.** It names the action: "Spočítat jízdu", not "OK".
- **Buttons of a window** stand at the bottom right in this order: the main one, the other ways, "Zrušit". "Zrušit" is there when a change would not be made, "Zavřít" when there is nothing to decide. The safe button is the one that changes nothing. When deleting, it says what stays: "Ponechat".
- **The label stands above its field.** Only in a panel of properties it stands on the left, because many short values are read there one under another. The hint stands below the field, in a wide panel beside it.
- A ribbon of one row with icon and name. An ellipsis means that a window opens. Rare commands are found through the command field (Ctrl K).
- Group with space and hairlines. A frame means that the thing can be selected or moved. No card around everything.
- On and off are shown by fill and edge, or by a tick. Never by green and red.
- A value outside the standard is **used, marked and reported**. Only the impossible is refused, for example a negative length.
- So **exceeding a standard is always a warning**: triangle, orange, words. The red octagon belongs to what cannot be used or did not work: an impossible value, a missing file, a calculation that stopped.
- A message says what happened, where (km, element) and what to do next. A link jumps there.
- **Show the effect before the change.** Old state dashed, new state solid, values before and after side by side, then "Použít změnu". Values stand beside the hand while dragging.
- **Always value and limit together**, "105 z 150 mm". The same mark appears in the sheet, the table and the panel of the element. In a chart the limit is a thin line in the colour of the text, in every palette, with its value beside it.
- **A calculated value has no edge**, because it cannot be typed. In a form it stands on a grey ground with the word "výpočet" beside it, in a panel it is plain text. A table marks the calculated columns with a grey ground only if other columns can be typed into. A dashed edge means only one thing: out of date.
- **Out of date is not an error.** The old result stays, with a dashed edge, a circular arrow, its number in grey and words that say what changed. A field, a box and a whole table all say it this way. It cannot be exported, and a change cannot be applied with it. "Spočítat znovu" beside it is not a filled button.
- **What is not available stays in its place** and says why.
- **Undo names the step:** "Zpět: poloměr prvku 23". Esc takes back one step of a tool, not the whole tool.
- **Number fields calculate:** 300+64, 900/2. The value is checked after Enter or when the field is left, not during typing. Enter in a field only checks the value. It never presses a button of the window. Every slider also has a field, its result is seen at once, and the change applies only after it is confirmed.
- Only one snap works at a time, and the screen says to what.
- One field (Ctrl K) finds commands, stations, kilometres and Academy articles, and shows where a command lives.
- One window deep. No window opens from a window, only the choice of a file. Long lists have a search field.
- A dialog only when a decision is needed. Work never stops for information.
- Design each part for these states: empty, working, out of date, refused, failed.
- **The first window fits the screen.** With its title bar and edges it is never larger than the usable area, which is the screen without the taskbar. Nor is its smallest size, because the system would enforce it. Test at 1920 × 1080 with 125% scaling, a common laptop: 1536 × 816 px are left for the whole window.
- Test at 1280 × 720 and at 200% scaling. Nothing may be cut off, and ribbons may not scroll sideways.
- Everything works from the keyboard, and the focus is always visible. Targets are 24 px at least on the desktop and 44 px on touch.
- Motion only shows what changed: 150 ms at most, none with reduced motion.

## Charts and the sheet

- **All rows share one chainage**, and the axis says so: "Staničení [km]". Every row has its name, symbol, unit and live value in the column on the left.
- **The cursor is a line in the accent, 2 px wide, with a small handle at its top.** Lines of stations are thin and grey, so nobody takes one for the other. The handle can be dragged, and arrows move it from the keyboard.
- **Cant has a fixed scale, 0 to 160 mm**, with the limit drawn at its value. Two variants on two sheets can then be compared by eye. The scale grows only when a value does not fit, and then the axis says so. The scale of speed starts at zero and leaves some room above the speed of the line.
- **Curvature: above the zero line is right, below is left**, and the drawing says so at its edge.
- **The grid can be switched** beside the list of rows: none, basic (default) or fine, like millimetre paper. The basic grid has the colour `line`, the fine one `gridMinor` and `gridMajor`. The grid lies under the data and is always quieter than an axis.
- **Series differ by form as well**: solid, dashed, a thinner line or an area with an edge. A black-and-white print must stay readable.
- **Print:** the light theme and no controls. Lines of the grid are 0.2 pt and 0.4 pt. A sheet at a scale says the scale, for example "1 : 2 000". `@media print` in `web/parts.css` shows the start.

## Results that can be checked

- **Ověřit výpočet** opens from a calculated value or from a button, and is closed by default. In a panel or a window it opens under the value, in COYPU Speed as a strip under the whole sheet. It shows the formula in symbols, the same formula with numbers, the result before rounding, the rule of rounding, and the clause of the standard with its edition. In the pictures "RRRR-MM" and "článek č." stand for the real edition and clause, which the app fills in.
- **Say how a result was rounded** where the result is read, not only in a footnote. The rule of rounding belongs to the standard in use, not to the interface.
- **Every report starts with a head**: project, line and direction, variant, standard with its edition, vehicle, version of the app, date, and the number of things to check. The same data stands at the start of every export, so that somebody else can repeat the calculation.
- **A warning can be accepted with a reason.** It stays in the list and goes into the report together with the reason.

## Who it is for

Students and professionals. Clear and quick to learn, never childish: no rewards, sounds, mascots in the work area or hidden formulas. The rule and the standard behind a result can always be opened.

## Do not

Gradients, glow, blurred glass, emoji as icons, pills as decoration, small spaced capitals above headings, coloured bars down the side of a block, slogans, invented numbers, legends over data, rainbow scales, text under 12 px.

## Customisation

The user chooses the theme, the accent and the chart colours. All three are separate.

| Setting | Values |
|---|---|
| Theme | light (default), paper (warm and softer), dark, contrast, or the same as the system |
| Accent | blue (default), teal, violet, graphite |
| Chart colours | calm (default), colourful, mono |

They stand together with the language under "Vzhled": at the right end of the ribbon in every tab, or in "Nastavení" in an app with a side menu. The language may stand directly in that menu, so that nobody has to look for it in a foreign language.

The app starts in the light theme, whatever the system uses. It follows the system only if the user asks for that.

**Status colours cannot be changed by the user.** They differ only between light and dark themes. They come with a shape and with words: triangle for a warning, octagon for an error, tick for success. No chart palette contains orange or red.

Series differ in form as well as in colour, so a black-and-white print stays readable: a dash, a thinner line, or a filled area with an edge.

## Long working days

- Text 14 px in windows, 16 px for reading, 12 px at the very least. The whole interface scales to 200%.
- Dark avoids pure black and pure white. Light is the default because small dark text on a light ground was read better in most studies.
- Nothing blinks or moves by itself. Long work shows progress in the status bar.
- An optional reminder of a break is one quiet line in the status bar. It is off by default, only in VR it is on. It never opens a window.
- **Make no health claims.** Do not offer a "blue light filter" or say that dark mode protects the eyes. The evidence does not support it, see [research.md](research.md).
