# *Geonic Glossaries of the Talmud* (`תפסיר אלפאטׄ`)

Judeo-Arabic word lists of the Geonim on passages of the Babylonian Talmud, with an English translation. The first
part is Rav Sherira Gaon's glossary of the remedies of Gittin 67b–70b (*Tafsīr alfāẓ Mi she-aḥazo*, 986/7):
112 entries, from J. N. Epstein's edition in *Ginzei Kedem* 5 (Jerusalem 1934), pp. 7–12.

<!-- top block: made by openseforim-kit/scripts/readme_top_block.py; edit work.json, not these lines -->
**[Read it at openseforim.org/geonic-glossaries](https://openseforim.org/geonic-glossaries/)**

- **Status:** In progress · Rav Sherira Gaon on Gittin 67b–70b (112 entries)
- **Cite:** *Geonic Glossaries of the Talmud*, Judeo-Arabic text with English translation, ed. Ezra Brand. Open Seforim, <https://openseforim.org/geonic-glossaries/>.
- **Found a mistake?** [Open an issue](https://github.com/openseforim/geonic-glossaries/issues) on this repository.
<!-- end of top block -->

## Status

| Part | Text | Source | Status |
|---|---|---|---|
| 1 | Rav Sherira Gaon, glossary of *Mi she-aḥazo* (Gittin 67b–70b), 112 entries | Epstein, *Ginzei Kedem* 5, pp. 7–12 | Published |
| — | Rav Sherira's Talmud text of the chapter (pp. 3–6) | same | Not yet |
| — | A Gaon's glossary on Avodah Zarah 28a–b and other passages | Harkavy, *Teshuvot ha-Geonim* (1887), no. 47 | Not yet (the scan check is open) |

## Sources and method

- **Base text:** *Ginzei Kedem* 5, ed. B. M. Lewin (Jerusalem 1934); the glossary ed. J. N. Epstein from two Genizah
  witnesses (Oxford, Bodl. MS Heb. e. 77, and a Cambridge fragment). Scan: [HebrewBooks 9304](https://hebrewbooks.org/9304),
  PDF pp. 5–16. The text was proofread line by line against the scan.
- **Data:** `glossary.json` is the only source of the edition: one record for each entry (headword, Talmud place,
  gloss in Hebrew letters, gloss in Arabic script, English, notes, *Arukh* entries). Italics in the English and the
  notes are written `*…*`. The build makes the page files from it (`scripts/glossary_data.py`) and the table for
  download (`docs/data/geonic-glossaries-sherira.csv`, `.json`).
- **English and notes:** by Claude (Anthropic), directed and reviewed by Ezra Brand. Close and literal. Every gloss
  is given in Arabic script (our transliteration). Each entry is compared with Nathan of Rome's *Arukh* (Sefaria's
  text, Lublin 1883), and the Talmud places and Bible verses are checked against the Sefaria texts on disk.
  Uncertain readings and renderings are marked ⚠.
- **Plants and drugs:** checked on 19-Dec-2026 against Immanuel Löw, *Die Flora der Juden* (1924–1934), in the
  transcription by I. M. Itkin (*Immanuel Löw, Die Flora der Juden – digital edition*, v1.0.0,
  [doi:10.5281/zenodo.24701838](https://doi.org/10.5281/zenodo.24701838), CC BY 4.0). The notes give Löw's volume
  and printed page. Löw lists this glossary himself in vol. IV, pp. 159–160.
- **Page images:** `docs/scans/p007.jpg`–`p012.jpg`, made by `scripts/make_scans.py` from the proofreading's page
  images. Each image is cut at the rule under the Geonic text, so it shows the Geonic text only, not Epstein's
  Hebrew rendering or his notes (checked on all six pages, 19-Dec-2026).

## Rights

- The Geonic text is medieval and in the public domain.
- **Epstein's apparatus** (his introduction, notes, variants and Hebrew rendering of the Arabic) is the editor's
  own work. Epstein died in 1952, so it is free in Israel and the EU; but *Ginzei Kedem* 5 was published in 1934, and
  in the USA it may be protected until the end of 2029. So this edition cites Epstein's apparatus **only by short
  reference** ("Epstein n. ז", "Epstein, n. to l. 16") and does not reproduce it, until 2030. The full apparatus may
  be added from 1-Jan-2030.
- The English, the Arabic-script transcription and the notes: [CC BY-SA 4.0](LICENSE).

## For developers

The pages are built by GitHub Actions on every push and once a week (`.github/workflows/build.yml`, with the shared
build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html`, `docs/work.json` and `docs/data/`
are not committed. To preview locally: `py -3.13 -I scripts/build_site.py` (needs the kit:
`py -3.13 -m pip install --no-build-isolation -e ../openseforim-kit`). The page images: `py -3.13 -I scripts/make_scans.py`
(needs the proofreading's page images on disk, `config.PAGES_DIR`).
