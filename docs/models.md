# Linked drawings and models

Patterns for apps that take objects from drawings and IFC models: a tree of sources, external references, placement, rules and findings. They were drawn for COYPU Cadastre 0.7.0. Another app that links a drawing or a model uses the same ones. The look is in `web/parts.html`, this page says the behaviour.

## Tree of sources

- Every source opens into what its format has: drawing, XREF, layer, object, or file, part of the structure, IFC class, element.
- **The tick says what is counted**, the eye in the tree of layers says what is visible. They are two questions, so they never share one sign. A dash in the tick means a part of it, and the column beside it says how many: "29 z 36".
- A click on a dash counts everything below it. The next click counts nothing.
- There are two more answers, and both are words: "jen pásmo" counts only the zone around the object and has a dash, "jen podklad" shows the object in grey, counts nothing and has an empty tick.
- **Every setting says what decided it:** the file, a rule by its number, or a choice made by hand. A click on the rule opens it.
- A level with a single branch is joined with the one below it, so that nobody opens three rows to see one.
- An IFC class has its name in the language of the user first and the class in grey behind it: "Zemní těleso IfcEarthworksFill". A coordinator looks for the second one.
- What is left out stays in the tree with its reason: terrain, cadastral map, title sheet.
- Long branches load by 200 and say so: "Další, 200 z 1 240". Searching goes through everything, not only through what is loaded.
- In a narrow panel the tree keeps the name, what is counted and the area. A fault stands under the name. The result and what decided it are in the panel of the selected object.
- Keyboard: arrows up and down move, right opens, left closes or goes to the parent, Space counts or leaves out, Enter shows the object in the map and its properties on the right.

## External references

Every file behind a source has one row: name, path as it is stored in the drawing, state in words, and one button when something can be done.

| State | Sign | Words | Button |
|---|---|---|---|
| Read | none | Načteno | none |
| Newer on the disk | `outdated` | Soubor se od načtení změnil | Aktualizovat |
| Not found | `error` | Nenalezeno, with the places that were searched | Najít… |
| On another server | `warning` | Neotevřeno, leží na jiném serveru | Povolit… |
| Left out | none, grey | Vynecháno, and why: "katastrální mapa" | Načíst |
| Unloaded in the drawing | none, grey | Uvolněno ve výkresu | none |
| Refers to itself | `warning` | Odkaz v kruhu, načteno jednou | none |
| Cannot be read | `error` | the reason in plain words | Zkusit znovu |

- The app only reads linked files. It says so where they are linked.
- A missing file never stops the rest. The old content stays, marked as out of date.
- After reading again one line says what changed: objects added, removed and changed. The result that depends on them is out of date, and nothing is calculated on its own.
- Shorten a path in its middle. The whole path is in the tooltip and can be copied.

## Placement by two points

For a model without usable coordinates. Two pairs of points give its shift and rotation.

1. The model is drawn with a dashed line where it lies now. If that is outside the map, the app first moves it to the middle of the view and says so.
2. Choose a point in the model, then the same point in the map, then the second pair. Each pair has its number, a ring in the model and a full disc in the map. The screen always says which point comes next, and Esc takes back one point.
3. After the second pair the new position appears with a solid line. Shift, rotation and the distance of the two points stand beside it, in the model and in the map.
4. "Použít umístění" applies it. Until then nothing changes.

- **The scale is never changed silently.** If the two distances differ by more than 2%, a warning says so and names the likely reason: other units, or a wrong point.
- Points far apart give a better rotation, so the app suggests points at the ends of the model.
- The same values can be typed. The state says where the placement comes from: the file, found by the app, or set by the user. "Vrátit podle souboru" is always there.

## Rules for layers

- A rule is one sentence: when the layer, class, name or property fits, then this happens. The table shows it that way, not as a row of empty fields. The fields open beside the table, for the selected rule.
- **Not decided yet: which rule wins when two fit.** The picture shows the later one, Cadastre 0.7.0 uses the first one. Do not change an app until the maintainer has decided.
- One sentence above the table says which rule wins. The order is the meaning, so the table cannot be sorted. Rows move by dragging, or with Alt and an arrow.
- Every rule says how many objects it decided. A rule with 0 stays, and the 0 is grey.
- A choice made by hand in the tree wins over every rule, and the tree says "ručně".
- **Before and after:** a change of rules first shows how many objects and parcels it changes. It applies only with "Použít pravidla".
- A zone around an object never appears on its own. Its width comes from a rule, and the source of the width stands beside it.

## List of findings

For tens or hundreds of things to look at. Up to about ten fit into a panel, see "More things to check".

- One table with a button for each kind and its count. The largest finding of a kind stands first.
- Each row says what, how much, which object, and from which file. Enter or a click shows it in the map, and the list stays open.
- The head says what the findings were compared with, for example an older state of the project. When something has changed since then, the whole list is out of date.
- An object that could not be read is an error, because it is missing from the result. Everything else is a warning.
- A finding can be accepted with a reason, like any warning. It moves to "Přijaté" and goes into the report.
- Export says how many findings it holds: BCF carries only those that point at an element of IFC.
