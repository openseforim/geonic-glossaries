"""Page images for the Scan panel: docs/scans/<stem>.jpg (900 px wide, greyscale) from the page files of the
proofreading (config.PAGES_DIR: Epstein's pp. 7-12 as p007.png ... p012.png).

Rights option (a) of PLAN.md: only the Geonic text is shown. Each image is cut at the first full-width rule of the
page, so Epstein's Hebrew rendering and his notes (below the rule) are not reproduced.

  py -3.13 -I scripts/make_scans.py            (all pages; existing files are made again)
"""
import sys
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config  # noqa: E402

OUT = ROOT / "docs" / "scans"


def rule_row(im):
    """The first row below the head of the page that is dark for more than 40% of the width: the rule under the
    Geonic text."""
    w, h = im.size
    px = im.load()
    for y in range(int(h * 0.12), h):
        dark = sum(1 for x in range(0, w, 4) if px[x, y] < 128)
        if dark * 4 > w * 0.40:
            return y
    sys.exit("no rule found")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for stem in config.SCAN_STEMS:
        im = Image.open(Path(config.PAGES_DIR) / f"{stem}.png").convert("L")
        y = rule_row(im)
        im = im.crop((0, 0, im.width, y - 8))
        im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
        out = OUT / f"{stem}.jpg"
        im.save(out, quality=70, optimize=True, progressive=True)
        print(f"{out.name}: cut at row {y}, {im.size}, {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
