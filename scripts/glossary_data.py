"""The glossary data for the build. Three sources:
  glossary.json                Part 1, Rav Sherira on Gittin (one dict for each entry: n, page, lemma, talmud, gloss_he,
                               gloss_ar, english, notes, arukh, epstein)
  harkavy47/harkavy46.json,    Part 2, Rav Hai on Avodah Zarah, Harkavy nos. 46 and 47 (n, segment, lemma, [pre_he],
  harkavy47/harkavy47.json     talmud, gloss_he, gloss_ar, english, notes, arukh)
  part3/harkavy394.json,       Part 3, Harkavy nos. 394 and 245, and Rav Hai's al-Hawi from Ginzei Kedem III (n, lemma,
  part3/harkavy245.json,       [pre_he], talmud, gloss_he, gloss_ar, english, notes, arukh); page files pNNN (Harkavy)
  part3/hawi.json              and gNNN (Ginzei Kedem III), anchors #h394-N, #h245-N, #hawi-N
build_site.py calls make_text() and write_table() first.

make_text()   the input files of the kit's prose builder (oskit.prose), made again on every build (not committed):
              data/he/pNNN.txt   one paragraph for each entry (a blank line first: an entry does not run on) ('**headword** gloss N)'), '@ N' = the printed page,
                                 and under '---' one footnote line for each entry ('N) headword')
                                 Part 1: p007-p012 = Epstein's pages; Part 2: p022-p024 = Harkavy's pages (no clash).
                                 Part 2 has a heading row for each responsum ('# סימן מו.'), and an entry that runs
                                 over a page break is cut there (SPLIT), so the page marks stand where the print's do.
              data/en/part-NN.en.txt     '**headword** — English {N}' (a '⚠' at the end when a note has one)
              data/en/part-NN.fn.en.txt  'N) §N§': the note of entry N, made by note_html() at the build
              data/en/part-NN.notes.json  {} (the glossary's ⚠ marks are inside its notes)
write_table() the glossaries as tables: docs/data/<TABLE>.csv (UTF-8 with BOM) and .json, one pair for each part.
              Not in docs/downloads: on GitHub Actions oskit.export deletes every file there that is not its own.

Citations in the notes: a Talmud place ('Gittin 68b:21', 'Avodah Zarah 11b', 'Rashi on Avodah Zarah 26b:8') is an
a.ref link to Sefaria, which the site's os-verses.js opens in its pop-up (a ctrl-click still opens Sefaria); Bible,
Mishnah and the other forms that the kit knows are linked by oskit.cite. An Arukh entry ('Letter Shin 434') links
to our Arukh reader where it has the entry, else to Sefaria (class "ext", no pop-up).
"""
import csv
import html
import json
import re
from collections import Counter
from pathlib import Path

from oskit import cite, oslib

ROOT = Path(__file__).resolve().parents[1]
G = json.loads((ROOT / "glossary.json").read_text(encoding="utf-8"))
_al = ROOT / "data" / "arukh-links.json"
ARUKH = json.loads(_al.read_text(encoding="utf-8")) if _al.exists() else {}
TABLE = "data/geonic-glossaries-sherira"
TABLE2 = "data/geonic-glossaries-hai-avodah-zarah"
LABELS = {"[colophon]": "Colophon", "[end]": "Close of the responsum", "[comment]": "Comment"}
e = html.escape
LETTERS = ("Alef Bet Gimel Daled Heh Vav Zayin Chet Tet Yod Kaf Lamed Mem Nun Samekh Ayin Peh Tzadi Kof Resh Shin "
           "Tav").split()
HEB = re.compile(r"[\u0590-\u05FF](?:[\u0590-\u05FF\s\"'׳״\-.]*[\u0590-\u05FF׳״])?")
ARA = re.compile(r"[\u0600-\u06FF](?:[\u0600-\u06FF\s]*[\u0600-\u06FF])?")
TRACTATES = sorted(("Arakhin|Avodah Zarah|Bava Batra|Bava Kamma|Bava Metzia|Beitzah|Bekhorot|Berakhot|Chagigah|"
                        "Chullin|Eruvin|Gittin|Horayot|Keritot|Ketubot|Kiddushin|Makkot|Megillah|Meilah|Menachot|"
                        "Moed Katan|Nazir|Nedarim|Niddah|Pesachim|Rosh Hashanah|Sanhedrin|Shabbat|Shevuot|Sotah|"
                        "Sukkah|Taanit|Tamid|Temurah|Yevamot|Yoma|Zevachim|Pesaḥim|Ḥullin|Ḥagigah|Menaḥot|Zevaḥim").split("|"),
                   key=len, reverse=True)
