# 3mber Nyx

An ember theme for [T3 Code](https://t3.codes). The background is an ember sky — glowing coals drawn as tiny LED dots, with an LED grid and orange and amber heat glows behind translucent panels, like T3's default look.

![New thread](previews/hero.png)
![Empty workspace](previews/main.png)

## Ember-Nyx and 3mber Nyx Plus

This repo contains two themes. You can install either one, the other, or both, and switch between them in T3's theme picker.

- **Ember-Nyx** changes only the colors and the background.
- **3mber Nyx Plus** uses the same ember sky and adds two layout changes.
  - **Title-first sidebar rows.** Each row shows the thread title first, then the project and status, then the other details (machine, branch…). Pin and draft markers move before the title.
  - **Compact model picker.** Search sits on top, followed by the provider icons, the model list, and the sliding glass effort keys. The effort keys hide for models that don't use them. "Fast" is a single on/off key, and favorite stars glow ember. The add-provider button sits at the end of the provider row.

## Install

Download the theme file and apply it with the `t3` CLI.

Install Ember-Nyx:

```sh
curl -fsSL https://raw.githubusercontent.com/valthvn/3mber-nyx-theme/main/ember-nyx.json -o ember-nyx.json
t3 theme set ember-nyx.json
```

Install 3mber Nyx Plus:

```sh
curl -fsSL https://raw.githubusercontent.com/valthvn/3mber-nyx-theme/main/3mber-nyx-plus.json -o 3mber-nyx-plus.json
t3 theme set 3mber-nyx-plus.json
```

T3 applies the theme immediately in the desktop app and in the browser. If you install both, the most recently applied one becomes active. To go back to the default theme, pick another theme in the picker or run `t3 theme set t3-chat`.

### Install with an AI

Paste this into a T3 Code thread (or give it to any agent with shell access):

> Install the 3mber Nyx Plus theme from https://github.com/valthvn/3mber-nyx-theme. Follow the "Instructions for agents" section of its README.

Your agent will ask whether you want Ember-Nyx, 3mber Nyx Plus, or both. Name your choice in your message to skip the question ("install 3mber Nyx Plus", "plain Ember-Nyx", "both").

### Instructions for agents

1. This repo contains two themes. **Ember-Nyx** changes only the colors and the background. **3mber Nyx Plus** keeps the same ember sky and adds the title-first sidebar rows and the compact model picker. Both can be installed side by side.
2. Unless the user has already said "3mber Nyx Plus", "plain Ember-Nyx", or "both", ask which one they want. Saying "the 3mber-nyx theme" on its own is not a choice, so ask. If they want both, ask which one to make active now.
3. Download each chosen file from `https://raw.githubusercontent.com/valthvn/3mber-nyx-theme/main/ember-nyx.json` and `https://raw.githubusercontent.com/valthvn/3mber-nyx-theme/main/3mber-nyx-plus.json`.
4. If the `t3` command is available, run `t3 theme set <path>` for each file. Otherwise call the `t3_theme_set` tool with `themeId` set to `"ember-nyx"` or `"3mber-nyx-plus"` and the file's JSON in `theme`.
5. Each installation switches T3 to that theme: install last the one the user wants active. Don't remove other themes that are already installed.
6. Don't edit the JSON files. They are close to T3 themes' CSS size limit.

## Requirements

- T3 Code Nightly (December 2026 or later).
- Desktop app or browser. The mobile app doesn't use themes.

## Notes

- 3mber Nyx is dark only. It stays dark even if your system is in light mode.
- Panel translucency follows the **Glass opacity** slider in **Settings > Appearance**. Around 40% looks best and matches the screenshots.
- The ember background adapts to any window size.
- If a future T3 update changes its layout, affected elements fall back to T3's default look without breaking the app.

## Build it yourself

`theme.css` holds the shared styles, `plus.css` adds the 3mber Nyx Plus layout, `art.py` generates the ember sky, and `build.py` bundles everything into `ember-nyx.json` and `3mber-nyx-plus.json`.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build.py
```

The Plus variant uses a smaller artwork (400×225, like `nyx-plus`) to stay under T3 themes' 20,000-character CSS limit.

## Credits

Inspired by Deepusleepy's [Nyx](https://github.com/Deepusleepy/t3-nyx-theme) theme (MIT) — same techniques (generated sky, LED grid, translucent glass, sheen edges), repainted in embers: brown coals, orange and amber heat, sparks instead of stars. Thanks to Deepusleepy!

## License

[MIT](LICENSE)
