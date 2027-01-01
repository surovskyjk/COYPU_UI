# COYPU Cadastre

Picture: `design/Cadastre.png`, drawn for version 0.7.0.

**The picture is a proposal.** The arrangement is the one approved for the main screen of Cadastre, with the tree of sources on the left, beside the map, as the maintainer chose on 1 January 2027. The pictures of that choice are in the project of Cadastre and were not compared with this one. Where they differ, they win.

## The screen

- **Ribbon:** "Připojit…" takes a drawing, an IFC model or a folder of models and keeps the link. "Import…" stays for a file that is read once.
- **Left:** "Postup" has the workflow and what is in the map, unchanged. "Zdroje" has the tree of sources, beside the map. A click in the tree shows the thing in the map.
- **Under the map:** "Prvky", "Objekty (SO)" and "Zjištění".
- **Rules** open in a window from "Pravidla…". A choice by hand in the tree wins over the rules. Which rule wins over another is not decided yet.
- **Right:** what is selected. For a class or a layer: whether it counts, its kind, its SO, its zones, and what decided. For a source: its files and its placement.
- Placement by two points works in the map. The pairs and the result take the place of the right panel, not a window, because the map must stay free for the points.
- The patterns are described in [models.md](../models.md).

## Keep

- The line under the name is "Dotčené pozemky a zábory". The code still has the older name TrackDesignUtility.
- The note that owner data stays on this computer, right where the file is chosen.
- Parcels affected directly and parcels only in a protection zone are never added together.
- Line icons, no emoji and no letters in place of icons. Version 0.7.0 marks the nodes of the tree with letters and characters such as ▤, ⌂ and ◆.

## What to change in 0.7.0

| Today | New |
|---|---|
| Letters S, X, V, B, T, P before the nodes | Icons `file`, `link`, `layers`, `model`, and the name in words |
| Node and object settings in a window | In the panel on the right |
| A rule is a card with all its fields | A table with one sentence for each rule |
| The first rule that fits decides, although the help text says the later one | **Waiting for a decision.** Until then the calculation stays as it is, because another order could change results in saved projects |
| Findings only inside the export window, and cut off after a few | A list of their own under the map, export takes them from there |
| Placement drawn in orange, points joined by a red line | Dashed for the old position, solid in the accent for the new one. Orange and red stay for warnings and errors |
| Messages from the browser | The shared message and window |
