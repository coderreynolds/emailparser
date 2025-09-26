import subprocess
import sys
import shutil
from pathlib import Path

def run(cmd, check=True):
    print(f"\n>>> Running: {cmd}")
    result = subprocess.run(cmd, shell=True)
    if check and result.returncode != 0:
        sys.exit(result.returncode)

def main():
    root = Path(__file__).parent

    # Clean old builds
    dist_dir = root / "dist"
    if dist_dir.exists():
        shutil.rmtree(dist_dir)
        print("Removed old dist/ folder")

    # Build package (wheel + sdist)
    run("py -m build")

    # Verify distribution files
    run("py -m twine check dist/*")

    # Upload to TestPyPI
    run("py -m twine upload --repository testpypi dist/*")

if __name__ == "__main__":
    main()
