# Geonic glossaries of the Talmud: plan for an Open Seforim edition

Written 19-Dec-2026. Status: plan only. Nothing is translated, and no repository exists yet.
Follows `openseforim-site\NEW_READER.md`.

## 1. What goes in

| Part | Text | Source | State |
|---|---|---|---|
| 1 | Rav Sherira Gaon, Talmud text of *Mi she-aḥazo* (Gittin 67b–70b) as he copied it, with the edition's variants | *Ginzei Kedem* V (1934), pp. 3–6, ed. J. N. Epstein | proofread (`v5-sherira\proof\p003`–`p006`) |
| 2 | Rav Sherira Gaon, *Tafsir alfāẓ Mi she-aḥazo*: about 230 Aramaic headwords with Judeo-Arabic glosses; below them the edition's Hebrew rendering | same, pp. 7–12 | proofread (`p007`–`p012`) |
| 3 | A Gaon's glossary: Avodah Zarah 28a–b medical words, then wine words and other passages (the Arabic words are marked בטיית, "in Arabic") | Harkavy, *Teshuvot ha-Geonim* (Berlin 1887), no. 47 | typed text on Sefaria; to be checked against a scan of Harkavy |

Epstein's introduction (pp. 1–2) goes on the background page, as a summary with references, not as a translated part
(see §2).

Possible later parts, kept out of this first plan: the Geonic commentary on Tohorot (candidate
`geonim-perush-tohorot`, Epstein 1921–24), and other word lists in *Ginzei Kedem* (`arukh\data\GINZEI-KEDEM.md`).

**Rejected: D. Greenberger's Shabbat glossary of Rav Sherira** (*Ginzei Kedem* 9, 2003). It is in copyright.

## 2. Rights: a decision for the owner

- The Geonic texts are medieval. Harkavy (1887) is public domain everywhere.
- Epstein died in 1952, so his introduction, notes and Hebrew rendering are free in Israel and in the EU (life + 70).
- **USA:** *Ginzei Kedem* V was published in Jerusalem in 1934. The checklist rule (§1, "published before 1931") does
  not cover it.
  - A foreign work of 1934 that was still protected at home in 1996 was restored under the URAA. It then runs
    95 years from publication, so to the end of 2029.
  - I have not checked whether the Israeli term in 1996 still covered it.
  - Options:
    - (a) Publish the Geonic text, our English and our own notes now. Give Epstein's variants and notes only as short
      references ("Epstein, n. 12: the other witnesses read …"), and add the full apparatus in 2030.
    - (b) Publish all of it now, as the EU/Israel rule allows.
    - (c) Wait.

  My recommendation: (a). The Hebrew rendering under the Arabic counts as the editor's work under the same rule.
- **Decision (owner, 19-Dec-2026): option (a).**
  - Publish now: the Geonic text, our English and our own notes.
  - Epstein's introduction, notes and Hebrew rendering are used only as short references and summaries.
  - The full apparatus may be added from 1-Jan-2030.
  - For the transcription, keep the Geonic text and Epstein's apparatus in separate files, so that the build can
    leave the apparatus out until then.

## 3. Base text and checks

1. **Second look at the doubts.** Each page file has a `## doubts` list: ט/מ in the 1-bit scan, some ד/ר, two
   Arabic-script words in the notes, and superscript marks. One agent settles them against enlarged crops, and I
   check its changes.
2. **Manuscripts.** Look for images of Oxford, Bodl. MS Heb. e. 77, fols. 45a–48b (Genizah; Bodleian Digital or
   FGP) and of the Cambridge fragment Epstein calls "G. 2" (probably a T-S shelfmark; FGP).
   - If images exist, the edition can link each leaf mark ([דף 46 a]) to the manuscript page.
   - Epstein's print stays the base text.
