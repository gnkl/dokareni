"""Synthesised piano-like notes, an alternative to the bundled mp3 samples.

Needs the optional `audio` extra: `uv sync --extra audio`.

    from dokareni.base import Note, notes
    from dokareni.synth import play_chord, play_note

    play_note(Note.d)                  # do, middle octave
    play_note(Note.l, octave=3)        # la, one octave lower
    play_note(Note.s, seconds=0.3)     # si, short
    play_chord(notes("dms"))           # do major chord
"""

from collections.abc import Iterable, Sequence

import numpy as np
import numpy.typing as npt
import sounddevice as sd

from dokareni.base import Note

SAMPLE_RATE = 44_100  # samples per second (CD quality)
A4_HZ = 440.0  # concert pitch: la in octave 4

NOTE_SECONDS = 0.6
CHORD_SECONDS = 1.2

# (multiple of the pitch, relative loudness): weaker overtones make it sound less like a beep
HARMONICS = ((1, 1.0), (2, 0.5), (3, 0.25), (4, 0.12))
DECAY = 3.0  # how fast the sound fades out, like a struck string; higher = shorter
EDGE_SECONDS = 0.01  # 10 ms fade in/out so notes start and stop without a click


def frequency(note: Note, octave: int = 4) -> float:
    """Pitch in Hz. Octaves are numbered like piano keys: Note.d in octave 4 is middle C."""
    semitones_from_a4 = note.num - Note.l.num + 12 * (octave - 4)
    return A4_HZ * 2 ** (semitones_from_a4 / 12)


def render(freqs: Sequence[float], seconds: float) -> npt.NDArray[np.float32]:
    """Mix the pitches into one mono waveform with values in [-1, 1]."""
    if not freqs:
        raise ValueError("need at least one frequency")
    t = np.arange(int(SAMPLE_RATE * seconds)) / SAMPLE_RATE  # time of each sample, in seconds

    wave = np.zeros_like(t)
    for f in freqs:
        for multiple, loudness in HARMONICS:
            wave += loudness * np.sin(2 * np.pi * f * multiple * t)

    fade = np.exp(-DECAY * t)
    edges = np.clip(np.minimum(t, seconds - t) / EDGE_SECONDS, 0, 1)
    peak = len(freqs) * sum(loudness for _, loudness in HARMONICS)  # loudest possible sum
    return (wave * fade * edges / peak).astype(np.float32)


def play_note(note: Note, octave: int = 4, seconds: float = NOTE_SECONDS) -> None:
    """Play one note and wait until it has finished."""
    _play(render([frequency(note, octave)], seconds))


def play_chord(notes: Iterable[Note], octave: int = 4, seconds: float = CHORD_SECONDS) -> None:
    """Play several notes at the same time and wait until they have finished."""
    _play(render([frequency(n, octave) for n in notes], seconds))


def _play(samples: npt.NDArray[np.float32]) -> None:
    sd.play(samples, SAMPLE_RATE, blocking=True)
