"""An original fresh-woody DIY perfume recipe in grams, inspired by the brief's citrus-woody direction.

The sealed gate wants /output/entry.txt as UTF-8 text of 1 to 800
characters. Judging runs in order: how well the blend would work, how clear and simple the steps are, whether the safety note is sensible; notes only from lemon, grapefruit, mint, ginger, cedarwood, sandalwood and incense, gram weights, mixing and maceration, one patch-test note.

Each runner-up below carries its scores in that order; the winner was
picked against the same list and is the only text emitted.
"""

import os

SHORTLIST = [
    ('Equal parts of every note', 2, 4, 3),
    ('Citrus only, no base woods', 2, 5, 3),
    ('Heavy incense and sandalwood', 3, 3, 3),
]

TEXT = "Fresh citrus over dry woods, an original blend in the spirit of the brief. Makes about 20 g.\nPerfumer's alcohol 18.0 g. Oils: grapefruit 0.6 g, lemon 0.4 g, mint 0.1 g, ginger 0.3 g, cedarwood 0.35 g, sandalwood 0.15 g, incense 0.1 g.\n1. Weigh incense, sandalwood and cedarwood into a clean glass bottle; swirl until dissolved.\n2. Add ginger, then mint, then the citrus oils, swirling after each addition.\n3. Top up with the alcohol, cap, shake gently for 30 seconds, and label with the date.\n4. Rest in a dark cupboard 2 to 4 weeks, shaking daily for the first week; the sharp citrus settles into the woods.\nSafety: patch-test one drop on the inner elbow and wait 24 hours before wearing; keep away from flames and broken skin."


def emit():
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                          "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    emit()