3. **One correction to a proofreader's note.** On p. 8, "(וכתב יוסף בן מנשה בכט ידה לנפסה)" is the scribe's
   colophon in Judeo-Arabic ("Joseph ben Menasseh wrote it in his own hand, for himself"), with Epstein's note כט
   ("afterwards in another hand: …").
   - It is not a heading of the Hebrew rendering. Fix the doubts line, and tag it as a colophon row in the edition.
4. **Harkavy no. 47.** Check Sefaria's text against a scan of Harkavy 1887 (archive.org or HebrewBooks), as for
   any typed text (NEW_READER §4: before the translation).

## 4. Shape of the reader

The glossary is a table, so each row is one entry:

| Column | Content |
|---|---|
| Headword | the Aramaic lemma as the Gaon writes it (from the `{…}` marks: 231 in the files) |
| Talmud | the place in Gittin (daf and line), found with `tools\corpus_find.py --work Gittin`; the Bavli form where it differs |
| Gloss | the Judeo-Arabic, as printed |
| Arabic | the same in Arabic script (our transliteration). It makes the gloss readable to Arabists and searchable. Mark it as ours |
| English | a close, literal translation of the gloss |
| Notes | identification of plants, drugs and diseases; Epstein's variants (as references, see §2); links |

- **Part 1** (the Talmud text) is a plain two-column reader: the Gaon's text beside the Bavli on disk, with the
  differences marked. It is a witness to the text of the chapter.
- **Links**, the main gain for the other readers:
  - each headword to its entry in our *Arukh* reader, where the entry exists (`rapoport-toladot\data\arukh_index.json`);
  - each Talmud place to Sefaria;
  - plant names to Löw's *Flora* (our `low-flora` project) and to Lev and Amar, *Practical Materia Medica* (2008), by
    reference.
- **Builder:** no shared builder has a glossary table. Use `oskit.oslib`, "line-aligned readers", with the row
  parsing in the reader, and ask before a long script. If a later glossary uses the same table, it goes into the kit.
- **Scan:** page images for the Scan button come from the HebrewBooks PDF (`docs/scans/pNN.jpg`,
  `scripts/make_scans.py`).
- **Phone layout:** the source columns come before the English.

## 5. Translation

- One English unit per entry. The style is close, literal and academic. The rules from `judaica\AGENTS.md` apply:
  - Arabic for "the language of Ishmael" and the like.
  - בטיית → "in Arabic".
  - ⚠ notes for unsure renderings, with no silent guess.
- The work is Judeo-Arabic, so the brief asks the translator to:
  1. write the Arabic in Arabic script first;
  2. then translate it;
  3. give the classical Arabic dictionary form of each plant or drug name (for example חלבה = ḥulba, fenugreek;
     תלתן = fenugreek).

  The edition's Hebrew rendering is a check, not the source.
- **Size:** about 230 entries in Part 2 and about 40 in Part 3. That is three agents of about 80 entries each, plus
  one agent for Part 1 (alignment with the Bavli, no translation needed beyond the variants). From the Maggid and
  Ma'aseh Shimshon runs, expect about 0.3–0.5 million tokens in all.
- The owner approves the English before it is published.

## 6. Steps

1. **Owner decisions:** the rights option (§2: done, option (a)); the title and slug (proposal: *Geonic Glossaries of the Talmud*,
   `geonic-glossaries`); whether Part 1 goes in.
2. `RESEARCH.md` from what is known (this session's survey: not online as text; the bibliography in
   `arukh\data\GINZEI-KEDEM.md`), and `GPT-SEARCH-PROMPT.md` for a second search: the manuscripts, Epstein's
   reprint in his *Meḥkarim*, Lewin's *Otzar ha-Geonim* on Gittin (1941), studies of the glossary.
3. A candidate file in `openseforim-candidates` (`status: researched`).
4. Settle the doubts (§3.1), and fix the colophon note (§3.3).
5. Harkavy no. 47: scan check.
6. Pilot: 20 entries of Part 2 through the full pipeline (Arabic script, English, Talmud place, *Arukh* link). The
   owner looks at the pilot before the rest is run.
