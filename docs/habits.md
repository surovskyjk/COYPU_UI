# Habits

What makes software look machine-made or harder to trust, and what good professional software does. Use it as a checklist before a screen is finished.

## Habits to avoid

| Habit | Why it hurts | COYPU rule |
|---|---|---|
| Stock blue, indigo or violet, often as a gradient | It says that nobody made a choice, and a tinted ground shifts the colours of data | One blue of our own, always flat |
| Gradient text, glow, blurred glass | Less contrast in just the places people read first | A shadow only under something that floats, such as a menu |
| A rounded card around everything | Borders compete with the drawing, panels eat the space that data needs | Group with space and hairlines |
| Small spaced capitals above headings | Hard to read, worse with Czech accents, and they repeat the heading | Sentence case, one heading for a group |
| Emoji or mixed icon sets | Different on every system, and they do not follow the theme | One set of line icons drawn for railways |
| Pills and badges as decoration | When everything has a tag, a real state is missed | A badge only for a count or a state that can change |
| Tiny pale grey text | Notes and units are what a checker needs most | 12 px and 4.5:1 at least, in every theme |
| Everything in the same weight | With no order the eye has to read all of it | Regular for text and labels, semi-bold for values and headings |
| A coloured bar down the side of a block | Decoration that looks like a state | Indent, or give the group a heading |
| Slogans in place of facts | A tool is opened to do a job | Say what the screen does |
| Numbers that are not data | In engineering software every number is taken as true | A number on the screen is data, with a symbol and a unit |
| Words of programmers | The user has to translate them | Words of the trade, symbols as in the standard |
| Messages that do not help | "An error occurred" sends people to a colleague | What happened, where, what to do next |
| Colour as the only signal | About 8% of men see red and green poorly | A shape and words with every colour |
| Movement for its own sake | A button that jumps is harder to hit, and motion pulls the eye off the drawing | Motion only shows what changed |
| Legends and tooltips over the data | The curve you need is under the box that explains it | Names, line samples and live values beside the chart |
| Only the happy case is drawn | Real work is half-finished, out of date or wrong most of the time | Every part has all its states |
| Content cut off at common sizes | For a beginner a hidden command does not exist | Tested at 1280 × 720 and at 200%, and the first window fits the screen |

## Habits to keep

| Practice | What it means for COYPU |
|---|---|
| Normal is quiet, colour means "look here" | Grey, black and one accent. Orange appears only at the element to check |
| Nothing overlaps, nothing blocks | Panels sit side by side. The map can be moved while a run is calculated |
| Two levels, no more | Everyday settings in view, rare ones behind one "Další" |
| Every command can be clicked or typed | One field takes a command, a station or a kilometre |
| A short toolbar before a big ribbon | One row with plain names, the rest by typing |
| Warn, and block only the impossible | A value outside the standard is accepted, marked and reported |
| Light and dark are equal, light is the default | Dark is for 3D and night work |
| Honest colour scales | Even steps, safe for colour blindness, no rainbow |
| Reachable by keyboard, big enough to hit | 24 px at least on the desktop, 44 px on touch |
| One source of values for all toolkits | Qt, Godot, web and Rust read the same file |

Sources: [research.md](research.md).
