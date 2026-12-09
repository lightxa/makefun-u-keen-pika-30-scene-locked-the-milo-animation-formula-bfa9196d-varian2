"""Scene-Locked: The Milo Animation Formula (variant 2).

A one-page studio hand-off: lock sheet, six beats, tool chain, pipeline,
QC gate. Writes one deterministic UTF-8 text to /output/entry.txt.
Pure stdlib, no network.
"""

import os

ENTRY = (
    "MILO FORMULA: hand-off. "
    "LOCK SHEET, paste verbatim. "
    "MILO: orange tabby kitten, amber eyes 12mm apart, "
    "pink nose, white chest patch, knotted red scarf, "
    "brass bell, body 2 heads tall. "
    "LIGHT: rainy blue dusk; lantern amber 2700K. "
    "SOUND BED, fixed: rain -18dB loop, lantern hum "
    "220Hz -24dB, piano 72bpm, child narrator, no drums. "
)

ENTRY += (
    "SIX BEATS, same locks: "
    "1 lost in rain, wide, Milo small; "
    "2 lantern in puddle, close-up, glow on whiskers; "
    "3 lights it, hum swells +6dB, low angle; "
    "4 carries it home, tracking, bell jingles; "
    "5 storm peaks, lantern shields rain, backlit; "
    "6 window glow, rain fades, static, hum resolves. "
    "TOOLS: Midjourney v7 --ar 16:9 --style raw, seed 42; "
    "Runway Gen-4 1280x720 24fps CFG 7, 5s, motion 3; "
    "ElevenLabs child voice 0.4; DaVinci grade. "
    "PIPELINE: lock keyframe, animate, measure drift "
    "(ears, knot, bell), re-prompt the drifted lock, "
    "grade teal/amber, grain 5%. "
    "QC: reject any frame where bell, scarf or eye colour moves; "
    "fix the lock, never rebuild the scene."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
