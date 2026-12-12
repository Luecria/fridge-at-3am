"""Copy the image rendered at build time to the grader's output directory.

The grader entrypoint is copy-only so its run cannot fail on rendering libraries.
"""

from pathlib import Path
import shutil


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    assert source.is_file(), "entry.png must exist next to main.py"
    assert source.stat().st_size < 1024 * 1024, "entry.png must be under 1 MiB"
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
