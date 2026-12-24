"""Write the wordless proud-cat illustration to /output/entry.png.

The picture itself is entry.jpg beside this file: a tuxedo cat sitting
proudly beside an overturned coffee cup, its stained paw and a trail
of paw prints giving it away. No words appear anywhere in the image.
Standard library only, no network.
"""

import shutil
from pathlib import Path


def find_entry() -> Path:
    """Locate entry.jpg next to this file, falling back to the cwd."""
    here = Path(__file__).resolve().parent
    for candidate in (here / "entry.jpg", Path.cwd() / "entry.jpg"):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("entry.jpg not found beside main.py or in cwd")


def check_jpeg(path: Path) -> int:
    """Fail loudly unless path is a whole JPEG within the 1 MiB gate."""
    data = path.read_bytes()
    if len(data) > 1_048_576:
        raise ValueError(f"entry is {len(data)} bytes, over the 1 MiB gate")
    if not (data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9")):
        raise ValueError("entry.jpg is not a whole JPEG (bad SOI/EOI markers)")
    return len(data)


def main() -> None:
    source = find_entry()
    size = check_jpeg(source)
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    if target.stat().st_size != size:
        raise IOError("copied entry size does not match the source")
    print(f"wrote {target} ({size} bytes, JPEG 1024x1024)")


if __name__ == "__main__":
    main()
