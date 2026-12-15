#!/usr/bin/env python3
"""Entry for make.fun bounty: The Product Photo Prompt Formula.

Repo: xg7/makefun-product-photo
One reusable fill-in prompt formula plus one filled example that turns any
small product into a studio-quality e-commerce photo. Every photographic
decision is a slot: lighting, background, camera angle, lens and style.
All under 120 words.
"""

from pathlib import Path

ENTRY = (
    "Studio product photo of [PRODUCT] in [COLOR/FINISH], centered on a seamless "
    "[BACKGROUND] backdrop, lit by soft diffused [LIGHT SOURCE] at 45 degrees, "
    "shot [CAMERA ANGLE] on a [LENS] lens, [STYLE] retouching, gentle [SHADOW] "
    "grounding the product, true-to-life color, ultra sharp.\n"
    "Example: Studio product photo of matte black wireless earbuds in their "
    "charging case, centered on a seamless warm grey backdrop, lit by soft "
    "diffused window light at 45 degrees, shot straight-on at eye level on a "
    "50mm lens, clean minimal retouching, gentle soft shadow grounding the "
    "product, true-to-life color, ultra sharp."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 780 characters,
# and the brief caps the formula plus example at 120 words.
assert 1 <= len(ENTRY) <= 780, "entry must be 1-780 characters"
assert len(ENTRY.split()) <= 120, "entry must be 120 words or fewer"
assert "[PRODUCT]" in ENTRY, "entry must carry the fill-in formula slots"
assert "Example:" in ENTRY, "entry must include one filled example"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
