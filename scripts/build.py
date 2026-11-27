"""Build the dependency-free static website: python3 scripts/build.py."""
from pathlib import Path
import shutil

root = Path(__file__).resolve().parent.parent
dist = root / "dist"
dist.mkdir(exist_ok=True)
for name in ("index.html", "schedule.html", "organisers.html", "cfp.html", "style.css", "app.js"):
    shutil.copy2(root / name, dist / name)
shutil.copytree(root / "assets", dist / "assets", dirs_exist_ok=True)
print(f"Built static website in {dist}")