SEFARIA_NAME = {"Pesaḥim": "Pesachim", "Ḥullin": "Chullin", "Ḥagigah": "Chagigah", "Menaḥot": "Menachot", "Zevaḥim": "Zevachim"}
# a Bavli place: 'Gittin 68b:21', 'Avodah Zarah 28a:13-14', 'Chullin 49b'; with 'Rashi on ' in front, Rashi's comment
TALMUD = re.compile(r"\b((?:(?:Rashi|R\. Ḥananel|Rabbenu Ḥananel) on )?(?:%s)) (\d+[ab])(?::(\d+)(?:[–-](\d+))?)?(?![\w:])" % "|".join(TRACTATES))

# ---- Part 2: Harkavy nos. 46 and 47 ----
RESP = {46: "סימן מו.", 47: "סימן מז."}
PAGE2 = {(46, 1): 22, (47, 7): 23, (47, 45): 24}   # the printed page on which an entry begins (from here on)
SPLIT = {(47, 6): ("הניאר", 23), (47, 44): ("תיאמא", 24)}  # an entry cut by a page break: the first word of the new page


def _load2():
    out, p = [], 22
    for r in (46, 47):
        for x in json.loads((ROOT / "harkavy47" / f"harkavy{r}.json").read_text(encoding="utf-8")):
            p = PAGE2.get((r, x["n"]), p)
            m = re.match(r"Item (\S+?)[.\s]", x["notes"][0]) if x["notes"] else None
            out.append(dict(x, resp=r, k=x["n"], n=len(out) + 1, page=p, item=m.group(1) if m else ""))
    return out


G2 = _load2()
ANCHOR2 = {x["n"]: f"h{x['resp']}-{x['k']}" for x in G2}

# ---- Part 3: Harkavy nos. 394 and 245, Rav Hai's al-Hawi (Ginzei Kedem III) ----
# (key, data file, Hebrew heading, English heading, anchor prefix)
PIECES3 = [("394", "harkavy394.json", "סימן שצד.", "Harkavy no. 394", "h394"),
           ("245", "harkavy245.json", "סימן רמה.", "Harkavy no. 245", "h245"),
           ("hawi", "hawi.json", "אלחאוי לרב האיי גאון", "Rav Hai, *al-Ḥawi*", "hawi")]
# The page on which an entry begins (from here on); stems: pNNN = Harkavy's page NNN (no clash with Parts 1-2), gNNN = Ginzei Kedem III, page NNN
PAGE3 = {("394", 1): "p208", ("394", 3): "p209", ("245", 1): "p122", ("hawi", 1): "g069", ("hawi", 3): "g070",
         ("hawi", 5): "g071"}
PAGES3 = ["p208", "p209", "p122", "p123", "g069", "g070", "g071"]
SPLIT3 = {("394", 2): ("הבטן", "p209"), ("245", 2): ("שמואל", "p123"), ("hawi", 2): ("קאל", "g070")}
TABLE3 = "data/geonic-glossaries-part3"


def _load3():
    out, p = [], None
    for key, fn, he_head, en_head, pre in PIECES3:
        for x in json.loads((ROOT / "part3" / fn).read_text(encoding="utf-8")):
            p = PAGE3.get((key, x["n"]), p)
            out.append(dict(x, piece=key, k=x["n"], n=len(out) + 1, stem=p, page=int(p[1:]), anchor=f"{pre}-{x['n']}"))
    return out


G3 = _load3()
ANCHOR3 = {x["n"]: x["anchor"] for x in G3}


# ---- the builder's input files ----

def _en_row(x):
    return ((f"*{LABELS[x['lemma']]}.*" if x["lemma"] in LABELS else f"**{x['lemma']}** —") + f" {x['english']} {{{x['n']}}}"
            + (" ⚠" if any("⚠" in t for t in x["notes"]) else ""))


