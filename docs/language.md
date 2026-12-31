# Language, numbers and units

Czech first, then English and German. Czech is the source text: write it, check it, then translate.

## Text

- Sentence case everywhere. Words of the trade, not of programming: "Uloženo", not "Backend: ready".
- Buttons name the action. Czech buttons use the infinitive ("Spočítat jízdu"), messages address the user with "vy" ("Zadejte kladnou délku"). A ribbon command that opens a place, a list or a tool may be a noun: "Vozidla…", "Report…", "Nástupiště".
- German is often a third longer than Czech. Leave room, let labels wrap in panels, and do not fix button widths. Do not shrink the text to fit.
- An ellipsis on a button means that a window opens: "Vozidla…", "Export…". In a table or a list it may also shorten a long name, if the whole name is in the tooltip: "Kralupy nad Vlt…". Never shorten a button, a number or a warning.
- One term for one thing in each language. Terms used in several apps belong in the table below.

| Čeština | English | Deutsch |
|---|---|---|
| převýšení | cant | Überhöhung |
| nedostatek převýšení | cant deficiency | Überhöhungsfehlbetrag |
| přechodnice | transition curve | Übergangsbogen |
| oblouk | circular curve | Kreisbogen |
| přímá | straight | Gerade |
| směrové poměry | horizontal alignment | Trassierung im Grundriss |
| dovolená rychlost | permitted speed | zulässige Geschwindigkeit |
| staničení | chainage | Kilometrierung |
| niveleta | vertical alignment | Gradiente |
| jízdní doba | running time | Fahrzeit |
| výhybka | turnout | Weiche |
| nástupiště | platform | Bahnsteig |

The German terms still need a check by someone who works with them.

## Numbers

| | Čeština | English | Deutsch |
|---|---|---|---|
| Decimal mark | 6,363 | 6.363 | 6,363 |
| Thousands | 1 650 (narrow no-break space) | 1,650 | 1 650 (narrow no-break space) |
| Running time as a value | 19:19 min:s | 19:19 min:s | 19:19 min:s |
| Over an hour | 1:04:20 h:min:s | 1:04:20 h:min:s | 1:04:20 h:min:s |
| Running time in a table | 19:19, in the head "[min:s]" | 19:19, in the head "[min:s]" | 19:19, in the head "[min:s]" |
| Running time in a sentence | 19 min 19 s | 19 min 19 s | 19 min 19 s |
| Range as a value | 13,300–13,360 | 13.300–13.360 | 13,300–13,360 |
| Range in a sentence | 13,300 až 13,360 | 13.300 to 13.360 | 13,300 bis 13,360 |

- Input accepts both comma and point as the decimal mark. Show the user's own form. If a value could mean two things (1.650 in a German text, or 1,650 in an English one), ask.
- Files and exports follow their own standard, never the language of the interface.
- A column of running times has one form for all its rows: h:min:s as soon as one of them is over an hour.
- Minus is − (U+2212), and an unknown value is –, never 0.
- Units are always shown. Lengths in m, cant in mm, gradient in ‰, speed in km/h, chainage in km with three decimals. Only the scale of an axis has whole kilometres.
- A place on the line has "km" in front, a length has its unit behind: "km 6,450" is a place, "18,185 km" a length. A panel keeps it too: "Začátek  km 6,424", "Délka  140,2 m". The letters km are upright, only symbols of quantities are in italics.
- A length is counted from the exact data, not from rounded chainages, so the last digit may differ by one.
- A range of numbers has a dash without spaces, the name of a line has spaces around it: 13,300–13,360, Neratovice – Kralupy. What changes along an element is written in words: "0 až 100".
- In the head of a table and on an axis the unit stands in brackets: "Staničení [km]", "R [m]". Czech drawings do it this way, and all three languages keep it.
- Digits have equal width in tables and are aligned right.
- *V* is the permitted speed of the line, *v* the speed of the calculated run. Never mix them.
- A line is named in the direction in which the chainage grows: Neratovice – Kralupy. A run is named in the direction in which it goes, so the one marked "Opačný směr" is Kralupy – Neratovice.
- A symbol follows the standard in use. The pictures here use *D* for cant and *I* for cant deficiency, as EN 13803 and ČSN 73 6360-1 do. German rules usually write *u* for cant and *u* with the index f for cant deficiency. If a user works with another standard, symbols and limits change with it.
- The font has no ⌀, ≐, ▲ or ▼. Draw the diameter sign as an icon, write "po zaokrouhlení", and mark the sorted column with ↑ or ↓. A missing character looks different on every computer.
