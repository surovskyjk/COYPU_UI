# COYPU Builder

Pictures: `design/Builder.png`, `design/BuilderVR.png`. The app is very large (about 1 100 scripts), so convert it in stages. Never in one pull request.

**The pictures are proposals.** Follow [handoff.md](../handoff.md) and stop at step 4 until the maintainer has approved the main screen.

## Stages

1. **Values only.** Feed `ui/theme` from `CoypuTokens`. Set the font. No layout changes. `CoypuTokens.theme()` runs in Godot 4.4, but it has not been tried in this app.
2. **Quieter panels.** Regular weight for labels, semi-bold for values. Tabs as text with a line, so that they differ from the active tool. An eye only on hover and on hidden layers.
3. **Words.** Human names in place of identifiers: "Výhybka 1:9-300, km 13,450", not `heavy_rail_turnout_r300_1in9`. Issues in sentences with a link to the place. A gradient over the standard is a warning, not an error. The rule code goes into the detail. "Uloženo" in place of "Backend: ready".
4. **The strip as the timeline**, with curvature and speed, on the same chainage as the 3D view.
5. **Long panels of properties:** the common properties in view, the rest behind "Další vlastnosti".
6. **VR.**

Before stage 2, count the commands in every tab and ask which are used. The picture shows one tab, not the whole app.

## VR

`panel_style.gd` already has good sizes. Changes:

| | Now | New |
|---|---|---|
| Text | 1.0° | 1.2°, only notes stay at 1.0° |
| Targets | 2.5° | 2.5° |
| Highlight | bright cyan | dark theme accent |
| Warning | light orange | dark theme warning, with triangle and words |
| Choosing a place | list with pages | point at the strip, list as a second way |

- The ray ends at the panel, so that it does not cross the text.
- Nothing stays pinned in front of the eyes.
- A quiet note after 20 minutes. In VR it is on by default, and it can be switched off.
- Leaving VR and levelling the height are on every tab, always in the same place.
- Judge sizes in the headset, not on a monitor. The picture is only a proposal.

## Keep

Layers left, properties right, timeline below. One accent. The radial menu at the track. The contrast tests in the code.
