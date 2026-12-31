# COYPU Speed

First app to convert. Pictures: `design/Speed.png`, `design/SpeedDark.png`, and with the look and the calculation open `design/SpeedOpen.png`.

**The pictures are a proposal.** Follow [handoff.md](../handoff.md) and stop at step 4 until the maintainer has approved the main screen.

## The screen

- **Ribbon**: one row for each tab. "Spočítat jízdu" is the only filled button.
- **Left**: "Postup práce" with done marks. Each step says its result ("65 prvků"). The step out of date after a change loses its tick. Under it is the list of rows in the sheet, with the switch of the grid.
- **Middle**: the sheet. Map, curvature, cant, vertical alignment and speed on one chainage, with live values in the heading column. Rows can be switched on and off. After a run these are on: map, curvature, cant *D* with cant deficiency *I*, vertical alignment, and speed *v* with the permitted speed *V*. A row has two or three series at most, the rest is one click away.
- **Right**: the element at the cursor with arrows to the one before and after, what needs checking, and the summary of the run.
- **"Ověřit výpočet"** opens a strip under the whole sheet, where the formula has room. Closed by default.
- **"Vzhled"** stands at the right end of the ribbon in every tab: theme, chart colours, accent and language.

The name is COYPU Speed everywhere: window title, installer, About window and Launcher. COYPU alone means the family.

## What changes

| Today | New |
|---|---|
| Red means switched off | Fill and edge, or a tick |
| Legends lie over the first kilometres of the charts | Names, line samples and values in the heading column |
| Ribbon labels 9 px, and the ribbon scrolls sideways | 13 px, and nothing scrolls at 1280 px |
| Ten series at once | Two or three in one row of the sheet, the rest one click away |
| The scale of cant follows the data | Fixed scale from 0 to 160 mm with the limit |
| "deltaI", "D <= (R-50)/1.5" | Δ*I*, *D* ≤ (*R* − 50) / 1.5 |

## Where to start

The keys in `theme_manager.py` map to the shared values like this:

| `theme_manager.py` | Token |
|---|---|
| window | ground |
| base, plotBackground | surface |
| button | surface |
| alternateBase | sunken |
| text, plotForeground | ink |
| mutedText | inkSoft |
| disabledText | inkOff |
| border | lineStrong for controls, line for dividers |
| plotGrid | line for the basic grid, gridMinor and gridMajor for the fine one |
| highlight, highlightText | soft with ink for selection, fill with onFill for the main button |
| accentDone, accentDoneBackground | accent and soft for a finished step |
| error, destructive | error, errorSoft |
| (new) | warning, warningSoft |

Sizes written directly in the code were seen in `gui.py` (near line 2085), `ribbon.py` (41, 63) and `ui_kit.py` (39, 46, 78). `workflow_dock.py` draws its own green border. Check the line numbers, they move.
