"""Settings of the Geonic Glossaries reader, used by build_site.py (the kit's prose builder) and make_scans.py."""
import glossary_data as _D

SHORT = "Geonic Glossaries of the Talmud"
TITLE_HE = "תפסיר אלפאטׄ"
TITLE_HTML = "<i>Geonic Glossaries of the Talmud</i>"
SUBTITLE = "Judeo-Arabic word lists of the Geonim on passages of the Babylonian Talmud, with an English translation"
LANGS = "Judeo-Arabic and English"
EDITION = "Epstein's edition, Ginzei Kedem 5, 1934"
SCAN_NAME = "the scan on HebrewBooks"
NOTES_HEAD = "Notes to the entries"
REST = ""
OWN_CSS = True   # docs/style.css: the Arabic font and the parts of a note
SCAN = "https://hebrewbooks.org/9304"

# Page files: data/he/pNNN.txt = Epstein's page NNN, made from glossary.json by glossary_data.make_text().
# The page images (docs/scans/, scripts/make_scans.py) come from the proofreading's page files.
PAGES_DIR = "D:/Claude/judaica/openseforim-scans/scans/ginzei-kedem/v5-sherira/pages"
SCAN_STEMS = [f"p{p:03d}" for p in range(7, 13)]


def scan_url(stem):
    """The page in the HebrewBooks viewer (PDF page = printed page + 4)."""
    return f"https://hebrewbooks.org/pdfpager.aspx?req=9304&pgnum={int(stem[1:]) + 4}"


# number: (title, subtitle, page files)
PARTS = {
    1: ("Rav Sherira Gaon on Mi she-aḥazo (Gittin 67b–70b)",
        "The Judeo-Arabic glossary of the remedies of Gittin 67b–70b, 112 entries (Epstein's pp. 7–12)",
        SCAN_STEMS),
}

CITE_EPSTEIN = ("J. N. Epstein, “תפסיר אלפאטׄ מי שאחזו לרב שרירא” [<i>Tafsīr alfāẓ Mi she-aḥazo</i> of Rav "
                "Sherira], in B. M. Lewin (ed.), <i>Ginzei Kedem</i> 5 (Jerusalem 1934), pp. 1–12")

# The paragraph "About this text" at the top of the part page ({pages}, {edition}, {scan_name} are filled in).
PART_ABOUT = """Pp. {pages} ({edition}). One row is one entry of the glossary: in the Hebrew column the headword
(in bold) and the Gaon's gloss as printed, in Hebrew letters; beside it the headword and our English. The number after
each entry opens its note: the place in the Talmud (linked to Sefaria, with the Bavli's form where it differs), the
gloss in Arabic script (our transliteration; the Hebrew words of a mixed gloss in square brackets), the identification
of the plant, drug or disease, Epstein's notes (by reference only) and the comparison with the <i>Arukh</i>. A
<span class="warnmark">⚠</span> after the English marks an entry whose note has an uncertain reading or rendering.
Boxes marked "p. N" show where Epstein's page begins; they link to {scan_name}, and the <b>Scan</b> button shows the
Geonic text of the page (the images are cut above Epstein's Hebrew rendering and notes). The whole glossary as a
table: <a href="data/geonic-glossaries-sherira.csv">CSV</a>, <a href="data/geonic-glossaries-sherira.json">JSON</a>."""

# The introduction on index.html (HTML). {n_*} are filled in from glossary.json.
ABOUT = """Rav Sherira Gaon, head of the academy of Pumbedita, was asked to write out the remedies of the chapter
<i>Mi she-aḥazo</i> in tractate Gittin (from the end of 68b), “from Rav and Shemuel to the break of the Mishnah”: their
text, the meaning of their words, and their worth in practice. His answer copies the whole passage, and then gives a
<i>tafsīr alfāẓ</i>, an explanation of its words. The questioners had asked for the explanation in Arabic, and so the
glosses are in Judeo-Arabic, that is, Arabic written in Hebrew letters; the frame of the responsum is in Aramaic. Most
glosses name a plant, a drug, a disease or a part of the body. This first part gives the glossary in {n_entries}
entries: {n_glosses} glosses, the scribe's colophon (entry 47) and the close of the responsum (entry {n_last})."""

