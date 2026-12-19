"""The glossary data for the build: glossary.json (one dict for each entry: n, page, lemma, talmud, gloss_he, gloss_ar,
english, notes, arukh, epstein) is the only source. build_site.py calls make_text() and write_table() first.

make_text()   the input files of the kit's prose builder (oskit.prose), made again on every build (not committed):
              data/he/pNNN.txt   one paragraph for each entry (a blank line first: an entry does not run on) ('**headword** gloss N)'), '@ N' = Epstein's page,
                                 and under '---' one footnote line for each entry ('N) headword')
              data/en/part-01.en.txt     '**headword** — English {N}' (a '⚠' at the end when a note has one)
              data/en/part-01.fn.en.txt  'N) §N§': the note of entry N, made by note_html() at the build
              data/en/part-01.notes.json  {} (the glossary's ⚠ marks are inside its notes)
write_table() the glossary as a table: docs/data/geonic-glossaries-sherira.csv (UTF-8 with BOM) and .json.
              Not in docs/downloads: on GitHub Actions oskit.export deletes every file there that is not its own.
"""
import csv
import html
import json
import re
from collections import Counter
from pathlib import Path

from oskit import oslib

ROOT = Path(__file__).resolve().parents[1]
G = json.loads((ROOT / "glossary.json").read_text(encoding="utf-8"))
_al = ROOT / "data" / "arukh-links.json"
ARUKH = json.loads(_al.read_text(encoding="utf-8")) if _al.exists() else {}
TABLE = "data/geonic-glossaries-sherira"
LABELS = {"[colophon]": "Colophon", "[end]": "Close of the responsum"}
e = html.escape
LETTERS = ("Alef Bet Gimel Daled Heh Vav Zayin Chet Tet Yod Kaf Lamed Mem Nun Samekh Ayin Peh Tzadi Kuf Resh Shin "
           "Tav").split()
HEB = re.compile(r"[\u0590-\u05FF](?:[\u0590-\u05FF\s\"'׳״\-.]*[\u0590-\u05FF׳״])?")
ARA = re.compile(r"[\u0600-\u06FF](?:[\u0600-\u06FF\s]*[\u0600-\u06FF])?")


# ---- the builder's input files ----

def make_text():
    assert [x["n"] for x in G] == list(range(1, len(G) + 1)), "entry numbers are not 1..N"
    he, en = ROOT / "data" / "he", ROOT / "data" / "en"
    he.mkdir(parents=True, exist_ok=True)
    en.mkdir(parents=True, exist_ok=True)
    for f in he.glob("p*.txt"):
        f.unlink()
    for p in sorted({x["page"] for x in G}):
        xs = [x for x in G if x["page"] == p]
        body = [(f"**{x['lemma']}** " if x["lemma"] not in LABELS else "") + f"{x['gloss_he']} {x['n']})" for x in xs]
        fns = [f"{x['n']}) " + (x["lemma"] if x["lemma"] not in LABELS else " ".join(x["gloss_he"].split()[:2]) + " …")
               for x in xs]
        (he / f"p{p:03d}.txt").write_text(f"@ {p}\n\n" + "\n\n".join(body) + "\n---\n" + "\n".join(fns) + "\n",
                                          encoding="utf-8")
    rows = [(f"*{LABELS[x['lemma']]}.*" if x["lemma"] in LABELS else f"**{x['lemma']}** —") + f" {x['english']} {{{x['n']}}}"
            + (" ⚠" if any("⚠" in t for t in x["notes"]) else "") for x in G]
    (en / "part-01.en.txt").write_text("\n\n".join(rows) + "\n", encoding="utf-8")
    (en / "part-01.fn.en.txt").write_text("\n\n".join(f"{x['n']}) §{x['n']}§" for x in G) + "\n", encoding="utf-8")
    (en / "part-01.notes.json").write_text("{}\n", encoding="utf-8")


# ---- the note of an entry (HTML) ----

def sefaria_talmud(ref):
    """'Gittin 68b:21' -> the Sefaria address."""
    m = re.match(r"(\w+) (\d+[ab])(?::(\d+))?", ref)
    return f"https://www.sefaria.org/{m.group(1)}.{m.group(2)}" + (f".{m.group(3)}" if m.group(3) else "")


