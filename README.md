# Mars tinted icons

One-color app icons for [Mars](https://github.com/marsian83/mars). Mars downloads them the first
time someone turns on **Settings > Apps > Icon color > Tinted**.

- `icons/`: one SVG per app, named by app id. 24 x 24, paths only, `currentColor`.
- `index.json`: each icon's app ids, source and license.
- `icons.json`: what Mars downloads. Made by `python3 pack.py`; run it after any change.

## Licenses

Each icon keeps its own license, listed in `index.json` and [CREDITS.md](CREDITS.md). Names and
logos are trademarks of their owners, who don't sponsor or endorse this set.

Is one of these yours, and you'd like it removed or changed? Open an issue and we'll do it.
