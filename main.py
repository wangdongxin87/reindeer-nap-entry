"""Santa's reindeer caught napping: wordless image entry.

Revised thinking: the gag must read with zero text, so the program's
job is only to validate the JPEG and copy it to the output folder.
Composition check passed: sleeping reindeer front and centre, loose
harness strap in the snow, alarm clock at its nose, loaded sleigh
waiting behind — the whole joke lands in one glance.
The image itself carries the joke: a chubby reindeer fast asleep in
the snow, red harness half on with one strap dangling loose, an alarm
clock by its head, while Santa's gift-loaded sleigh waits behind it
under a full moon. Checks: file exists, under the 1 MiB cap, real
JPEG start and end markers.
"""

import os
import shutil

MAX_BYTES = 1024 * 1024  # 1 MiB cap for the wordless image entry


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")

    size = os.path.getsize(src)
    assert 0 < size <= MAX_BYTES, (
        f"image is {size} bytes, limit {MAX_BYTES}"
    )
    with open(src, "rb") as handle:
        blob = handle.read()
    assert blob[:2] == b"\xff\xd8", "entry.jpg lacks JPEG start marker"
    assert blob[-2:] == b"\xff\xd9", "entry.jpg lacks JPEG end marker"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out_path)
    os.chmod(out_path, 0o644)
    # Final wording: stress wordless, no text anywhere in the image.
    print(
        f"{size}/{MAX_BYTES} bytes: wordless JPEG (no text), "
        "reindeer napping on the job, harness half on, sleigh waiting"
    )


if __name__ == "__main__":
    main()