def _fn_line(x):
    return f"{x['n']}) " + (x["lemma"] if x["lemma"] not in LABELS else " ".join(x["gloss_he"].split()[:2]) + " …")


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
        fns = [_fn_line(x) for x in xs]
        (he / f"p{p:03d}.txt").write_text(f"@ {p}\n\n" + "\n\n".join(body) + "\n---\n" + "\n".join(fns) + "\n",
                                          encoding="utf-8")
    (en / "part-01.en.txt").write_text("\n\n".join(_en_row(x) for x in G) + "\n", encoding="utf-8")
    (en / "part-01.fn.en.txt").write_text("\n\n".join(f"{x['n']}) §{x['n']}§" for x in G) + "\n", encoding="utf-8")
    (en / "part-01.notes.json").write_text("{}\n", encoding="utf-8")
    make_text2(he, en)


def make_text2(he, en):
    """Part 2: pages p022-p024 of Harkavy, a heading for each responsum, the entries cut at the page breaks."""
    pages = {p: {"body": [], "fns": [], "lead": ""} for p in (22, 23, 24)}
    en_rows, resp = [], None
    for x in G2:
        pg = pages[x["page"]]
        if x["resp"] != resp:
            resp = x["resp"]
            pg["body"].append(f"# {RESP[resp]}")
            en_rows.append(f"No. {resp}")
        item = f"{x['item']}׳. " if x["item"] else ""
        pre = f"{x['pre_he']} " if x.get("pre_he") else ""
        head = f"**{x['lemma']}** " if x["lemma"] not in LABELS else ""
        gloss = x["gloss_he"]
        cut = SPLIT.get((x["resp"], x["k"]))
        if cut:
            word, nxt = cut
            i = gloss.index(" " + word)
            pg["body"].append(f"{item}{pre}{head}{gloss[:i]}")
            pages[nxt]["lead"] = f"{gloss[i + 1:]} {x['n']})"
            pages[nxt]["fns"].append(_fn_line(x))
        else:
            pg["body"].append(f"{item}{pre}{head}{gloss} {x['n']})")
            pg["fns"].append(_fn_line(x))
        en_rows.append(_en_row(x))
    for p, pg in pages.items():
        lead = pg["lead"] + "\n\n" if pg["lead"] else "\n"   # a continued entry runs on: no blank line before it
        (he / f"p{p:03d}.txt").write_text(f"@ {p}\n{lead}" + "\n\n".join(pg["body"]) + "\n---\n" + "\n".join(pg["fns"])
                                          + "\n", encoding="utf-8")
    (en / "part-02.en.txt").write_text("\n\n".join(en_rows) + "\n", encoding="utf-8")
    (en / "part-02.fn.en.txt").write_text("\n\n".join(f"{x['n']}) §{x['n']}§" for x in G2) + "\n", encoding="utf-8")
    (en / "part-02.notes.json").write_text("{}\n", encoding="utf-8")
    make_text3(he, en)


def make_text3(he, en):
    """Part 3: Harkavy's pp. 208-209 (no. 394) and 122-123 (no. 245), Ginzei Kedem III pp. 69-71 (al-Hawi); a heading
    for each piece; an entry that runs over a page break is cut there (SPLIT3)."""
    heads = {k: (h, e_) for k, _, h, e_, _ in PIECES3}
    pages = {p: {"body": [], "fns": [], "lead": ""} for p in PAGES3}
    en_rows, piece = [], None
    for x in G3:
        pg = pages[x["stem"]]
        if x["piece"] != piece:
            piece = x["piece"]
            pg["body"].append(f"# {heads[piece][0]}")
            en_rows.append(heads[piece][1])
        pre = f"{x['pre_he']} " if x.get("pre_he") else ""
        head = f"**{x['lemma']}** " if x["lemma"] not in LABELS else ""
        gloss = x["gloss_he"]
        cut = SPLIT3.get((x["piece"], x["k"]))
        if cut:
            word, nxt = cut
            i = gloss.index(" " + word)
            pg["body"].append(f"{pre}{head}{gloss[:i]}")
            pages[nxt]["lead"] = f"{gloss[i + 1:]} {x['n']})"
            pages[nxt]["fns"].append(_fn_line(x))
        else:
            pg["body"].append(f"{pre}{head}{gloss} {x['n']})")
            pg["fns"].append(_fn_line(x))
        en_rows.append(_en_row(x))
    for p, pg in pages.items():
        lead = pg["lead"] + "\n\n" if pg["lead"] else "\n"
        (he / f"{p}.txt").write_text(f"@ {int(p[1:])}\n{lead}" + "\n\n".join(pg["body"]) + "\n---\n"
                                     + "\n".join(pg["fns"]) + "\n", encoding="utf-8")
    (en / "part-03.en.txt").write_text("\n\n".join(en_rows) + "\n", encoding="utf-8")
    (en / "part-03.fn.en.txt").write_text("\n\n".join(f"{x['n']}) §{x['n']}§" for x in G3) + "\n", encoding="utf-8")
    (en / "part-03.notes.json").write_text("{}\n", encoding="utf-8")


