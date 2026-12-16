"""Add the front page and the colour controls to the built book.

Usage: python3 landing/assemble.py _build/html

Run after `myst build --html`, with the same BASE_URL.
"""

import os
import shutil
import sys
from pathlib import Path

site = Path(sys.argv[1])
here = Path(__file__).parent
script = f'<script src="{os.environ.get("BASE_URL", "")}/modes.js"></script>'

pages = 0
for page in site.rglob("*.html"):
    html = page.read_text(encoding="utf-8")
    if "<head>" in html and "/modes.js" not in html:
        page.write_text(html.replace("<head>", "<head>" + script, 1), encoding="utf-8")
        pages += 1
if not pages:
    sys.exit("No book pages changed: is this a freshly built site?")

# The front page replaces the book's first page.
for name in ("index.html", "ring.webp", "modes.js"):
    shutil.copy(here / name, site / name)
shutil.copytree(here / "fonts", site / "fonts", dirs_exist_ok=True)
print(f"Added colour controls to {pages} pages, and the front page.")
