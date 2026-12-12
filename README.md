<div align="center">

<img src="https://raw.githubusercontent.com/marsian83/mars/main/mars/.local/share/mars/brand/mars-mark.svg" width="80" alt="The Mars mark: a rust-coloured planet">

# Mars tinted icons

**One-color app icons that take the colour of your Mars theme.**

![247 icons](https://img.shields.io/badge/icons-247-f47a4d)

Part of [Mars](https://github.com/marsian83/mars) · Website at [getmars.dev](https://getmars.dev)

<img src="preview.png" width="760" alt="Twenty of the icons in one colour: Zen, Spotify, Discord, Steam, Blender, Obsidian, Zed, Ghostty, OBS, GIMP, Inkscape, mpv, Telegram, Brave, LibreOffice, Bitwarden, Signal, VSCodium, Lutris and Krita">

</div>

Turn on **Settings › Apps › Icon color › Tinted** and Mars downloads this set the first time. Every app that has an icon here is drawn in the theme's colour, and it changes with the theme.

| Path | What it is |
|---|---|
| `icons/` | One SVG per app, named by its app id. 24 by 24, paths only, in `currentColor`. |
| `index.json` | Each icon's app ids, where it came from, and its license. |
| `icons.json` | The bundle Mars downloads. `python3 pack.py` makes it, so run that after any change. |

## Missing an app?

[Ask for its icon](https://github.com/marsian83/mars-tinted-icons/issues/new?title=Icon%20request%3A%20) with the app's name and a link to it, and we'll add it. You can also add it yourself: put the SVG in `icons/`, give it an entry in `index.json`, run `python3 pack.py` and open a pull request.

## Licenses

Each icon keeps its own license, listed in `index.json` and [CREDITS.md](CREDITS.md). Names and logos are trademarks of their owners, who don't sponsor or endorse this set.

Is one of these yours, and you'd like it removed or changed? [Open an issue](https://github.com/marsian83/mars-tinted-icons/issues) and we'll do it.
