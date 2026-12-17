"""Write the entry picture: a tiny flour-dusted kitchen robot proudly
holding up a hilariously lopsided sourdough loaf (1024x1024 PNG)."""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    # Gate: a whole PNG, 1024x1024, at most 1 MiB.
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert int.from_bytes(data[16:20], "big") == 1024, "width must be 1024"
    assert int.from_bytes(data[20:24], "big") == 1024, "height must be 1024"
    assert len(data) <= 1024 * 1024, "entry.png exceeds 1 MiB"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
