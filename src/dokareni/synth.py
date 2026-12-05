"""Synthesised piano-like notes, an alternative to the bundled mp3 samples.

Example:

    from dokareni.base import Note, notes
    from dokareni.synth import play_chord, play_note

    play_note(Note.d)                  # do, middle octave
    play_note(Note.l, octave=3)        # la, one octave lower
    play_note(Note.s, seconds=0.3)     # si, short
    play_chord(notes("dms"))           # do major chord
    play_note(Note.d, instrument="piano")  # see INSTRUMENTS
"""

from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass

import numpy as np
import numpy.typing as npt
import sounddevice as sd

from dokareni.base import Note

SAMPLE_RATE = 44_100  # samples per second (CD quality)
A4_HZ = 440.0  # concert pitch: la in octave 4

NOTE_SECONDS = 0.6
CHORD_SECONDS = 1.2

EDGE_SECONDS = 0.01  # 10 ms fade in/out so notes start and stop without a click


@dataclass(frozen=True)
class Instrument:
    """What makes a note sound like a given instrument."""

    # (multiple of the pitch, relative loudness): the overtones give each instrument its colour
    harmonics: tuple[tuple[int, float], ...]
    decay: float  # how fast the sound fades out; 0 = holds steady (organ), higher = shorter
    # Realism extras, mainly for the piano (0 = off):
    partial_decay: float = 0.0  # higher overtones fade faster: bright attack, mellow tail
    inharmonicity: float = 0.0  # stiff strings push upper overtones slightly sharp
    detune_cents: float = 0.0  # each note is 2 slightly detuned strings -> gentle beating
    hammer: float = 0.0  # loudness of a short noise "thump" when the note starts
    volume: float = 0.5  # overall loudness; 1.0 = full scale


INSTRUMENTS = {
    "basic": Instrument(harmonics=((1, 1.0), (2, 0.5), (3, 0.25), (4, 0.12)), decay=3.0),
    "sine": Instrument(harmonics=((1, 1.0),), decay=2.0),  # pure, flute-like
    "organ": Instrument(
        harmonics=((1, 1.0), (2, 0.8), (3, 0.6), (4, 0.4), (6, 0.3), (8, 0.2)), decay=0.0
    ),
    "pluck": Instrument(  # guitar-like: bright, then quickly mellow
        harmonics=tuple((n, 1 / n) for n in range(1, 9)), decay=4.0, partial_decay=1.5
    ),
    "piano": Instrument(  # closest to a real piano
        harmonics=((1, 1.0), (2, 0.6), (3, 0.4), (4, 0.25), (5, 0.2), (6, 0.12), (7, 0.08)),
        decay=1.5,
        partial_decay=0.8,
        inharmonicity=0.0004,
        detune_cents=1.5,
        hammer=0.05,
    ),
}
DEFAULT_INSTRUMENT = "basic"


def frequency(note: Note, octave: int = 4) -> float:
    """Pitch in Hz. Octaves are numbered like piano keys: Note.d in octave 4 is middle C."""
    semitones_from_a4 = note.num - Note.l.num + 12 * (octave - 4)
    return A4_HZ * 2 ** (semitones_from_a4 / 12)


def render(
    freqs: Sequence[float], seconds: float, instrument: str = DEFAULT_INSTRUMENT
) -> npt.NDArray[np.float32]:
    """Mix the pitches into one mono waveform with values in [-1, 1]."""
    if not freqs:
        raise ValueError("need at least one frequency")
    inst = INSTRUMENTS[instrument]
    t = np.arange(int(SAMPLE_RATE * seconds)) / SAMPLE_RATE  # time of each sample, in seconds
    strings = (-inst.detune_cents, inst.detune_cents) if inst.detune_cents else (0.0,)

    wave = np.zeros_like(t)
    for f in freqs:
        for cents in strings:
            string_f = f * 2 ** (cents / 1200)  # 100 cents = 1 semitone
            for multiple, loudness in inst.harmonics:
                partial_f = string_f * multiple * np.sqrt(1 + inst.inharmonicity * multiple**2)
                fade = np.exp(-(inst.decay + inst.partial_decay * (multiple - 1)) * t)
                wave += loudness * fade * np.sin(2 * np.pi * partial_f * t)
    peak = len(freqs) * len(strings) * sum(loudness for _, loudness in inst.harmonics)
    wave /= peak  # loudest possible sum -> 1, so chords never distort
    wave *= inst.volume

    if inst.hammer:
        noise = np.random.default_rng().uniform(-1, 1, t.size)
        wave += inst.hammer * noise * np.exp(-t / 0.005)  # 5 ms thump

    edges = np.clip(np.minimum(t, seconds - t) / EDGE_SECONDS, 0, 1)
    return np.clip(wave * edges, -1, 1).astype(np.float32)


def play_note(
    note: Note, octave: int = 4, seconds: float = NOTE_SECONDS, instrument: str = DEFAULT_INSTRUMENT
) -> None:
    """Play one note and wait until it has finished."""
    _play(render([frequency(note, octave)], seconds, instrument))


def play_chord(
    notes: Iterable[Note],
    octave: int = 4,
    seconds: float = CHORD_SECONDS,
    instrument: str = DEFAULT_INSTRUMENT,
) -> None:
    """Play several notes at the same time and wait until they have finished."""
    _play(render([frequency(n, octave) for n in notes], seconds, instrument))


def _click() -> npt.NDArray[np.float32]:
    """15 ms burst of noise: no clear pitch, so it gives no reference for the next note."""
    t = np.arange(int(SAMPLE_RATE * 0.015)) / SAMPLE_RATE
    noise = np.random.default_rng().uniform(-1, 1, t.size)
    return (0.5 * noise * np.exp(-t / 0.003)).astype(np.float32)


def _square(freq: float, seconds: float) -> npt.NDArray[np.float32]:
    """Retro, harsh square wave that fades out."""
    t = np.arange(int(SAMPLE_RATE * seconds)) / SAMPLE_RATE
    return (0.3 * np.sign(np.sin(2 * np.pi * freq * t)) * np.exp(-8 * t)).astype(np.float32)


def _tones(spec: str, seconds: float) -> npt.NDArray[np.float32]:
    """Quick piano-like notes one after another, e.g. "d6 s6" (letter + octave)."""
    return np.concatenate(
        [render([frequency(Note[s[0]], int(s[1:]))], seconds) for s in spec.split()]
    )


# Short sound effects, e.g. for correct / wrong answers. The pitched ones sit in octaves 6-7,
# well above the quiz notes, so they are hard to use as a reference for the next note.
EFFECTS: dict[str, Callable[[], npt.NDArray[np.float32]]] = {
    "ding": lambda: _tones("s6", 0.35),  # one bright high note
    "chime": lambda: _tones("d6 s6", 0.12),  # rising fifth
    "coin": lambda: np.concatenate([_square(frequency(Note.s, 6), 0.07),  # default "correct"
                                    _square(frequency(Note.d, 7), 0.25)]),  # retro arcade
    "sparkle": lambda: _tones("d6 m6 s6 d7", 0.06),  # fast rising arpeggio
    "click": _click,  # unpitched tick
    "buzz": lambda: _square(70, 0.25),  # low and harsh: "wrong"
}  # fmt: skip


EFFECT_VOLUME = 0.10  # effects are played quieter than notes; 1.0 = full volume


def play_effect(name: str) -> None:
    """Play a short sound effect by name (see EFFECTS)."""
    _play(EFFECTS[name]() * EFFECT_VOLUME)


def _play(samples: npt.NDArray[np.float32]) -> None:
    sd.play(samples, SAMPLE_RATE, blocking=True)
