"""Quiz: hear a note, name it. Answer with letter or syllable, optionally the octave: s, si, s4.

Start simple: `uv run dokareni.quiz_pitch --notes dl --octaves 3 4`.
Start adding more notes and octaves slowly.

Or `ds`. Then add `dms`. Then `dmsl` and `drmsl`.
I'm already doing quite well on this on first day.
"""

import argparse
import random
from collections.abc import Sequence

from dokareni.base import Note, notes, pnote
from dokareni.synth import DEFAULT_INSTRUMENT, INSTRUMENTS, play_effect, play_note

OCTAVES = (3, 4, 5)
INTRO_SECONDS = 0.3  # length of each note in the intro
NAMES = {n.let: n for n in Note} | {n.syl: n for n in Note}


def parse(answer: str) -> tuple[Note | None, int | None]:
    """'s' -> (Note.s, None), 'si4' -> (Note.s, 4), unknown name -> (None, ...)."""
    name = answer.rstrip("0123456789")
    octave = int(answer[len(name) :]) if len(name) < len(answer) else None
    return NAMES.get(name), octave


def note_letters(letters: str) -> list[Note]:
    """argparse type for --notes: 'dmp' -> [Note.d, Note.m, Note.p]."""
    try:
        pool = notes(letters)
    except KeyError as e:
        raise argparse.ArgumentTypeError(f"unknown note letter {e}, use dkrnmfzsplvt") from None
    if not pool:
        raise argparse.ArgumentTypeError("give at least one note letter")
    return pool


def ask(
    pool: Sequence[Note], octaves: Sequence[int], instruments: Sequence[str] = (DEFAULT_INSTRUMENT,)
) -> bool:
    """Ask one question; return whether the answer was correct."""
    note, octave = random.choice(pool), random.choice(octaves)
    instrument = random.choice(instruments)  # replays keep the same instrument
    play_note(note, octave, instrument=instrument)
    while not (answer := input(" ? ").strip().lower()):  # empty answer (Enter) = replay
        play_note(note, octave, instrument=instrument)

    guess, guess_octave = parse(answer)
    correct = guess is note and guess_octave in (None, octave)
    reveal = f"{pnote(note)} {note.syl}{octave}" + (
        f" ({instrument})" if len(instruments) > 1 else ""
    )
    print(f"    Correct :) {reveal}" if correct else f"    Actually, {reveal}")
    return correct


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--notes", type=note_letters, default=list(Note), help="note letters to ask, e.g. dmp"
    )
    parser.add_argument(
        "--octaves", type=int, nargs="+", choices=range(1, 8), default=OCTAVES, metavar="N",
        help="octaves to ask, 1-7 (default: 3 4 5)",
    )  # fmt: skip
    parser.add_argument(
        "--instrument", nargs="+", choices=[*INSTRUMENTS, "all"], default=[DEFAULT_INSTRUMENT],
        metavar="NAME", help=f"sound of the notes: {', '.join(INSTRUMENTS)} (default"
        f" {DEFAULT_INSTRUMENT}). Several, or 'all', = a random one per question",
    )  # fmt: skip
    parser.add_argument(
        "--no-feedback", action="store_true", help="no coin/buzz sound after each answer"
    )
    parser.add_argument(
        "--no-intro", action="store_true", help="don't play the notes once before the quiz"
    )
    args = parser.parse_args()
    instruments = list(INSTRUMENTS) if "all" in args.instrument else args.instrument

    if not args.no_intro:  # quick reference: the notes in the given order, then back
        up = list(dict.fromkeys(args.notes))  # drop repeats, keep order
        for note in up + up[-2::-1]:  # d r m -> d r m r d
            print(f"{pnote(note)}", end=" ", flush=True)
            play_note(note, seconds=INTRO_SECONDS, instrument=instruments[0])
        print()

    print("---- Name the note (e.g. s, si or s4; Enter = replay) ----")
    correct = total = 0
    try:
        while True:
            ok = ask(args.notes, args.octaves, instruments)
            if not args.no_feedback:
                play_effect("coin" if ok else "buzz")
            correct += ok
            total += 1
    except (EOFError, KeyboardInterrupt):  # Ctrl+D / Ctrl+C
        percent = f" ({correct / total:.0%})" if total else ""
        print(f"\nBye! {correct}/{total} correct{percent}")


if __name__ == "__main__":
    main()
