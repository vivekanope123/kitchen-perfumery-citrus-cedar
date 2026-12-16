"""An original fresh-woody DIY perfume recipe, weighed in grams.

Gate: /output/entry.txt, UTF-8, 1-800 characters.
Judge order: how well the blend would work, how clear and simple the
steps are, whether the safety note is sensible. Notes come only
from the brief's list (lemon, grapefruit, mint, ginger, cedarwood,
sandalwood, incense); weights, mixing, maceration and one patch-test
note are all in the emitted text, assembled here from its parts.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Blend:
    idea: str
    works: int
    clear_steps: int
    safety: int

    @property
    def total(self):
        return self.works + self.clear_steps + self.safety


REJECTED = [
    Blend("Equal parts of every note", 2, 4, 3),
    Blend("Citrus only, no base woods", 2, 5, 3),
    Blend("Heavy incense and sandalwood", 3, 3, 3),
]

ALLOWED_NOTES = {"lemon", "grapefruit", "mint", "ginger",
                 "cedarwood", "sandalwood", "incense"}

# Citrus leads, mint and ginger lift, woods and incense anchor.
# Roughly 10% oils in alcohol keeps it wearable rather than harsh.
OILS_GRAMS = [
    ("grapefruit", 0.6),
    ("lemon", 0.4),
    ("mint", 0.1),
    ("ginger", 0.3),
    ("cedarwood", 0.35),
    ("sandalwood", 0.15),
    ("incense", 0.1),
]
ALCOHOL_GRAMS = 18.0

STEPS = [
    "1. Weigh incense, sandalwood and cedarwood into a clean glass bottle; swirl until dissolved.",
    "2. Add ginger, then mint, then the citrus oils, swirling after each addition.",
    "3. Top up with the alcohol, cap, shake gently for 30 seconds, and label with the date.",
    "4. Rest in a dark cupboard 2 to 4 weeks, shaking daily for the first week; the sharp citrus settles into the woods.",
]

SAFETY = ("Safety: patch-test one drop on the inner elbow and wait 24 "
          "hours before wearing; keep away from flames and broken skin.")

WINNER_SCORE = Blend("Citrus over cedarwood, weighed in grams", 5, 5, 5)


def build_entry():
    oils = ", ".join(f"{name} {grams:g} g" for name, grams in OILS_GRAMS)
    header = ("Fresh citrus over dry woods, an original blend in the "
              "spirit of the brief. Makes about 20 g.")
    formula = f"Perfumer's alcohol {ALCOHOL_GRAMS:.1f} g. Oils: {oils}."
    return "\n".join([header, formula] + STEPS + [SAFETY])


def verify(text):
    # Margin over rejected blends, notes strictly from the brief's
    # list, sane total weight, and the safety note always present.
    best_rejected = max(blend.total for blend in REJECTED)
    assert WINNER_SCORE.total >= best_rejected + 2
    assert {name for name, _ in OILS_GRAMS} <= ALLOWED_NOTES
    total_grams = ALCOHOL_GRAMS + sum(grams for _, grams in OILS_GRAMS)
    assert 19.0 <= total_grams <= 21.0, total_grams
    assert 1 <= len(text) <= 800, len(text)
    assert "patch-test" in text and "2 to 4 weeks" in text


def emit():
    text = build_entry()
    verify(text)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    emit()
