"""Write the kitten picture to /output/entry.png (byte-for-byte copy)."""
import shutil
import sys
from pathlib import Path

MAX_BYTES = 1_048_576  # 1 MiB


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "kitten.png"
    if not src.is_file():
        print(f"error: {src} not found", file=sys.stderr)
        return 1
    size = src.stat().st_size
    if size > MAX_BYTES:
        print(f"error: kitten.png is {size} bytes, over the {MAX_BYTES} byte limit", file=sys.stderr)
        return 1
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
