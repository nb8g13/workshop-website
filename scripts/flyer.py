"""Render flyer.html to an A4 PDF with headless Google Chrome: python3 scripts/flyer.py [output.pdf]"""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent.parent
out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / "flyer.pdf"

candidates = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    shutil.which("google-chrome"),
    shutil.which("chromium"),
]
chrome = next((c for c in candidates if c and Path(c).exists()), None)
if not chrome:
    sys.exit("Google Chrome or Chromium is required to render the flyer.")

with tempfile.TemporaryDirectory() as profile:
    subprocess.run(
        [
            chrome,
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            "--virtual-time-budget=15000",  # time for the Google Fonts to load
            f"--user-data-dir={profile}",
            f"--print-to-pdf={out}",
            (root / "flyer.html").as_uri(),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
print(f"Wrote {out}")
