import shutil
import os
from pathlib import Path

# Paths and patterns to clean
CLEAN_TARGETS = [
    "build",
    "dist",
    "release",
    "*.egg-info",
    "__pycache__",
    ".pytest_cache",
    ".coverage",
    ".coverage.*",
    "htmlcov",
    ".tox",
    ".nox",
    ".hypothesis",
    "*.zip",
    "out.json",
    "out.txt",
    "output.json",
    "structure.txt",
]

def remove_path(path: Path):
    """Remove a file or directory safely."""
    if path.is_file() or path.is_symlink():
        path.unlink()
        print(f"Removed file: {path}")
    elif path.is_dir():
        shutil.rmtree(path, ignore_errors=True)
        print(f"Removed directory: {path}")

def main():
    root = Path(__file__).parent
    for pattern in CLEAN_TARGETS:
        for target in root.glob(pattern):
            remove_path(target)

    # Recursively clean __pycache__ anywhere
    for pycache in root.rglob("__pycache__"):
        remove_path(pycache)

if __name__ == "__main__":
    main()
