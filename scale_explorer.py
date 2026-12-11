#!/usr/bin/env python3
"""Scale Explorer - explore musical scales from any root note.

Major, natural/harmonic/melodic minor, pentatonic major/minor, blues,
dorian, mixolydian and chromatic scales, with intervals and frequencies.
Pure stdlib.
"""
import argparse

NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
FLAT_TO_SHARP = {"Db": "C#", "Eb": "D#", "Gb": "F#", "Ab": "G#", "Bb": "A#"}

SCALES = {
    "major": ([0, 2, 4, 5, 7, 9, 11], "bright and happy - the default scale"),
    "minor": ([0, 2, 3, 5, 7, 8, 10], "natural minor - sad and moody"),
    "harmonic-minor": ([0, 2, 3, 5, 7, 8, 11], "exotic, dramatic minor"),
    "melodic-minor": ([0, 2, 3, 5, 7, 9, 11], "smooth, jazzy minor"),
    "pentatonic-major": ([0, 2, 4, 7, 9], "5 notes - cheerful, safe for solos"),
    "pentatonic-minor": ([0, 3, 5, 7, 10], "5 notes - the rock/blues solo scale"),
    "blues": ([0, 3, 5, 6, 7, 10], "6 notes - the blues scale with the blue note"),
    "dorian": ([0, 2, 3, 5, 7, 9, 10], "minor with a lift - jazzy, groovy"),
    "mixolydian": ([0, 2, 4, 5, 7, 9, 10], "major with a flat 7th - rock and folk"),
    "chromatic": (list(range(12)), "all 12 notes"),
}

DEGREES = ["1", "b2", "2", "b3", "3", "4", "b5", "5", "b6", "6", "b7", "7"]


def normalise(note):
    note = note.strip().capitalize()
    note = FLAT_TO_SHARP.get(note, note)
    if note not in NOTES:
        raise ValueError(f"Unknown note: {note!r}")
    return note


def build_scale(root, scale):
    root = normalise(root)
    intervals, desc = SCALES[scale]
    idx = NOTES.index(root)
    notes = [NOTES[(idx + i) % 12] for i in intervals]
    degrees = [DEGREES[i] for i in intervals]
    base = 440.0 * (2 ** ((NOTES.index(root) - 9) / 12))  # root in octave 4
    freqs = [base * (2 ** (i / 12)) for i in intervals]
    return notes, degrees, freqs, desc


def main():
    p = argparse.ArgumentParser(description="Scale Explorer - musical scales from any root.")
    p.add_argument("--root", default="C", help="Root note (default: C)")
    p.add_argument("--scale", default="major", choices=list(SCALES), help="Scale type (default: major)")
    p.add_argument("--all", action="store_true", help="Show every scale for the root note")
    p.add_argument("--list", action="store_true", help="List available scales")
    args = p.parse_args()

    if args.list:
        print("Available scales:")
        for name, (_i, desc) in SCALES.items():
            print(f"  {name:18} {desc}")
        return

    if args.all:
        print(f"All scales with root {normalise(args.root)}:")
        for name in SCALES:
            notes, _d, _f, desc = build_scale(args.root, name)
            print(f"  {name:18} {' '.join(notes):28} ({desc})")
        return

    notes, degrees, freqs, desc = build_scale(args.root, args.scale)
    print(f"{normalise(args.root)} {args.scale}: {' - '.join(notes)}")
    print(f"Degrees: {' '.join(degrees)}")
    print(f"Frequencies (Hz): {' '.join(f'{f:.1f}' for f in freqs)}")
    print(f"Sound: {desc}")


if __name__ == "__main__":
    main()
