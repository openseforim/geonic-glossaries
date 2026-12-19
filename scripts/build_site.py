"""Build the Geonic Glossaries reader: docs/part-01.html (Rav Sherira on Gittin), docs/part-02.html (Rav Hai on
Avodah Zarah, Harkavy nos. 46-47), docs/part-03.html (Harkavy nos. 394 and 245, Rav Hai's al-Hawi), docs/index.html, docs/work.json, and the glossary as a table
(docs/data/*.csv, *.json). The builder is the standard one of the build kit (oskit.prose); the settings are in
scripts/config.py, the input files are made from glossary.json by scripts/glossary_data.py. The subclass adds only
what a glossary needs: the headword in bold, an anchor for each entry (Part 1: #eN; Part 2: #h46-N, #h47-N; Part 3: #h394-N, #h245-N,
#hawi-N), and the
note of an entry built from its data.

  py -3.13 -I scripts/build_site.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
import glossary_data as D  # noqa: E402
from oskit import prose  # noqa: E402


class Glossary(prose.Builder):
    part = 1

    def part_page(self, num):
        self.part = num
        return super().part_page(num)

    def anchor(self, n):
        return f"e{n}" if self.part == 1 else (D.ANCHOR2 if self.part == 2 else D.ANCHOR3)[n]

    def fmt_he(self, text):
        out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", super().fmt_he(text))
        m = re.search(r'href="#fn-(\d+)"', out)
        return (f'<span class="eid" id="{self.anchor(int(m.group(1)))}"></span>' if m else "") + out

    def part_about(self, num, pages):
        if num == 1:
            return super().part_about(num, pages)
        return (C.PART2_ABOUT if num == 2 else C.PART3_ABOUT).replace("{pages}", pages)

    def fmt_en(self, text, before=""):
        m = re.fullmatch(r"§(\d+)§", text)
        if m:  # the note of an entry
            return D.note_html(int(m.group(1)), self.part)
        out = super().fmt_en(re.sub(r"\*\*(.+?)\*\*", "\x01\\1\x02", text), before)
        out = re.sub("\x01(.*?)\x02", r'<b class="hw" lang="he" dir="rtl">\1</b>', out)
        return out.replace(" ⚠", ' <span class="warnmark" title="a note marks an uncertain reading">⚠</span>')

    def toc_html(self):
        return super().toc_html() + (f'\n<p class="table-dl">The glossaries as tables: Part 1, <a href="{D.TABLE}.csv">CSV</a>, '
                                     f'<a href="{D.TABLE}.json">JSON</a>; Part 2, <a href="{D.TABLE2}.csv">CSV</a>, '
                                     f'<a href="{D.TABLE2}.json">JSON</a>; Part 3, <a href="{D.TABLE3}.csv">CSV</a>, '
                                     f'<a href="{D.TABLE3}.json">JSON</a></p>')

    def main(self):
        D.make_text()
        D.write_table()
        super().main()


B = Glossary(ROOT, C)

if __name__ == "__main__":
    B.run()