7. The rest of the translation, the build, the background page, publishing (repo `openseforim/geonic-glossaries`,
   GitHub Actions, Zenodo).

## 7. Files so far

- Scan: `D:\Claude\judaica\openseforim-scans\scans\ginzei-kedem\ginzei-kedem-5_hebrewbooks_9304.pdf` (PDF pp. 5–16)
- Proofread pages: `D:\Claude\judaica\openseforim-scans\scans\ginzei-kedem\v5-sherira\proof\p001`–`p012.txt`, and
  all of them in `…\v5-sherira\sherira-mi-sheahazo.proof.txt`
- OCR scripts: `…\v5-sherira\scripts\`
- Notes and bibliography: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\data\GINZEI-KEDEM.md`
- Harkavy: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\Responsa\Teshuvot HaGeonim (Harkavy).json`,
  `text[46]` (8 segments)

## 8. Progress, 19-Dec-2026

- `RESEARCH.md` and `GPT-SEARCH-PROMPT.md` are written. The candidate file `openseforim-candidates\candidates\
  geonim-glossaries-talmud.md` is pushed (status researched).
- **Doubts pass:** an agent settled 93 of the 167 doubts lines on enlarged crops and changed about 20 words.
  - I restored 10 of its changes. In this 1-bit scan, ה prints closed like ח, and ס/ם and ה/ת blur. The agent had
    read the pixels literally (נלדקת for Nöldeke, לחלן for להלן).
  - **Rule:** where the image cannot decide between these letters, keep the reading that makes sense, and keep a
    doubts line (`v5-sherira\scripts\revert.py`).
- **Pilot:** 20 entries are done (`PILOT-20.md`). The owner decides the four points at its head before the main run.
- Harkavy no. 47: the scan check is not done; a scan of Harkavy 1887 must be found (a download needs the owner's OK).
- **All entries done (19-Dec-2026):** 112 entries (the earlier "about 230" counted each headword twice: once in the
  Arabic, once in the Hebrew rendering). Pages 7–12: 25, 22, 19, 21, 16, 9. 67 ⚠ notes. Files: `glossary.json`,
  `GLOSSARY-DRAFT.md` (copies of `v5-sherira\entries\glossary.json`, joined by `scripts\join_entries.py`).
- **Löw checked (19-Dec-2026):** the plant and drug notes were checked against I. M. Itkin's transcription of Löw,
  *Die Flora der Juden* (v1.0.0, DOI 10.5281/zenodo.24701838, CC BY 4.0; on disk in `corpora\loew-flora-itkin\`).
  Löw lists this glossary himself, gloss by gloss, in vol. IV, pp. 159–160.
  - Checked: 39 entries (every note that cited Löw from the contents, or said "from memory" or "Löw not checked").
  - Confirmed: 28 (2, 3, 5, 7, 18, 21, 22, 25, 26, 30, 33, 34, 35, 36, 41, 53, 59, 61, 66, 76, 77, 81, 89, 90, 99,
    100, 101, 110).
  - Corrected: 1 (111, ḥandaqoqi: melilot → clover, *Trifolium fragiferum*, Löw II 473–474).
  - Löw disagrees, English kept with ⚠ and both views: 7 (4, 6, 29, 44, 64, 69, 94). In each the English renders the
    Gaon's own words; Löw's view concerns the Talmud's plant or another reading.
  - Not found in Löw: 2 (80 *al-mūsh*, 98 *sākil*). Not a plant: 1 (73, a fish).
  - Italics: every transliteration (Arabic, Persian, Aramaic, Hebrew), the Latin names and the titles in the English and
    the notes are now in `*…*` (322 strings changed). Backup of the data before both changes:
    `glossary.before-19dec.json`.
- **Not settled:** Epstein's notes on pp. 9–12 go by line; the entries cite them as "n. to l. N". Unify the form
  before the build.
- **Part 2 published (19-Dec-2026):** Rav Hai Gaon on Avodah Zarah, Harkavy nos. 46–47, 57 entries
  (`part-02.html`; anchors `#h46-1` … `#h47-49`; table `docs/data/geonic-glossaries-hai-avodah-zarah.*`).
  - No. 46 (Persian festivals, Avodah Zarah 11b) translated: 8 entries (`harkavy47/harkavy46.json`, checked against
    the print p. 22; Harkavy's notes ה–יא and his end-note p. 350 translated). Open: *Musardi* and *Ṭiryasqi* not
    identified; יום החודש (Nawrūz?), שמעמידין, כגוני/בבד, פאדר, and "beginning of summer and winter" for Mihragān
    carry ⚠. The Persian identifications are from memory, marked "to check".
  - No. 47: entry 3 now reads "[read *al-thayyil*]", on Harkavy's correction אלתׄיל; entry 49's date is [993].
  - *Arukh*, Part 2: agrees 21, in part 9, disagrees 4, no entry or no passage 23.
  - Page images: Harkavy pp. 22–24 whole (`docs/scans/p022`–`p024.jpg`, `scripts/make_scans.py harkavy`).
  - Citations in the notes of both parts are now `a.ref` links that open the site's pop-up (Talmud, Rashi,
    R. Ḥananel, Onkelos by `glossary_data.py`; Bible and Mishnah by `oskit.cite`). The *Arukh* links are unchanged.
