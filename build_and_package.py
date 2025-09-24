import os
import shutil
import subprocess
from pathlib import Path

PROJECT_NAME = "emailparser"
VERSION = "0.1.0"
DIST_DIR = Path("dist")
OUTPUT_DIR = Path("release")
ZIP_NAME = f"{PROJECT_NAME}-{VERSION}-release.zip"

def run(cmd):
    print(f"[CMD] {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

def main():
    # Clean old builds
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Step 1: Build wheel + sdist
    run(["py", "-m", "build"])

    # Step 2: Copy dist files
    shutil.copytree(DIST_DIR, OUTPUT_DIR / "dist")

    # Step 3: Add license + install instructions
    (OUTPUT_DIR / "LICENSE.txt").write_text("MIT License\n\nCopyright (c) 2025 You")
    (OUTPUT_DIR / "INSTALL.txt").write_text(
        f"""EmailParser v{VERSION}

Installation instructions:
--------------------------

1. Install Python 3.8+ if not already installed.

2. Open a terminal (CMD or PowerShell) and run:

   pip install --user dist/{PROJECT_NAME}-{VERSION}-py3-none-any.whl

3. Verify install with:

   emailparser --help

License Key:
------------
You must provide a valid Gumroad license key to unlock full features:

   emailparser your_email.eml --output result.csv --csv --license YOUR_KEY
"""
    )

    # Step 4: Zip everything
    shutil.make_archive(ZIP_NAME.replace(".zip", ""), "zip", OUTPUT_DIR)

    print(f"\n✅ Release package created: {ZIP_NAME}")

if __name__ == "__main__":
    main()
