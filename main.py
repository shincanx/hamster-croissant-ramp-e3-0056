"""The Cookbook Ramp Rescue -- a wordless hamster-versus-croissant scene.

The picture tells its whole story without a single letter: one very small
golden hamster, cheeks puffed and paws braced against a wooden board, hauls
on a rope looped around a croissant so enormous it dwarfs its rescuer. The
board leans as a ramp against a staircase of plain, blank-spined cookbooks
in teal, cream, sage, rust and mustard, and at the top of that staircase
waits the prize's destination -- a round ceramic teapot converted into a
glowing nest, its side opened like a doorway, bedding tucked inside and warm
light spilling out. Crumbs and flakes scatter down the ramp to show how far
the pastry has already travelled, and the hamster's backward lean sells the
weight better than any caption could. Morning light through a kitchen
window, a bowl of strawberries and a jug of daisies keep the mood gentle:
this is not a battle, it is a determined little creature bringing breakfast
home, one heave at a time, up a library.

This script simply delivers that image. It reads hamster.png from beside
itself (resolved through __file__, so the working directory never matters)
and copies the bytes, untouched, to entry.png inside the directory named by
the MAKEFUN_OUTPUT_DIR environment variable. Standard library only; no
decoding, no re-encoding, no network -- the PNG that was checked by eye is
exactly the PNG that gets submitted.
"""

import os
import shutil
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    source = Path(__file__).resolve().parent / "hamster.png"
    with source.open("rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise ValueError(f"{source} is not a PNG file")
    destination = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.png"
    shutil.copyfile(source, destination)
    size = destination.stat().st_size
    print(f"cookbook ramp rescue delivered: {destination} ({size} bytes)")


if __name__ == "__main__":
    main()
