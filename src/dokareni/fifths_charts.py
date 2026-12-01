"""Pie charts of the notes around the circle of fourths and fifths."""

from pathlib import Path

import matplotlib.pyplot as plt

from dokareni.chart_options import LABELS, PALETTES, parse_args

pie_nums = [1] * 12


def rotate(x):
    copy = [c for c in x[1:]]
    copy.append(x[0])
    return copy


def reorder_5ths(arr):
    new_arr = []
    times = 12
    step = 7
    for i in range(0, times * step, step):
        new_arr.append(arr[i % times])
    return new_arr


def main():
    args = parse_args(__doc__, default_palette="classic", default_labels="letters")
    style = args.style
    plt.style.use(style)
    out = Path("charts") / "fifths"
    out.mkdir(parents=True, exist_ok=True)
    notes_arr = reorder_5ths(LABELS[args.labels])
    notes_colors = reorder_5ths(PALETTES[args.palette])

    for i in range(12):
        plt.pie(pie_nums, labels=notes_arr, colors=notes_colors)
        plt.savefig(out / f"colorwheel_4ths_{i:02d}_{''.join(notes_arr)}_style{style}.jpg")
        plt.clf()
        notes_arr = rotate(notes_arr)
        notes_colors = rotate(notes_colors)

    notes_arr = list(reversed(notes_arr))
    notes_colors = list(reversed(notes_colors))

    for i in range(12):
        plt.pie(pie_nums, labels=notes_arr, colors=notes_colors)
        plt.savefig(out / f"colorwheel_5ths_{i:02d}_{''.join(notes_arr)}_style{style}.jpg")
        plt.clf()
        notes_arr = rotate(notes_arr)
        notes_colors = rotate(notes_colors)

    print(f"Charts written to {out}/")
