# Scales to practice (from do)

Drill any scale by ear with the pitch quiz, using its letters:

```bash
uv run dokareni-pitch --notes drmsl --octaves 4
```

Degrees are relative to the major scale (`b3` = a semitone below the major 3rd, `#4` = above the 4th).

Suggested order: the pentatonics first (5 notes), then major and minor, then the modes.

## Basic scales

| Scale | Tones | Semitones | Degrees | Dokareni | Sound |
|---|---|---|---|---|---|
| Major pentatonic | 5 | 0 2 4 7 9 | 1 2 3 5 6 | `d r m s l` | folk, happy, no clashes |
| Minor pentatonic | 5 | 0 3 5 7 10 | 1 b3 4 5 b7 | `d n f s v` | rock / blues riffs |
| Major (ionian) | 7 | 0 2 4 5 7 9 11 | 1 2 3 4 5 6 7 | `d r m f s l t` | bright, "do-re-mi" |
| Natural minor (aeolian) | 7 | 0 2 3 5 7 8 10 | 1 2 b3 4 5 b6 b7 | `d r n f s p v` | sad, dark |

## Western scales

| Scale | Tones | Semitones | Degrees | Dokareni | Sound |
|---|---|---|---|---|---|
| Harmonic minor | 7 | 0 2 3 5 7 8 11 | 1 2 b3 4 5 b6 7 | `d r n f s p t` | Middle Eastern / classical (`p`→`t` gap) |
| Melodic minor | 7 | 0 2 3 5 7 9 11 | 1 2 b3 4 5 6 7 | `d r n f s l t` | jazz minor: minor below, major above |
| Major blues | 6 | 0 2 3 4 7 9 | 1 2 b3 3 5 6 | `d r n m s l` | major pentatonic + `n` sliding into `m`; country, gospel |
| Minor blues | 6 | 0 3 5 6 7 10 | 1 b3 4 b5 5 b7 | `d n f z s v` | minor pentatonic + the "blue note" `z` |

## Modes of the major scale

Each mode is the white keys starting from a different note, in piano order (do, re, mo, ...).
From brightest to darkest: lydian, ionian, mixolydian, dorian, aeolian, phrygian, locrian;
each step in that order changes one note by a semitone.

| Mode | Tones | Semitones | Degrees | Dokareni | White keys from | Sound |
|---|---|---|---|---|---|---|
| Ionian (major) | 7 | 0 2 4 5 7 9 11 | 1 2 3 4 5 6 7 | `d r m f s l t` | do | bright, resolved |
| Dorian | 7 | 0 2 3 5 7 9 10 | 1 2 b3 4 5 6 b7 | `d r n f s l v` | re | cool minor, funk / jazz (minor with `l` instead of `p`) |
| Phrygian | 7 | 0 1 3 5 7 8 10 | 1 b2 b3 4 5 b6 b7 | `d k n f s p v` | mo | Spanish / flamenco (`k` right above `d`) |
| Lydian | 7 | 0 2 4 6 7 9 11 | 1 2 3 #4 5 6 7 | `d r m z s l t` | fa | dreamy, floating (`z` instead of `f`) |
| Mixolydian | 7 | 0 2 4 5 7 9 10 | 1 2 3 4 5 6 b7 | `d r m f s l v` | si | bluesy major, rock (`v` instead of `t`) |
| Aeolian (minor) | 7 | 0 2 3 5 7 8 10 | 1 2 b3 4 5 b6 b7 | `d r n f s p v` | la | sad, natural minor |
| Locrian | 7 | 0 1 3 5 6 8 10 | 1 b2 b3 4 b5 b6 b7 | `d k n f z p v` | ti | unstable, rarely used (no `s`) |

## Symmetric scales

The steps repeat a fixed pattern, so the scale looks the same from several notes.
Most scales have 5 to 8 notes; the last two are chords, listed for reference.
Octatonic and hexatonic are each two of those chords combined.

| Scale | Tones | Semitones | Degrees | Dokareni | Sound |
|---|---|---|---|---|---|
| Whole tone (2-semitone steps) | 6 | 0 2 4 6 8 10 | 1 2 3 #4 #5 b7 | `d r m z p v` | dreamy, no "home" note; vowels alternate o/e |
| Chromatic (1-semitone steps) | 12 | 0–11 | 1 b2 2 b3 3 4 #4 5 b6 6 b7 7 | `d k r n m f z s p l v t` | all 12 notes |
| Diminished / octatonic (2-1 steps) | 8 | 0 2 3 5 6 8 9 11 | 1 2 b3 4 b5 b6 bb7 7 | `d r n f z p l t` | two dim 7ths: `d n z l` + `r f p t`; the 1-2 version is `d k n m z s l v` |
| Augmented / hexatonic (3-1 steps) | 6 | 0 3 4 7 8 11 | 1 b3 3 5 #5 7 | `d n m s p t` | two augmented triads: `d m p` + `n s t` |
| Diminished 7th (3-semitone steps) | 4 | 0 3 6 9 | 1 b3 b5 bb7 | `d n z l` | tense, suspenseful (the 0 mod 3 group) |
| Augmented triad (4-semitone steps) | 3 | 0 4 8 | 1 3 #5 | `d m p` | eerie, unresolved; all vowel o |

## Dromoi / makam (Ottoman, Byzantine, rebetiko)

Makam and Byzantine music use microtones (between our semitones). These are the 12-note
approximations played on bouzouki in rebetiko; the Notes column says which degrees are
really a bit off.

| Dromos (makam) | Tones | Semitones | Degrees | Dokareni | Notes |
|---|---|---|---|---|---|
| Hitzaz (Hicaz) | 7 | 0 1 4 5 7 8 10 | 1 b2 3 4 5 b6 b7 | `d k m f s p v` | the "oriental" sound: augmented 2nd `k`→`m` |
| Ousak (Uşşak) | 7 | 0 1 3 5 7 8 10 | 1 b2 b3 4 5 b6 b7 | `d k n f s p v` | like phrygian; the `k` is really a bit higher |
| Rast | 7 | 0 2 4 5 7 9 10 | 1 2 3 4 5 6 b7 | `d r m f s l v` | 3 and 7 are really a bit lower; often `t` going up |
| Niavent (Nihavend) | 7 | 0 2 3 5 7 8 11 | 1 2 b3 4 5 b6 7 | `d r n f s p t` | same as harmonic minor |
| Chouseini (Hüseyni) | 7 | 0 2 3 5 7 9 10 | 1 2 b3 4 5 6 b7 | `d r n f s l v` | like dorian; the `r` is really a bit lower |
| Sabah (Saba) | 7 | 0 2 3 4 7 8 10 | 1 2 b3 b4 5 b6 b7 | `d r n m s p v` | lament; `m` is a flat 4th, the `r` is a bit lower |
