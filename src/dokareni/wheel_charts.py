"""Pie charts of the chromatic wheel of notes."""

from pathlib import Path

import matplotlib.pyplot as plt

from dokareni.chart_options import LABELS, PALETTES, parse_args

pie_nums = [1] * 12


def rotate(x):
    copy = [c for c in x[1:]]
    copy.append(x[0])
    return copy


# for i in range(12):
#     plt.pie(pie_nums, labels=notes_arr, colors=notes_colors)
#     plt.savefig(f"colorwheel_reverse_{i:02d}_{''.join(notes_arr)}_style{style}.jpg")
#     plt.clf()
#     notes_arr = rotate(notes_arr)
#     notes_colors = rotate(notes_colors)


def main():
    args = parse_args(__doc__, default_palette="wheel", default_labels="syllables")
    style = args.style
    plt.style.use(style)
    out = Path("charts") / "wheel"
    out.mkdir(parents=True, exist_ok=True)
    notes_arr = list(reversed(LABELS[args.labels]))
    notes_colors = list(reversed(PALETTES[args.palette]))

    for i in range(12):
        plt.pie(pie_nums, labels=notes_arr, colors=notes_colors)
        plt.savefig(out / f"colorwheel_normal_{i:02d}_{''.join(notes_arr)}_style_{style}.jpg")
        plt.clf()
        notes_arr = rotate(notes_arr)
        notes_colors = rotate(notes_colors)

    print(f"Charts written to {out}/")
