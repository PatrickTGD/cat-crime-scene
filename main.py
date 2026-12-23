"""Cat crime scene, wordless comedy: the picture is the joke.

No caption is written anywhere; the square image beside this
file carries the whole scene. This program verifies entry.png
is a genuine PNG under the size cap and copies it unchanged
to /output/entry.png for the judge to inspect in silence.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_IMAGE = HERE / "entry.png"
OUTPUT_DIR = Path("/output")
OUTPUT_IMAGE = OUTPUT_DIR / "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_IMAGE_BYTES = 1048576


def check_crime_scene(path):
    """Secure the scene: image present, PNG header, size in cap."""
    if not path.is_file():
        raise FileNotFoundError(f"the crime scene vanished: {path}")
    size = path.stat().st_size
    if size > MAX_IMAGE_BYTES:
        raise ValueError(f"scene photo is {size} bytes, too large")
    with path.open("rb") as handle:
        header = handle.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        raise ValueError("evidence bag holds something that is not PNG")
    return size


def main():
    size = check_crime_scene(SOURCE_IMAGE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE_IMAGE, OUTPUT_IMAGE)
    # Chain of custody: one copy, byte for byte, nothing narrated.
    print(f"crime scene preserved: {size} bytes, no words needed")


if __name__ == "__main__":
    main()