INDEX_BODY = """
<h2>The witnesses and the date</h2>
<p>J. N. Epstein published the text in 1934 from two Genizah witnesses. Oxford, Bodleian Library, MS Heb. e. 77,
fols. 45a–48b, begins in the middle of the Talmud passage (69b), breaks off at fol. 46a, and resumes at fol. 47a in
the middle of the glossary (entry 48, Epstein's p. 9), to run to the end of the responsum. A fragment in Cambridge, which Epstein cites as
“G. 2”, has a shortened copy of the same responsum; it supplies the first part of the glossary (Epstein's
pp. 7–8, entries 1–46) and ends with the colophon of its scribe, Joseph ben Menasseh, “in his own hand, for himself”
(entry 47). The beginning of the responsum had been printed before from MS Parma, Cod. 30, fol. 25b. Jonah ibn Janāḥ
quotes the glossary by name three times in his <i>Book of Roots</i>. The close of the responsum gives its date: the
month of Nisan of the year 1298 of the Seleucid era [986/7], that is, the spring of 987 (entry {n_last}).</p>

<h2>The glossary and the <i>Arukh</i></h2>
<p>Nathan of Rome's <i>Arukh</i> often draws on Geonic explanations of this chapter. Each entry here
was compared with the <i>Arukh</i> in Sefaria's text (Lublin 1883). Of the {n_glosses} glosses, {n_arukh} have an
entry in the <i>Arukh</i> for the same word: in {n_agree} it agrees with the Gaon, in {n_part} it agrees in part, in
{n_dis} it disagrees, and in {n_nocomp} the two cannot be compared, because the Gaon's word is not identified or he
does not explain it. For {n_none} glosses no entry was found. The note of each entry gives the verdict, with a link to our
<a href="/arukh/"><i>Arukh</i></a> reader where the letter is published, and to Sefaria for the others.</p>

<h2>This edition</h2>
<p>The text was proofread line by line against the scan of <i>Ginzei Kedem</i> 5 (<a
href="https://hebrewbooks.org/9304">HebrewBooks 9304</a>, PDF pp. 5–16). The reader gives the glossary as a
translation: the headword and the gloss as printed, in Hebrew letters, entry by entry in the order of the print, with
our English beside them. The note of each entry gives its place in the Talmud, linked to Sefaria, and the gloss in
Arabic script, which is our transliteration (in a mixed gloss, the Hebrew words stand in square brackets). The notes
identify the plants, drugs and diseases; a <span class="warnmark">⚠</span> marks a reading or rendering that is not
certain ({n_warn} notes in {n_warn_e} entries). The identifications of the plants and drugs were checked against
Immanuel Löw, <i>Die Flora der Juden</i> (4 vols., Vienna and Leipzig 1924–1934), in the transcription by I. M. Itkin
(<i>Immanuel Löw, Die Flora der Juden – digital edition</i>, v1.0.0, 2026, <a
href="https://doi.org/10.5281/zenodo.24701838">doi:10.5281/zenodo.24701838</a>, CC BY 4.0); the volume and page
numbers in the notes are those of the print. Löw lists this glossary itself, gloss by gloss, in vol. IV,
pp. 159–160.</p>

<p><b>The glossary as a table:</b> <a href="{table}.csv">CSV</a> (UTF-8, for a spreadsheet),
<a href="{table}.json">JSON</a>. One row for each entry: number, page, headword, Talmud place, gloss in Hebrew
letters, gloss in Arabic script, English, the <i>Arukh</i> entries, and the notes.</p>

<p>Epstein's introduction, notes and Hebrew rendering of the Arabic are the editor's own work. They are cited by
number or line (“Epstein n. ז”, “Epstein, n. to l. 16”) and summarized in a few words, not reproduced.</p>

<p class="cite"><b>Edition:</b> {cite}. Scan: <a href="https://hebrewbooks.org/9304">hebrewbooks.org/9304</a>,
PDF pp. 5–16.</p>
<p class="cite"><b>Translation and notes:</b> by Claude (Anthropic), directed and reviewed by Ezra Brand.</p>
"""

_S = _D.stats(CITE_EPSTEIN)
ABOUT, INDEX_BODY = ABOUT.format(**_S), INDEX_BODY.format(**_S)

WORK = {
    "schema": 1,
    "slug": "geonic-glossaries",
    "order": 42,
    "kind": "translation",
    "title": "*Geonic Glossaries of the Talmud*",
    "short_title": "*Geonic Glossaries*",
    "title_he": TITLE_HE,
    "author": "Rav Sherira Gaon (10th century) and other Geonim",
    "source_lang": "Judeo-Arabic and Aramaic",
    "status_label": "In progress · Rav Sherira Gaon on Gittin 67b–70b (112 entries)",
    "start": "part-01.html",
    "start_label": "Rav Sherira Gaon on Gittin",
    "summary": ("Judeo-Arabic glossaries of the Geonim on the Talmud, beginning with Rav Sherira Gaon's explanation of "
                "the remedies of Gittin 67b–70b (986/7), with an English translation, the glosses in Arabic script "
                "and a comparison with the Arukh."),
    "base_edition": {
        "label": "J. N. Epstein, Ginzei Kedem 5, Jerusalem 1934, pp. 7–12; scan on HebrewBooks",
        "scan_url": SCAN,
    },
    "method": ("The glossary entry by entry: the headword and the gloss as printed, with an English translation "
               "beside them; a note for each entry with the Talmud place, the gloss in Arabic script and the "
               "identification, checked against Löw's Flora der Juden (I. M. Itkin's transcription). Text proofread "
               "from the scan; Epstein's apparatus cited by reference only. "
               "The glossary is also offered as a table (CSV, JSON)."),
    "cite": "*Geonic Glossaries of the Talmud*, Judeo-Arabic text with English translation, ed. Ezra Brand. Open Seforim",
    "url": "https://openseforim.org/geonic-glossaries/",
    "repo": "https://github.com/openseforim/geonic-glossaries",
    "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"},
}
