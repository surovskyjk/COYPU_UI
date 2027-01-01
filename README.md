# COYPU UI

The shared look of the COYPU family of railway engineering apps: values, logos, rules and screen designs.
COYPU is the name of the family. The apps are COYPU Speed, Feeder, Karto, Builder, Designer, Cadastre and Launcher.

Everything in one document: [manual/COYPU-manual.pdf](manual/COYPU-manual.pdf).

Each app is converted in its own series of pull requests. Start with [docs/handoff.md](docs/handoff.md).

| Folder | What it holds |
|---|---|
| `manual/` | The manual as one document, `COYPU-manual.pdf`. `build.py` puts it together from the other folders. |
| `tokens/` | `coypu.tokens.json` is the only place where colours and sizes are edited. `build.py` checks contrast and writes `dist/`. |
| `dist/` | Ready themes for Qt (Python), web and Tauri (CSS), Godot (GDScript) and Rust. Generated, never edited by hand. |
| `logo/` | The logo manual and all SVG files. Start with [logo/README.md](logo/README.md). |
| `fonts/` | IBM Plex Sans, original files, SIL Open Font License. |
| `web/` | [parts.html](web/parts.html): every part of the interface in every state. Open it in a browser and switch theme, accent, chart colours and size. `parts.css` holds the styles. |
| `icons/` | 56 line icons and, in `signs/`, 8 signs of a state as SVG, drawn by `build.py`. |
| `design/` | Pictures of the screens, the parts and the logo, and the screens as plain HTML, to measure sizes in a browser. For code copy the parts from `web/`. If a screen and a part differ, the part is right. [History.png](design/History.png) shows how COYPU got its look. |
| `docs/` | Principles, habits, language, linked drawings and models, sources, handoff, and the pages of the apps. |
| `examples/` | `qt_parts.py` shows all Qt widgets in one window, `godot/` the main controls in Godot. |

```bash
python tokens/build.py
```

```bash
python tokens/build.py --check
```

```bash
python icons/build.py
```

```bash
python logo/build.py
```

```bash
python manual/build.py --pdf
```

The first command writes `dist/`. The second only checks, and fails if `dist/` is out of date, so it suits CI. The next two draw the icons and the logo files again. The last one builds the manual and needs Chrome or Chromium. They need Python 3.10 or newer. Only `logo/build.py` needs two packages, see [logo/README.md](logo/README.md). On some computers the command is `python3`.

Code is under the MIT License. The font has its own licence in `fonts/OFL.txt`, which must travel with every app that ships it.
