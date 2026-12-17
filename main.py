"""Write the make.fun burnt-rice entry text."""

import os
import sys
from pathlib import Path

TEXT = "Off the heat before the crackle turns to smoke. Lift the rice from the middle outward, spoon by spoon, stopping two fingers above the brown. Lay a slice of bread on the crust and lid it; the bread goes black so the rice doesn't."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    dest = Path(out_dir)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