def links(s):
    """Escaped text with links: 'Letter Shin 434' to the Arukh (our reader where it has the entry, else Sefaria),
    'Gittin 68b:21' to Sefaria."""
    def ar(m):
        key = f"Letter {m.group(2)} {m.group(3)}"
        href, where = ((f"/arukh/{ARUKH[key]}", "our Arukh reader") if key in ARUKH else
                       (f"https://www.sefaria.org/Sefer_HeArukh%2C_Letter_{m.group(2)}.{m.group(3)}", "Sefaria"))
        return f'{m.group(1) or ""}<a class="ext" href="{href}" title="Arukh, on {where}">{key}</a>'
    s = re.sub(r"(Sefer HeArukh, )?Letter (%s) (\d+)" % "|".join(LETTERS), ar, s)
    return re.sub(r"(?<!on )\bGittin \d+[ab]:\d+(?:[–-]\d+)?",
                  lambda m: f'<a class="ext" href="{sefaria_talmud(m.group(0))}">{m.group(0)}</a>', s)


def scripts(s):
    """Runs of Hebrew and of Arabic letters in English text get their language and direction."""
    s = HEB.sub(lambda m: f'<span lang="he" dir="rtl">{m.group(0)}</span>', s)
    return ARA.sub(lambda m: f'<span lang="ar" dir="rtl">{m.group(0)}</span>', s)


def note_html(n):
    """The footnote of entry n: the Talmud place, the Arabic script, the notes (the Arukh comparison is the last)."""
    x = G[n - 1]
    out = []
    t = x["talmud"].strip()
    m = re.match(r"(Gittin \d+[ab]:\d+)(.*)$", t)
    if m:
        out.append(f'<b>Talmud:</b> <a class="ext" href="{sefaria_talmud(m.group(1))}">{m.group(1)}</a>'
                   + scripts(e(m.group(2), quote=False)))
    elif t not in ("", "—"):
        out.append("<b>Talmud:</b> " + links(scripts(e(t, quote=False))))
    if re.search(r"[\u0600-\u06FF]", x["gloss_ar"]):
        a = re.sub(r"\[Heb\.: ([^\]]*)\]", r'<span class="heb" lang="he">[\1]</span>', e(x["gloss_ar"], quote=False))
        out.append(f'<b>Arabic script:</b> <span class="ar" lang="ar" dir="rtl">{a}</span>')
    else:
        out.append(f"<b>Arabic script:</b> {e(x['gloss_ar'])}")
    for t in x["notes"]:
        s = links(scripts(oslib.italics(e(t, quote=False))))
        out.append(s.replace("⚠", '<span class="warnmark" title="uncertain">⚠</span>'))
    return "".join(f'<span class="fi">{s}</span>' for s in out)


# ---- the table ----

def plain(v):
    """The CSV has no markup: the italics markers *…* of the English and the notes are dropped (the JSON keeps them)."""
    return re.sub(r"\*([^*\n]+)\*", r"\1", v) if isinstance(v, str) else v


def write_table():
    d = ROOT / "docs" / "data"
    d.mkdir(parents=True, exist_ok=True)
    cols = ["n", "page", "lemma", "talmud", "gloss_he", "gloss_ar", "english", "arukh", "notes"]
    with open(ROOT / "docs" / f"{TABLE}.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for x in G:
            w.writerow([plain(" | ".join(x[k]) if k == "notes" else x[k]) for k in cols])
    (ROOT / "docs" / f"{TABLE}.json").write_text(json.dumps(G, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote docs/{TABLE}.csv and .json: {len(G)} entries")


# ---- the counts of the introduction ----

def stats(cite):
    """The Arukh verdict of an entry is the last verdict word of its notes on the Arukh."""
    glosses = [x for x in G if x["lemma"] not in LABELS]
    pats = [("dis", r"disagree"), ("part", r"partial|agrees? in part|in part\b|partly"),
            ("agree", r"(?<!dis)agrees?\b|the same\b"), ("nocomp", r"not settled|cannot be compared|no comparison")]

    def verdict(x):
        if x["arukh"].startswith("none"):
            return "none"
        t = " ".join(n for n in x["notes"] if "Arukh" in n).lower()
        best, pos = "agree", -1
        for k, rx in pats:
            for m in re.finditer(rx, t):
                if m.start() >= pos:
                    best, pos = k, m.start()
        return best
    v = Counter(verdict(x) for x in glosses)
    return {"n_entries": len(G), "n_glosses": len(glosses), "n_last": G[-1]["n"],
            "n_arukh": len(glosses) - v["none"], "n_agree": v["agree"], "n_part": v["part"], "n_dis": v["dis"],
            "n_nocomp": v["nocomp"], "n_none": v["none"],
            "n_warn": sum("⚠" in t for x in G for t in x["notes"]),
            "n_warn_e": sum(any("⚠" in t for t in x["notes"]) for x in G), "cite": cite, "table": TABLE}
