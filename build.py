import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from art import Sky, build_art_data_url

ROOT = Path(__file__).parent
CSS_LIMIT = 20_000


@dataclass(frozen=True)
class Theme:
    id: str
    name: str
    sources: tuple[str, ...]
    sky: Sky
    plus_pressed: str
    colors: dict


COLORS_PURE = {
    "canvas": "oklch(0.152 0.013 40)",
    "chrome": "oklch(0.152 0.013 40)",
    "toolbar": "oklch(0.152 0.013 40)",
    "toolbarForeground": "oklch(0.945 0.012 60)",
    "toolbarBorder": "oklch(0.945 0.012 60 / 9%)",
    "toolbarControl": "oklch(0.21 0.017 45)",
    "toolbarControlForeground": "oklch(0.945 0.012 60)",
    "toolbarControlHover": "oklch(0.255 0.02 46)",
    "surfaceRaised": "oklch(0.21 0.017 45)",
    "text": "oklch(0.945 0.012 60)",
    "surface": "oklch(0.21 0.017 45)",
    "surfaceOverlay": "oklch(0.21 0.017 45)",
    "messageAction": "oklch(0.685 0.148 50.8)",
    "secondary": "oklch(0.945 0.012 60 / 4%)",
    "secondaryForeground": "oklch(0.945 0.012 60)",
    "muted": "oklch(0.185 0.015 44)",
    "mutedForeground": "oklch(0.71 0.022 52)",
    "placeholder": "oklch(0.71 0.022 52)",
    "secondaryLabel": "oklch(0.66 0.02 50)",
    "iconMuted": "oklch(0.71 0.022 52)",
    "accentSurface": "oklch(0.255 0.02 46)",
    "accentSurfaceForeground": "oklch(0.96 0.01 62)",
    "messageSurface": "oklch(0.255 0.02 46)",
    "messageForeground": "oklch(0.945 0.012 60)",
    "update": "oklch(0.685 0.148 50.8)",
    "updateForeground": "oklch(0.685 0.148 50.8)",
    "border": "oklch(0.945 0.012 60 / 9%)",
    "input": "oklch(0.945 0.012 60 / 14%)",
    "focus": "oklch(0.685 0.148 50.8)",
    "sidebar": "oklch(0.178 0.015 43)",
    "sidebarForeground": "oklch(0.945 0.012 60)",
    "sidebarMutedForeground": "oklch(0.7 0.022 52)",
    "sidebarControlSurface": "oklch(0.185 0.015 44)",
    "sidebarBorder": "oklch(0.945 0.012 60 / 9%)",
    "codeForeground": "oklch(0.945 0.012 60)",
    "terminalBackground": "oklch(0.152 0.013 40)",
    "terminalForeground": "oklch(0.945 0.012 60)",
    "terminalCursor": "rgb(232 184 120)",
    "terminalSelectionBackground": "rgb(232 160 84 / 28%)"
}

COLORS_PLUS = {
    "canvas": "oklch(0.152 0.013 40)",
    "chrome": "oklch(0.152 0.013 40)",
    "toolbar": "oklch(0.152 0.013 40)",
    "toolbarForeground": "oklch(0.945 0.012 60)",
    "toolbarBorder": "oklch(0.945 0.012 60 / 9%)",
    "toolbarControl": "oklch(0.21 0.017 45)",
    "toolbarControlForeground": "oklch(0.945 0.012 60)",
    "toolbarControlHover": "oklch(0.255 0.02 46)",
    "surfaceRaised": "oklch(0.21 0.017 45)",
    "text": "oklch(0.945 0.012 60)",
    "surface": "oklch(0.21 0.017 45)",
    "surfaceOverlay": "oklch(0.21 0.017 45)",
    "messageAction": "oklch(0.685 0.148 50.8)",
    "secondary": "oklch(0.945 0.012 60 / 4%)",
    "secondaryForeground": "oklch(0.945 0.012 60)",
    "muted": "oklch(0.185 0.015 44)",
    "mutedForeground": "oklch(0.71 0.022 52)",
    "placeholder": "oklch(0.71 0.022 52)",
    "secondaryLabel": "oklch(0.66 0.02 50)",
    "iconMuted": "oklch(0.71 0.022 52)",
    "accentSurface": "oklch(0.255 0.02 46)",
    "accentSurfaceForeground": "oklch(0.96 0.01 62)",
    "messageSurface": "oklch(0.255 0.02 46)",
    "messageForeground": "oklch(0.945 0.012 60)",
    "update": "oklch(0.685 0.148 50.8)",
    "updateForeground": "#ffb37a",
    "border": "oklch(0.945 0.012 60 / 9%)",
    "input": "oklch(0.945 0.012 60 / 14%)",
    "focus": "oklch(0.685 0.148 50.8)",
    "sidebar": "oklch(0.178 0.015 43)",
    "sidebarForeground": "oklch(0.945 0.012 60)",
    "sidebarMutedForeground": "oklch(0.7 0.022 52)",
    "sidebarControlSurface": "oklch(0.185 0.015 44)",
    "sidebarBorder": "oklch(0.945 0.012 60 / 9%)",
    "codeForeground": "oklch(0.945 0.012 60)",
    "terminalBackground": "oklch(0.152 0.013 40)",
    "terminalForeground": "oklch(0.945 0.012 60)",
    "terminalCursor": "rgb(232 184 120)",
    "terminalSelectionBackground": "rgb(232 160 84 / 28%)",
    "id": "ember-nyx",
    "label": "Ember-Nyx",
    "appearance": "dark",
    "textMuted": "oklch(0.71 0.022 52)",
    "accent": "#d97e33",
    "accentForeground": "#1d0f08",
    "error": "#fb414a",
    "errorForeground": "#ff6467",
    "errorSurface": "#301214",
    "warning": "#fe9a00",
    "warningForeground": "#ffb900",
    "warningSurface": "#312108",
    "updateSurface": "#2a1608",
    "messageActionForeground": "#fff3e2",
    "messageActionHover": "#f59e4c",
    "codeBackground": "#170b06",
    "searchMatchBackground": "#8c6c1f",
    "searchMatchForeground": "#f5f5f5",
    "searchMatchActiveBackground": "#eea52b",
    "searchMatchActiveForeground": "#21180a",
    "sidebarRowHover": "#1d1109",
    "sidebarRowActive": "#241507",
    "sidebarRowSelected": "#170b06",
    "terminalSelection": "#e8a05447",
    "terminalScrollbar": "#2e1c11",
    "terminalScrollbarHover": "#453014"
}

