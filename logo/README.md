# The COYPU logo

A coypu rises out of the rail. Blunt muzzle, long whiskers and orange teeth say which animal it is.
The whiskers are drawn like tracks that leave a turnout. Picture of everything: [design/Logo.png](../design/Logo.png).

## Which file

`<app>` is `speed`, `feeder`, `karto`, `builder`, `designer`, `cadastre` or `launcher`. `coypu` is the whole family.

| Use | File |
|---|---|
| App icon over 32 px, Launcher list | `icon/<app>.svg` |
| App icon at 32 and 24 px | `icon-small/<app>.svg` |
| App icon at 16 px | `icon-16/<app>.svg` |
| Header of a working window at 28 px, light and dark | `icon-window/<app>.svg`, `icon-window-on-dark/<app>.svg` |
| Logo of an app: badge with the name, on light and on dark ground | `name/<app>.svg`, `name-on-dark/<app>.svg` |
| Wide logo of the whole family: website, slides, title pages | `wide/coypu.svg`, `wide/coypu-on-dark.svg` |
| About window | `mark/head.svg`, `mark/head-on-dark.svg` |
| One colour, stamp, engraving, black print | `mark/head-black.svg`, `mark/badge-black.svg`, `wide/coypu-black.svg` |

Every file holds plain filled outlines: no masks, clipping, strokes or fonts. They look the same in Qt, browsers and print.

## Rules

- **Colour tells the apps apart, so the name stands beside the badge.** An icon alone is enough only where the system shows its name.
- **The wide logo is only for the whole family.** An app name on the rail makes it very long, and letters such as p and g cut through the rail.
- **Do not put the badge and the wide logo together.** They hold the same head.
- **Sizes:** badge at least 16 px, in print 5 mm. Up to 32 px, in print 10 mm, use the simple drawing: a larger eye, no nostrils, whiskers on one side only. At 16 px it has no whiskers. Badge with the name and wide logo at least 32 px high, in print 10 mm.
- **In the header of a window the name is text, not the logo.** Beside the badge stands COYPU in semi-bold and the name of the app in regular, both in the font of the interface.
- **Two drawings, not one inverted.** On light ground the head is dark and the muzzle light. On dark ground the head is light and a line marks the muzzle.
- **Orange teeth, `#F39A1E`,** belong to icons, website, print and the About window. In the header of a working window there is no orange, because orange there means a warning.
- **The colours of the icons are not colours for the interface.** Those are in `tokens/`. Two accents have the same value as a disc, but the user picks the accent, and it does not tell the apps apart.

## Proportions

One unit is the thickness of a letter stem.

| Part | Units |
|---|---|
| Capitals | 6 |
| Rail | 1 |
| Gap between letters and rail | 1 |
| Free space on every side | 3 |

The ear ends level with the capitals. In the badge with the name, the badge is twice as high as the capitals.

## Letters

COYPU is drawn for this logo and is not a font. Do not type it in the logo.
The name of the app beside it is IBM Plex Sans Regular (SIL Open Font License), with capitals of the same height.
The space is measured between the shapes of the letters, so the Y reaches over the O. In running text, COYPU is written in the font of the text.

## Colours

| App | Disc | Disc on dark ground |
|---|---|---|
| COYPU (family), COYPU Speed | `#1A4F9C` | `#3A7BD5` |
| COYPU Feeder | `#1B98C9` | the same |
| COYPU Karto | `#3C8C4A` | `#388E4A` |
| COYPU Builder | `#0F6067` | `#207E88` |
| COYPU Designer | `#7B3F14` | `#B56930` |
| COYPU Cadastre | `#C94A93` | the same |
| COYPU Launcher | `#17212B` | `#54606B` |

The head is white and the teeth are orange in all of them. Everything is already in the files.
A new app needs a disc with at least 3:1 against the white head, and it must stay apart from the others for people who are colour blind.

## Do not

- stretch, turn, mirror or outline the logo, or give it a shadow
- write the name of an app on the rail of the wide logo
- add hats, tools or other parts
- type COYPU in another font in place of the drawn letters

## Changing the drawing

The SVG files are generated. Change the scripts, never the files. Colours are at the top of `build.py`, the head is in `head.py`, the letters in `letters.py`.

```bash
pip install fonttools skia-pathops
```

```bash
python logo/build.py
```
