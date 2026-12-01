"""Presets and command-line options shared by the chart commands.

To add a palette or a label set, add an entry below; it shows up in `--help` automatically.
Equally spaced colours can be picked with https://www.w3schools.com/colors/colors_picker.asp
"""

import argparse

from dokareni.base import notes_vec

# Built-in matplotlib styles that suit these pie charts (they mostly set background and text).
# Gallery: https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html
STYLES: dict[str, str] = {
    "dark_background": "black background, makes saturated colours pop",
    "default": "plain white background",
    "Solarize_Light2": "soft cream background, easy on the eyes",
    "classic": "old matplotlib look, white background, serif-ish text",
    "fivethirtyeight": "light grey background, bold text",
}
DEFAULT_STYLE = "dark_background"

# 12 colours each, in chromatic order starting at do.
# fmt: off
PALETTES: dict[str, list[str]] = {
    # pure RGB cycle starting at chartreuse (the note colours in base.py)
    "classic": [n.color for n in notes_vec],
    # RGB cycle starting at red, with toned-down primaries/secondaries
    "wheel": ["#dd0000", "#ff8000", "#dddd22", "#80ff00", "#00dd00", "#00ff80",
              "#22dddd", "#0080ff", "#0000dd", "#8000ff", "#dd22dd", "#ff0080"],
    # same as wheel, primaries/secondaries a bit darker
    "wheel-dark": ["#cc0000", "#ff8000", "#cccc33", "#80ff00", "#00cc00", "#00ff80",
                   "#33cccc", "#0080ff", "#0000cc", "#8000ff", "#cc33cc", "#ff0080"],
    # classic, desaturated towards grey #808080 (1 = slightly ... 3 = strongly)
    "muted-1": ["#80dd20", "#20dd20", "#20dd80", "#20dddd", "#2080dd", "#2020dd",
                "#8020dd", "#dd20dd", "#dd2080", "#dd2020", "#dd8020", "#dddd20"],
    "muted-2": ["#80bb40", "#40bb40", "#40bb80", "#40bbbb", "#4080bb", "#4040bb",
                "#8040bb", "#bb40bb", "#bb4080", "#bb4040", "#bb8040", "#bbbb40"],
    "muted-3": ["#809960", "#609960", "#609980", "#609999", "#608099", "#606099",
                "#806099", "#996099", "#996080", "#996060", "#998060", "#999960"],
    # RYB-style artist's colour wheel
    "ryk": ["#fe2712", "#fc600a", "#fb7902", "#fccc1a", "#fefe33", "#b2d732",
            "#66b032", "#347c98", "#0247fe", "#4424d6", "#8601af", "#c21460"],
}
# fmt: on

LABELS: dict[str, list[str]] = {
    "letters": [n.let for n in notes_vec],  # d k r n ...
    "syllables": [n.syl for n in notes_vec],  # do ka re ni ...
    "classical": [
        "do (C)",
        "ka",
        "re (D)",
        "ni",
        "mo (E)",
        "fa (F)",
        "ze",
        "si (G)",
        "po",
        "la (A)",
        "ve",
        "ti (B)",
    ],
}


def parse_args(
    description: str | None, default_palette: str, default_labels: str
) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=description, formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument("--palette", choices=PALETTES, default=default_palette, help="note colours")
    parser.add_argument("--labels", choices=LABELS, default=default_labels, help="note names")
    parser.add_argument("--style", choices=STYLES, default=DEFAULT_STYLE, help="matplotlib style")
    return parser.parse_args()
