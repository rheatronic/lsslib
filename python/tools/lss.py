"""Command line tool to list frame sequences in a directory in a stylized format."""

import argparse
from collections.abc import Iterable
from pathlib import Path
from lsslib import Frame, make_frame_ranges


def process(paths: Iterable[Path]):
    frames = []
    other = []
    for p in paths:
        if p.is_file():
            frame = Frame.make_frame(p.name)
            if frame:
                frames.append(frame)
                continue
        other.append(p.name)

    frame_ranges = make_frame_ranges(frames)
    display_names = [str(fr) for fr in frame_ranges]
    display_names.extend(other)
    display_names.sort()

    return display_names


def display(names: Iterable[str]):
    for name in names:
        print(name)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="List frame sequences in a directory in a stylized format."
    )
    parser.add_argument(
        "directory",
        type=str,
        default=".",
        help="The directory to list frame sequences from.",
    )
    args = parser.parse_args(argv[1:] if argv else None)

    names = process(Path(args.directory).iterdir())
    display(names)


if __name__ == "__main__":
    main()