# ---- the note of an entry (HTML) ----

def sefaria_talmud(m):
    """A TALMUD match -> the Sefaria address ('Avodah Zarah 28a:13-14' -> Avodah_Zarah.28a.13-14)."""
    work = re.sub(r"^(?:R\.|Rabbenu) Ḥananel on ", "Rabbeinu Chananel on ", m.group(1))
    for k, v in SEFARIA_NAME.items():
        work = work.replace(k, v)
    ref = f"{work}.{m.group(2)}" + (f".{m.group(3)}" if m.group(3) else "") + (f"-{m.group(4)}" if m.group(4) else "")
    return "https://www.sefaria.org/" + ref.replace(" ", "_")


def talmud_links(s):
    """Bavli places as a.ref links (the site's pop-up), outside tags and existing links."""
    parts = re.split(r"(<a\b.*?</a>|<[^>]+>)", s)
    return "".join(p if p.startswith("<") else
                   TALMUD.sub(lambda m: f'<a class="ref" href="{sefaria_talmud(m)}">{m.group(0)}</a>', p) for p in parts)


def links(s):
    """Escaped text with links: 'Letter Shin 434' to the Arukh (our reader where it has the entry, else Sefaria),
    the Talmud places to Sefaria's text in the pop-up, then the Bible and Mishnah citations that oskit.cite knows."""
    def ar(m):
        key = f"Letter {m.group(2)} {m.group(3)}"
        href, where = ((f"/arukh/{ARUKH[key]}", "our Arukh reader") if key in ARUKH else
                       (f"https://www.sefaria.org/Sefer_HeArukh%2C_Letter_{m.group(2)}.{m.group(3)}", "Sefaria"))
        return f'{m.group(1) or ""}<a class="ext" href="{href}" title="Arukh, on {where}">{key}</a>'
    s = re.sub(r"(Sefer HeArukh, )?Letter (%s) (\d+)" % "|".join(LETTERS), ar, s)
    s = re.sub(r"\bOnkelos (Genesis|Exodus|Leviticus|Numbers|Deuteronomy) (\d+):(\d+)\b",
               lambda m: f'<a class="ref" href="https://www.sefaria.org/Onkelos_{m.group(1)}.{m.group(2)}.{m.group(3)}">'
                         f'{m.group(0)}</a>', s)
    return cross_links(cite.link(talmud_links(s)))


def cross_links(s):
    """References to the entries of the other parts become links: 'Sherira, entry 7' / 'Sherira, entries 25 and 100'
    (Part 1), 'no. 47, entry 16' (Part 2), 'entry 4 of no. 394' (Part 3). Outside tags and existing links."""
    def one(href, text):
        return f'<a href="{href}">{text}</a>'

    def sher(m):
        return m.group(1) + re.sub(r"\d+", lambda k: one(f"part-01.html#e{k.group(0)}", k.group(0)), m.group(2))

    def sub(t):
        t = re.sub(r"(Sherira, entr(?:y|ies) )(\d+(?:(?:, | and )\d+)*)", sher, t)
        t = re.sub(r"\b(no\. (46|47), entry (\d+))", lambda m: one(f"part-02.html#h{m.group(2)}-{m.group(3)}", m.group(1)), t)
        return re.sub(r"\b(entry (\d+) of no\. (394|245))", lambda m: one(f"part-03.html#h{m.group(3)}-{m.group(2)}", m.group(1)), t)
    parts = re.split(r"(<a\b.*?</a>|<[^>]+>)", s)
    return "".join(p if p.startswith("<") else sub(p) for p in parts)


def scripts(s):
    """Runs of Hebrew and of Arabic letters in English text get their language and direction."""
    s = HEB.sub(lambda m: f'<span lang="he" dir="rtl">{m.group(0)}</span>', s)
    return ARA.sub(lambda m: f'<span lang="ar" dir="rtl">{m.group(0)}</span>', s)


def note_html(n, part=1):
    """The footnote of entry n: the Talmud place, the Arabic script, the notes (the Arukh comparison is the last)."""
    x = {1: G, 2: G2, 3: G3}[part][n - 1]
    out = []
    t = x["talmud"].strip()
    if t not in ("", "—"):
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


