# COYPU Launcher

Picture: `design/Launcher.png`.

- **What stands at the start is not decided yet.** Draw both proposals with real content and let the maintainer approve one.
- **Proposal 1, the last project**, as in the picture: the project with one filled button, then the tools in the order of the work, on one line.
- **Proposal 2, a railway map** with real lines. It can be switched between all lines and only those of the projects on this computer, so that everybody builds a railway map of their own. A click on a line opens its project. It needs a source of the lines with a licence, a simplified drawing for the small scale, and an empty state for the first day.
- The list of tools is the part "List with actions". A tool with an update can still be started. Tools outside the main line stand below it.
- What only looks like data goes away: the drawn network that belongs to no real line, the station clock, the departure times and the train numbers for tools.
- Light and dark, like the rest of the family, instead of dark only. The yellow accent goes, because yellow and orange now mean "check this".
- The tool for cant and speed is called COYPU Speed.
- There is a side menu, so there is no header. The badge and the name stand at the top of the menu, which is 208 px wide. Karto and other apps without a ribbon do the same.
- Keep: SHA-256 checks, no account, no tracking, said in plain words. Keep Projects, Files, Guides and the Academy as they are in structure.
- Guides keep their done marks. Use the same drawing as the workflow in COYPU Speed.
- `src/styles/main.css` should import `dist/coypu.css`. `src/assets/logo.svg`, the logo in the menu, becomes `logo/icon-window/launcher.svg`, and in the dark theme `logo/icon-window-on-dark/launcher.svg`. The icon of the program itself is `logo/icon/launcher.svg`.

