"""Make data/arukh-links.json: for each entry of Sefaria's Sefer HeArukh that our Arukh reader has, the page and row
of that reader ("Letter Vav 3" -> "part-01.html#u3"). Read from the Arukh clone beside this one
(arukh/data/sefaria/part-NN.json: {"section": "Letter Vav", "rows": {row: Sefaria entry number}}).
Run it again when the Arukh reader publishes a new letter; the build reads only the JSON file.

  py -3.13 -I scripts/arukh_links.py
"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
ARUKH = ROOT.parent / "arukh"


def main():
    src = ARUKH / "data" / "sefaria"
    if not src.is_dir():
        sys.exit(f"no Arukh clone at {ARUKH}")
    out = {}
    for f in sorted(src.glob("part-*.json")):
        part = f.stem  # part-01
        if not (ARUKH / "docs" / f"{part}.html").exists():
            continue    # a part that the reader has not built
        d = json.loads(f.read_text(encoding="utf-8"))
        for row, n in d["rows"].items():
            out.setdefault(f"{d['section']} {n}", f"{part}.html#u{row}")
    dest = ROOT / "data" / "arukh-links.json"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True) + "\n", encoding="utf-8")
    print(f"wrote {dest.relative_to(ROOT)}: {len(out)} entries")


if __name__ == "__main__":
    main()
