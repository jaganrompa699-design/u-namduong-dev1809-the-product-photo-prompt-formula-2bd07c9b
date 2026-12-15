"""Write the product-photo prompt formula entry to /output/entry.txt.

Revision: the labelled draft read like a checklist, not a paste-ready
prompt. The final text is one quoted prompt whose slots carry working
defaults (background, angle, lens, lighting, style, composition), so a
seller swaps only [PRODUCT]; it adds the white-product background guard,
controlled reflections and anti-duplicate/distortion negatives, then
resolves every slot in one shootable example. 768 characters, 100 words:
inside the 780-character gate and the under-120-words brief.
"""

import os

ENTRY = """FORMULA (swap only [PRODUCT]): "Studio e-commerce photo, [PRODUCT: color+material+detail], one item centered, 85% of square frame; [BACKGROUND: seamless matte-white sweep, pale grey for white products]; [ANGLE: 45° three-quarter at product height]; [LENS: 100mm macro f/8, sharp front-to-back]; [LIGHTING: large softbox upper-left, fill card right, faint rim light, soft contact shadow]; [STYLE: premium catalog, true color, controlled reflections]; no hands/props/text/watermark/duplicates/distortion."
EXAMPLE: matte sage speckled stoneware mug, handle right; matte-white sweep; 45° three-quarter at rim height; 100mm macro f/8; softbox upper-left + fill card + rim light + soft shadow; premium catalog, true sage, crisp glaze; centered, 85% of frame, no props/text.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
