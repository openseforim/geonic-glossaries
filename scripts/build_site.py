"""Build the Geonic Glossaries reader: docs/part-01.html, docs/index.html, docs/work.json, and the glossary as a table
(docs/data/*.csv, *.json). The builder is the standard one of the build kit (oskit.prose); the settings are in
scripts/config.py, the input files are made from glossary.json by scripts/glossary_data.py. The subclass adds only
what a glossary needs: the headword in bold, an anchor #eN for entry N, and the note of an entry built from its data.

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
    def fmt_he(self, text):
        out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", super().fmt_he(text))
        m = re.search(r'href="#fn-(\d+)"', out)
        return (f'<span class="eid" id="e{m.group(1)}"></span>' if m else "") + out

    def fmt_en(self, text, before=""):
        m = re.fullmatch(r"§(\d+)§", text)
        if m:  # the note of an entry
            return D.note_html(int(m.group(1)))
        out = super().fmt_en(re.sub(r"\*\*(.+?)\*\*", "\x01\\1\x02", text), before)
        out = re.sub("\x01(.*?)\x02", r'<b class="hw" lang="he" dir="rtl">\1</b>', out)
        return out.replace(" ⚠", ' <span class="warnmark" title="a note marks an uncertain reading">⚠</span>')

    def toc_html(self):
        return super().toc_html() + (f'\n<p class="table-dl">The glossary as a table: <a href="{D.TABLE}.csv">CSV</a>, '
                                     f'<a href="{D.TABLE}.json">JSON</a></p>')

    def main(self):
        D.make_text()
        D.write_table()
        super().main()


B = Glossary(ROOT, C)

if __name__ == "__main__":
    B.run()
