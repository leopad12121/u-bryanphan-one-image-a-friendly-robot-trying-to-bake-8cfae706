"""One Image: A Friendly Robot Trying to Bake Bread.

Scene: a round, friendly cream-and-teal robot stands centred in a cosy
kitchen, proudly holding a tray with one small perfect golden loaf and
giving a cheerful thumbs-up, beaming with rosy flour-dusted cheeks. A
huge pale blob of risen dough sits on its head like a chef's hat,
drooping in one long drip over one eye — it has not noticed. Flour
dusts its apron with one clear handprint, the counter is floury, and
an open oven glows behind it next to a mixing bowl and rolling pin.
Wordless, no text, one gag: it thinks it nailed the bake; the dough
on its head disagrees.

Candidates: 8 concepts were written in candidates.md (The Dough Hat,
Flour Sneeze, Oven Door Tug-of-War, Measuring with a Ruler, The Tower
of Loaves, Dough Escape, Burnt Offering, Kneading with Too Many Arms).
The Dough Hat was picked because the joke is a single object in a
single place, readable at thumbnail size, with the proud pose set
against the sliding dough; runners-up Flour Sneeze and Burnt Offering
hide the subject or turn the mood downbeat.

Revision: the first AI-generated image was revised once via image edit
— tighter composition so the robot fills the frame, a more dramatic
dough droop over one eye, the flour handprint kept clearly visible,
and background clutter slightly simplified. The result was converted
to a 1024x1024 PNG at or under 1 MiB.
"""

import os
import shutil
import stat
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path("/output/entry.png")
MAX_BYTES = 1048576


def main() -> None:
    assert SRC.is_file(), f"missing {SRC}"
    size = SRC.stat().st_size
    assert size <= MAX_BYTES, f"entry.png is {size} bytes, over {MAX_BYTES}"
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    assert DST.stat().st_size <= MAX_BYTES
    assert stat.S_IMODE(DST.stat().st_mode) == 0o644
    # Revision: echo both sizes so a run log shows the copy matches the source.
    print(f"wrote {DST} ({DST.stat().st_size} bytes, source {size} bytes)")


if __name__ == "__main__":
    main()
