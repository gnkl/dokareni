import shutil
import subprocess
import sys
from enum import Enum
from importlib.resources import files

# play background C note with this video: https://www.youtube.com/watch?v=OEEKE3wY9Yk&ab_channel=HealingVibrations


class Note(Enum):
    """The 12 dokareni notes, in order. The member name is the note letter.

    Note.d.color      -> "#80ff00"
    Note["s"]         -> Note.s       (look up by letter)
    Note.from_num(7)  -> Note.s       (look up by semitone number, wraps: 19 -> s)
    list(Note)        -> all 12, do .. ti
    """

    syl: str  # syllable, e.g. "do"
    num: int  # semitones above do, 0-11 (also the enum value)
    color: str  # hex colour, e.g. "#80ff00"
    color_name: str  # e.g. "chartreuse"
    mp3_name: str  # piano sample prefix, e.g. "Db"
    full_name: str  # classical name, e.g. "C#/Db"

    # fmt: off
    #   syl   num  color      color_name     mp3   full_name
    d = ("do", 0,  "#80ff00", "chartreuse",  "C",  "C")
    k = ("ka", 1,  "#00ff00", "green",       "Db", "C#/Db")
    r = ("re", 2,  "#00ff80", "springgreen", "D",  "D")
    n = ("ni", 3,  "#00ffff", "cyan",        "Eb", "D#/Eb")
    m = ("mo", 4,  "#0080ff", "azure",       "E",  "E")
    f = ("fa", 5,  "#0000ff", "blue",        "F",  "F")
    z = ("ze", 6,  "#8000ff", "violet",      "Gb", "F#/Gb")
    s = ("si", 7,  "#ff00ff", "magenta",     "G",  "G")
    p = ("po", 8,  "#ff0080", "rose",        "Ab", "G#/Ab")
    l = ("la", 9,  "#ff0000", "red",         "A",  "A")  # noqa: E741 - note name
    v = ("ve", 10, "#ff8000", "orange",      "Bb", "A#/Bb")
    t = ("ti", 11, "#ffff00", "yellow",      "B",  "B")
    # fmt: on

    def __new__(
        cls, syl: str, num: int, color: str, color_name: str, mp3_name: str, full_name: str
    ) -> "Note":
        obj = object.__new__(cls)
        obj._value_ = num
        obj.syl, obj.num, obj.color = syl, num, color
        obj.color_name, obj.mp3_name, obj.full_name = color_name, mp3_name, full_name
        return obj

    @classmethod
    def from_num(cls, num: int) -> "Note":
        """The note `num` semitones above do, wrapping around the octave."""
        return list(cls)[num % len(cls)]

    @property
    def let(self) -> str:
        """The note letter, e.g. "d"."""
        return self.name


N_NOTES = len(Note)


def notes(letters: str = "dkrnmfzsplvt") -> list[Note]:
    """Notes from their letters, e.g. notes("dmp") -> [Note.d, Note.m, Note.p].

    Whitespace is ignored, so notes("dmp kfl") works. No argument gives all 12 in order.
    """
    return [Note[c] for c in letters if not c.isspace()]


_PLAYER = shutil.which("afplay")  # macOS only; None elsewhere
_warned_no_audio = False


def play_note(note: Note, lvl: int = 4) -> None:
    global _warned_no_audio
    if _PLAYER is None:
        if not _warned_no_audio:
            print("(audio disabled: `afplay` not found, macOS only)", file=sys.stderr)
            _warned_no_audio = True
        return
    filepath = files("dokareni") / "data" / "piano-mp3" / f"{note.mp3_name}{lvl}.mp3"
    subprocess.run([_PLAYER, str(filepath)], check=False)


# printable format for note (using the color)
def pnote(note: Note) -> str:
    rd, gr, bl = tuple(int(note.color[i : i + 2], 16) for i in (1, 3, 5))  # hex to rgb convert
    # return f'\033[38;2;{rd};{gr};{bl}m{note.let}\033[0m' # foreground color
    # return f'\033[48;2;{rd};{gr};{bl}m{note.let}\033[0m' # background color
    return f"\033[38;2;0;0;0m\033[48;2;{rd};{gr};{bl}m{note.let}\033[0m"  # foreground and background color, letter print
