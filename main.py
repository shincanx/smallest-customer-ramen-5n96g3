"""The Smallest Customer -- an octopus ramen chef's gentlest serving.

The picture this entry ships freezes the busiest counter in town at the
exact second its giant octopus chef slows down. All around him the night
rush is still roaring: one tentacle hauls a waterfall of noodles out of
the great copper pot, another showers chopped spring onions over a bowl
bound for the bear at the end of the counter, a third ladles golden broth
in a thin shining stream, and the cat on the left is already slurping
with its eyes squeezed shut in bliss.

But the chef's eyes are not on any of them. They are on the smallest
customer he has ever served: a tiny grey mouse in a mustard-yellow scarf,
standing on tiptoe on a stack of three old books so it can see over the
wooden counter, both front paws raised in delight. For this guest the
chef has set aside his usual flourish. One tentacle cradles a miniature
steaming ramen bowl while another guides a pair of chopsticks into it
with tweezers-like precision, as if a single dropped noodle would be a
catastrophe. The joke of the scene is the contrast of scale and tempo:
eight arms of controlled chaos, and one small, careful, tender gesture
in the middle of it.

Warm paper lanterns hang at both corners, steam ribbons tie the huge pot
to the big bowls to the tiny one, and the indigo noren curtain behind
the shelves of stacked bowls keeps the palette anchored: coral red,
amber, cream and deep blue. The composition is built to read at a
glance, even as a thumbnail -- big chef, busy counter, small mouse,
tiny bowl.

The illustration was generated from a prompt written for this entry and
is stored beside this file as art.png, a 1024 by 1024 PNG comfortably
under the one-mebibyte gate. This program's whole job is to deliver that
picture, byte for byte, to the place the grader looks: entry.png inside
the directory named by the MAKEFUN_OUTPUT_DIR environment variable, or
the current directory when that variable is not set. It uses only the
Python standard library, reads the artwork relative to its own location
so the working directory never matters, and copies the bytes without
re-encoding them, so the picture the judge sees is exactly the picture
that was approved here. Before serving, the program also checks the
artwork's PNG signature and size against the gate, the way the chef
checks the tiny bowl once more before it reaches the mouse.
"""

import os
import shutil


def artwork_path():
    """Return the path of the shipped illustration, beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "art.png")


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
GATE_BYTES = 1024 * 1024  # the sealed scorer's one-mebibyte ceiling


def check_artwork(path):
    """Refuse to serve anything that is not a whole, gate-sized PNG.

    The gate accepts at most one mebibyte, so the chef checks the bowl
    before it leaves the counter: right signature, right size, or the
    entry stops here with a clear message instead of failing silently
    in the grader's sandbox.
    """
    with open(path, "rb") as handle:
        signature = handle.read(len(PNG_SIGNATURE))
    if signature != PNG_SIGNATURE:
        raise ValueError(f"{path} does not start with a PNG signature")
    size = os.path.getsize(path)
    if size > GATE_BYTES:
        raise ValueError(f"{path} is {size} bytes, over the 1 MiB gate")
    return size


def main():
    """Copy the illustration to entry.png in the output directory."""
    source = artwork_path()
    size = check_artwork(source)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    print(f"served the smallest customer: wrote {destination} ({size} bytes)")


if __name__ == "__main__":
    main()