# ---- the tables ----

def plain(v):
    """The CSV has no markup: the italics markers *…* of the English and the notes are dropped (the JSON keeps them)."""
    return re.sub(r"\*([^*\n]+)\*", r"\1", v) if isinstance(v, str) else v


def _write(rows, table, cols):
    d = ROOT / "docs" / "data"
    d.mkdir(parents=True, exist_ok=True)
    with open(ROOT / "docs" / f"{table}.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for x in rows:
            w.writerow([plain(" | ".join(x[k]) if k == "notes" else x.get(k, "")) for k in cols])
    (ROOT / "docs" / f"{table}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote docs/{table}.csv and .json: {len(rows)} entries")


def write_table3():
    rows = [{"n": x["n"], "piece": PIECES3[[k for k, *_ in PIECES3].index(x["piece"])][3].replace("*", ""),
             "entry": x["k"], "anchor": x["anchor"], "page": x["page"],
             "source": "Ginzei Kedem III" if x["stem"].startswith("g") else "Harkavy, Teshuvot ha-Geonim",
             "lemma": x["lemma"], "pre_he": x.get("pre_he", ""), "talmud": x["talmud"], "gloss_he": x["gloss_he"],
             "gloss_ar": x["gloss_ar"], "english": x["english"], "arukh": x["arukh"], "notes": x["notes"]} for x in G3]
    _write(rows, TABLE3, ["n", "piece", "entry", "anchor", "source", "page", "lemma", "pre_he", "talmud", "gloss_he",
                          "gloss_ar", "english", "arukh", "notes"])


def write_table():
    _write(G, TABLE, ["n", "page", "lemma", "talmud", "gloss_he", "gloss_ar", "english", "arukh", "notes"])
    rows = [{"n": x["n"], "responsum": x["resp"], "entry": x["k"], "anchor": ANCHOR2[x["n"]], "page": x["page"],
             "item": x["item"], "lemma": x["lemma"], "pre_he": x.get("pre_he", ""), "talmud": x["talmud"],
             "gloss_he": x["gloss_he"], "gloss_ar": x["gloss_ar"], "english": x["english"], "arukh": x["arukh"],
             "notes": x["notes"]} for x in G2]
    _write(rows, TABLE2, ["n", "responsum", "entry", "anchor", "page", "item", "lemma", "pre_he", "talmud", "gloss_he",
                          "gloss_ar", "english", "arukh", "notes"])
    write_table3()


# ---- the counts of the introduction ----

def stats(cite_):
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
            "n_warn_e": sum(any("⚠" in t for t in x["notes"]) for x in G), "cite": cite_, "table": TABLE,
            **stats2()}


def verdict2(x):
    """Part 2: the verdict of the note on the Arukh (the note that begins with 'Arukh'): agree, part, dis, or none
    (no entry found, or no passage to compare)."""
    t = " ".join(n for n in x["notes"] if n.startswith("Arukh")).lower()
    if re.search(r"disagrees", t):
        return "dis"
    if re.search(r"agrees in part", t):
        return "part"
    if re.search(r"\bagrees\b", t):
        return "agree"
    return "none"


def stats2():
    v = Counter(verdict2(x) for x in G2)
    n46 = sum(x["resp"] == 46 for x in G2)
    return {"n2_entries": len(G2), "n2_46": n46, "n2_47": len(G2) - n46, "n2_agree": v["agree"],
            "n2_part": v["part"], "n2_dis": v["dis"], "n2_none": v["none"],
            "n2_warn": sum("⚠" in t for x in G2 for t in x["notes"]),
            "n2_warn_e": sum(any("⚠" in t for t in x["notes"]) for x in G2), "table2": TABLE2, **stats3()}


def stats3():
    v = Counter(verdict2(x) for x in G3)
    n = Counter(x["piece"] for x in G3)
    return {"n3_entries": len(G3), "n3_394": n["394"], "n3_245": n["245"], "n3_hawi": n["hawi"],
            "n3_agree": v["agree"], "n3_part": v["part"], "n3_dis": v["dis"], "n3_none": v["none"],
            "n3_warn": sum("⚠" in t for x in G3 for t in x["notes"]),
            "n3_warn_e": sum(any("⚠" in t for t in x["notes"]) for x in G3), "table3": TABLE3}
