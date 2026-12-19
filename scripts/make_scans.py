"""Page images for the Scan panel: docs/scans/<stem>.jpg (900 px wide, greyscale) from the page files of the
proofreading (config.PAGES_DIR: Epstein's pp. 7-12 as p007.png ... p012.png).

Rights option (a) of PLAN.md: only the Geonic text is shown. Each image is cut at the first full-width rule of the
page, so Epstein's Hebrew rendering and his notes (below the rule) are not reproduced.

Part 2: Harkavy's pp. 22-24 (config.SCAN_STEMS2), rendered from the HebrewBooks PDF (config.HARKAVY_PDF, PDF page =
printed page + 27) at 150 dpi, whole pages (Harkavy's text and notes are public domain).

  py -3.13 -I scripts/make_scans.py            (Part 1's pages; existing files are made again)
  py -3.13 -I scripts/make_scans.py harkavy    (Part 2's pages)
  py -3.13 -I scripts/make_scans.py part3      (Part 3's pages: Harkavy pp. 122-123, 208-209 as pNNN.jpg; Ginzei
                                                Kedem III pp. 69-71 as gNNN.jpg, from config.GK3_PDF, PDF page = page)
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


def harkavy():
    import io
    import pymupdf
    OUT.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(config.HARKAVY_PDF)
    for stem in config.SCAN_STEMS2:
        pix = doc[int(stem[1:]) + 27 - 1].get_pixmap(dpi=150, colorspace=pymupdf.csGRAY)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("L")
        im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
        out = OUT / f"{stem}.jpg"
        im.save(out, quality=70, optimize=True, progressive=True)
        print(f"{out.name}: {im.size}, {out.stat().st_size // 1024} KB")


def part3():
    import io
    import pymupdf
    OUT.mkdir(parents=True, exist_ok=True)
    docs = {"p": (pymupdf.open(config.HARKAVY_PDF), 27), "g": (pymupdf.open(config.GK3_PDF), 0)}
    for stem in config.SCAN_STEMS3:
        doc, off = docs[stem[0]]
        pix = doc[int(stem[1:]) + off - 1].get_pixmap(dpi=150, colorspace=pymupdf.csGRAY)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("L")
        im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
        out = OUT / f"{stem}.jpg"
        im.save(out, quality=70, optimize=True, progressive=True)
        print(f"{out.name}: {im.size}, {out.stat().st_size // 1024} KB")


def main():
    if sys.argv[1:] == ["harkavy"]:
        return harkavy()
    if sys.argv[1:] == ["part3"]:
        return part3()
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
