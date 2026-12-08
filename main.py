"""Scene-Locked: The Milo Animation Formula.

Writes the chosen formula text to /output/entry.txt.
Deterministic: stdlib only, no randomness, no clock, no network,
no reading anything outside this repository.
"""

import os

ENTRY = """MILO FORMULA
TEMPLATE (verbatim each scene, change only [brackets]): "[CHAR] [ACTION] in [PLACE]. [CAMERA]. [LIGHT]. [SOUND]."
CHAR LOCK — identical in every scene: "Milo, small orange tabby kitten, cream belly, white chest patch, green eyes, pink nose, short tail, dark-tipped ears; head one-third of body, big round eyes, soft cel fur."
SOUND LOCK: music-box piano, 72 BPM, A minor; rain steady -18 dB; lantern hum 220 Hz sine -24 dB; warm narrator, slow, soft, same voice.
SCENES: 1 Rainy street — Milo shelters under an awning, wide, blue-grey. 2 Alley — follows a glow, low tracking. 3 Finds the lantern — close-up, amber light on fur. 4 Lantern lit — glow spreads, slow push-in, rain eases. 5 Home — Milo asleep beside the lantern, warm wide.
PIPELINE: Midjourney v6 keyframes, --ar 16:9 --seed 42 (one seed) --style raw; Runway Gen-4 img2video, 24 fps, 5 s, camera-lock; Topaz 4K; DaVinci grade teal shadows/amber highlights; -14 LUFS. QC: every frame vs CHAR LOCK ref; drift = regenerate."""


def validate(text: str) -> str:
    """Check the entry text before writing it out."""
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be blank"
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
