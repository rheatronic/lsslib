"""
A simple build script for Rez. This is not intended to be used directly, but rather as part of the Rez build process.
"""

from argparse import ArgumentParser
from pathlib import Path
import shutil

COPY_PATHS = ["python/libs", "python/tools", "tests"]

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("root", help="The root directory of the package.")
    parser.add_argument(
        "install_path", help="The path where the package will be installed."
    )
    parser.add_argument(
        "install",
        nargs="?",
        default=False,
        type=bool,
        help="Whether an install or build is being performed.",
    )
    args = parser.parse_args()

    root = Path(args.root)
    install_path = Path(args.install_path)
    install = args.install

    assert root.is_dir(), f"Root directory {root} does not exist."
    assert install_path.is_dir(), f"Install path {install_path} does not exist."

    print("Cleanup: Removing existing files from install path...")
    for item in COPY_PATHS:
        if (install_path / item).is_dir():
            shutil.rmtree(install_path / item)

    print(f"Copying files from {root} to {install_path}...")
    for item in COPY_PATHS:
        shutil.copytree(root / item, install_path / item, dirs_exist_ok=True)