THEMES = (
    Theme(
        "ember-nyx",
        "Ember-Nyx",
        ("theme.css",),
        Sky(480, 270, seed=20261211, speckles=True),
        "",
        COLORS_PURE,
    ),
    Theme(
        "3mber-nyx-plus",
        "3mber Nyx Plus",
        ("theme.css", "plus.css"),
        Sky(400, 225, seed=20261211, speckles=True),
        ",[data-model-picker-sidebar] [aria-pressed=true]",
        COLORS_PLUS,
    ),
)

SHORT_VARIABLES = {
    "--ember-key-glow": "--kg",
    "--ember-key-rim": "--kr",
    "--ember-key": "--k",
    "--ember-art-width": "--w",
    "--ember-sheen-edge": "--s",
    "--ember-grid": "--g",
    "--ember-dot": "--d",
    "--ember-art": "--a",
    "--ember-sky": "--b",
    "--ember-shine": "--h",
}


def minify(css: str) -> str:
    strings: list[str] = []

    def stash(match: re.Match) -> str:
        strings.append(match.group(0))
        return f"\x00{len(strings) - 1}\x00"

    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r'="([A-Za-z_][\w-]*)"\]', r"=\1]", css)
    css = re.sub(r'"[^"]*"|url\(data:[^)]*\)', stash, css)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)
    css = re.sub(r":\s+", ":", css)
    css = re.sub(r"\s*!important", "!important", css)
    css = re.sub(r" ([*/]) ", r"\1", css)
    css = css.replace(";}", "}")
    css = re.sub(r"\btransparent\b", "#0000", css)
    css = re.sub(r"#([0-9a-f])\1([0-9a-f])\2([0-9a-f])\3(([0-9a-f])\5)?\b", lambda m: "#" + m.group(1) + m.group(2) + m.group(3) + (m.group(5) or ""), css, flags=re.I)
    css = re.sub(r"\s*([<>])\s*", r"\1", css)
    css = re.sub(r"(?<![\w.])0\.(\d)", r".\1", css)
    for long_name in sorted(SHORT_VARIABLES, key=len, reverse=True):
        css = css.replace(long_name, SHORT_VARIABLES[long_name])
    css = re.sub(r"(?<=[{};,])&(?: |(?=>))", "", css)
    css = re.sub(r"\x00(\d+)\x00", lambda m: strings[int(m.group(1))], css)
    return css.strip()


def build(theme: Theme) -> dict:
    css = minify("\n".join((ROOT / source).read_text() for source in theme.sources))
    css = (
        css.replace("__PLUS_PRESSED__", theme.plus_pressed)
        .replace("__ART_WIDTH__", str(theme.sky.width))
        .replace("__ART__", build_art_data_url(theme.sky))
    )
    if len(css) > CSS_LIMIT:
        sys.exit(f"{theme.id} css is {len(css)} characters; T3 accepts at most {CSS_LIMIT}")
    return {"version": 1, "name": theme.name, "appearance": "dark", "colors": theme.colors, "css": css}


if __name__ == "__main__":
    for theme in THEMES:
        built = build(theme)
        out = ROOT / f"{theme.id}.json"
        out.write_text(json.dumps(built, indent=2) + "\n")
        print(f"{out.name}: {len(built['css'])} css characters")