- **Part 3 published (19-Dec-2026):** three short glossaries, 14 entries (`part-03.html`; anchors `#h394-1` …
  `#h394-7`, `#h245-1`, `#h245-2`, `#hawi-1` … `#hawi-5`; table `docs/data/geonic-glossaries-part3.*`; data in
  `part3/*.json`, scratch in `part3/work/`, git-ignored).
  - Harkavy no. 394 (Berakhot 44b, six remedies; pp. 208–209): 7 entries, checked against the print; Harkavy's
    notes and end notes (pp. 375, 379) translated. The *Arukh* (Letter Resh 240) quotes it under Rav Hai's name.
    Open: אללבלאב (⚠), Harkavy's כרוב → כרנב kept as his correction.
  - Harkavy no. 245 (pp. 122–123): only the two word explanations (גונדרפוס, קורדיאקוס); the part on Rav Bibi is
    not a glossary and is not translated (said in the introduction).
  - Rav Hai, *al-Ḥawi*, end of book 5 (*Ginzei Kedem* III, pp. 69–71, Oxford MS Heb. e. 74): 5 entries. Not a word
    list: reconciliations of texts, and the colophon (Iyyar 1368 Sel. [1057], the copyist's date). Kraken OCR in
    `D:\Claude\judaica\openseforim-scans\scans\ginzei-kedem\v3-hawi\`, proofread line by line
    (`proof\hawi.proof.txt`). Open readings (⚠): אנהאל, טבע (read סבט?), אלפציל, אלגזו, a lost word before
    אלמדה, דכרת, *al-awṣāf al-maʿnawiyya*.
  - Rights: section יג is by the journal's editor B. M. Lewin (1879–1944); the Hebrew rendering by David Yellin
    (1864–1941). Both died before 1956 and the volume is of 1925 (public domain in the USA): the editor's notes
    are translated in full ("Editor n. …"); the introduction is summarized.
  - *Arukh*, Part 3: agrees 7, in part 1, disagrees 1, no entry or no passage 5.
  - Page images: Harkavy pp. 122–123, 208–209 (`p122`…`p209.jpg`), *Ginzei Kedem* III pp. 69–71 (`g069`–`g071.jpg`),
    `scripts/make_scans.py part3`. Notes now link "Sherira, entry N", "no. 47, entry N", "entry N of no. 394".
