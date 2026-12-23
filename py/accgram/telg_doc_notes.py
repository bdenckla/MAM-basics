"""Generate gh-pages/wlc/accgram/telg-doc-notes.html -- a deep-dive translation of
MAM's documentation (נוסח) notes on the five telisha-gedolah + geresh/gershayim
words: Genesis 5:29, Zephaniah 2:15, 2 Kings 17:13, Leviticus 10:4, and
Ezekiel 48:10.

This is the companion "deep dive" for the telg + gerstar exhibit in
almost-errors.html: that page argues the checker's representation choice; this
page renders, into English, what MAM's own variant-notes say about each word.
It is the telg analogue of ps17v14-mam-doc-notes.html (the Psalms 17:14 notes).

The English follows the policy of doc/english-translation-decisions.md, through
mb_misc/doc_note_english.py: terms and sigils are in unpointed Hebrew with a hover each,
the names that are whole words, such as Koren, are translated, and a note that opens with
"=" opens with "MAM =" here.  The verbatim Hebrew of each note is shown too, drawn
byte-exactly from MAM-with-doc via the ``telg_mam_doc_notes`` data module, and the
renderer raises on a quotation that is not in it.

MAM's sigil דפוסים, in the key and in every rendering, is "the printed tradition", as
the hebrew-prose skill's references/terminology.md says in its section on that sigil.
Each "the printed tradition" in a rendering has the hover of mb_misc/printed_tradition.py,
which explains it; the key's entry for it, which defines it, has none.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from accgram import accgram_site
from accgram import rtms_report
from accgram import telg_mam_doc_notes
from accgram.almost_errors_html_shared import (
    hbo,
    link,
    ref_display,
    unpointed,
    verse_links,
)
from mam_intro import sigla
from mb_cmn import paths
from mb_cmn import provenance
from mb_misc import doc_note_english
from py_html import wlc_utils_html as H

REPORT_TITLE = "MAM documentation notes on the telg + geresh/gershayim words"

# The five words, in the order almost-errors.html presents them: three
# same-letter (gn, zp, 2k), then two cross-letter (lv, ek).
_REFS = ("gn5:29", "zp2:15", "2k17:13", "lv10:4", "ek48:10")


# --------------------------------------------------------------------------- #
# English renderings, one text for each doc-part, in the constructs that
# mb_misc/doc_note_english.py lists.  It checks that each quotation is in the Hebrew.
# --------------------------------------------------------------------------- #
_EN: dict[str, tuple[str, ...]] = {
    "gn5:29": (
        (
            "MAM = {ל}, {ל1}, {ק3} and the method of {א} ($gershayim and $telisha_gedolah "
            "on the first letter, ‹זֶ֞֠ה›), because the $gershayim accent comes first in "
            "the chanting. And so in Dotan and in BHS, and with the transcriber since "
            "version 4.20, all of them following {כתי״ל} (and what Breuer’s list says of "
            "{כתי״ל}), and so in {מג״ה}, following the method of the Aleppo Codex. "
            "However, ‹{א(ס)} = ז֠ה֞ $trei_taamei [“two accents”]? Yes›, but the comment "
            "may only mean that there are two accents."
        ),
        (
            "{כתי״ו}, the ''tījān'', Sephardic manuscripts, the printed tradition and "
            "Koren have ‹{q:זֶ֠+ז֞ה}›, ‹זֶ֠֞ה› (that is, $telisha_gedolah and after it "
            "$gershayim), because the proper place of $telisha_gedolah is at the start of "
            "the first letter; and so in Breuer’s edition."
        ),
        (
            "The transcription{!} = זֶ֠ה ($telisha only), and this was even remarked on in "
            "earlier versions, although the $gershayim is visible too in {כתי״ל}."
        ),
    ),
    "zp2:15": (
        (
            "MAM = {א}, {ל}: ‹זֹ֞֠את› ($gershayim and $telisha_gedolah on the first "
            "letter, as is the practice [of {א}])"
        ),
        (
            "The printed tradition and Koren = ‹{q:זֹ֠+ז֞את}›, ‹זֹ֠֞את› ($telisha and "
            "$gershayim on the first letter), and so in Breuer’s edition (and even in "
            "{מג״ה}, contrary to the Aleppo Codex, and contrary to {מג״ה} itself at "
            "Genesis 5:29; 2 Kgs. 17:13{!})."
        ),
    ),
    "2k17:13": (
        (
            "MAM = {ל} and the method of {א}: ‹שֻׁ֝֩בוּ› ($geresh and $telisha_gedolah at "
            "the head of the word in the Aleppo Codex, in keeping with the method of the "
            "Aleppo Codex; compare Ezekiel 48:10; Zephaniah 2:15), and following them in "
            "{מג״ה}."
        ),
        (
            "{ק} = ‹{q:שֻׁ֠+ש֜בוּ}›, ‹שֻׁ֠֜בוּ›, and so it is in Koren, in the printed "
            "tradition and in Breuer’s edition."
        ),
        (
            "The transcription = שֻׁ֠֜בוּ according to the transcriber, up to version "
            "4.16; the transcription = שֻׁ֝֠בוּ from version 4.18, and according to Breuer "
            "and Dotan, on the basis of the context. This word also has a masorah circle, "
            "and it seems that Breuer and Dotan reported the second circle, and the "
            "transcriber (in the earlier versions) the first circle."
        ),
    ),
    "lv10:4": (
        (
            "{ש1} and the method of {א} = קִ֞֠רְבוּ ($gershayim before $telisha_gedolah on "
            "the first letter); compare Ezekiel 48:10. However, {א(ס)} = ‹ק֠רב֞ו "
            "{h:תרין טעמים} [“two accents”]? Yes›"
        ),
        (
            "{ל}, {ל1}, {ב}, {ש}, {ו?} = קִ֠רְב֞וּ (each accent on the letter proper to "
            "it), and so it is in the printed tradition, in Koren and in Breuer’s editions "
            "(and even in {מג״ה}, contrary to the method of the Aleppo Codex{!})."
        ),
        "{ק3!} = קִ֞רְב֠וּ",
    ),
    "ek48:10": (
        "{א} = ‹וּ֜֠לְאֵלֶּה›, ‹{q:וּ֜+וּ֠לְאֵלֶּה}›, as is its practice",
        (
            "{ק} = וּ֠לְאֵ֜לֶּה, and so in the printed tradition, in Koren and in Breuer’s "
            "edition (and even in {מג״ה}, contrary to the Aleppo Codex{!}). And so too in "
            "the transcription (apparently following BHS), contrary to {כתי״ל}."
        ),
        (
            "{ל} = ‹וּ֜֠לְאֵ֜לֶּה›, ‹{q:וּ֜+וּ֠לְאֵ֜לֶּה}› (with a doubled $geresh accent, "
            "on the {h:ו} and on the {h:א}, where the first shows that it is chanted "
            "first, and the second shows the place where it is chanted)."
        ),
    ),
}

# What the page itself says after a note's English.
_REMARKS = {
    "ek48:10": (
        "The last clause is the clearest statement in these notes of why a prepositive"
        " accent and its impositive partner can land on different letters of the same"
        " chanted word."
    ),
}

# The key's three tables. The sigils' meanings are the hovers of mam_intro/sigla.py.
_SIGLA_KEY = (
    "א",
    "א(ס)",
    "ל",
    "כתי״ל",
    "ל1",
    "ק",
    "ק3",
    "ש",
    "ש1",
    "ב",
    "ו",
    "כתי״ו",
    "מג״ה",
)
_NAMES_KEY = (
    ("the method of {א}", "שיטת-א", "the general practice of the Aleppo Codex"),
    ("the ''tījān''", "תיגאן", "the Yemenite manuscripts (the Tāj tradition)"),
    ("Dotan", "דותן", "Dotan’s editions and writings"),
    ("Breuer", "ברויאר", "Breuer’s editions and writings"),
    ("Koren", "קורן", "the Koren edition"),
    (
        "the printed tradition",
        "דפוסים",
        (
            "the customary text of a selection of widespread editions from the 19th and"
            " early 20th centuries, in the lineage of the second Venice Miqra’ot"
            " Gedolot; the notes cite that Venice edition, and Koren, apart"
        ),
    ),
    ("BHS", "BHS", "Biblia Hebraica Stuttgartensia"),
    (
        "the transcriber",
        "המקליד",
        "the transcriber of the Westminster/UXLC text of the Leningrad Codex",
    ),
    ("the transcription", "הקלדה", "the typed WLC text itself"),
    (
        "masorah circle",
        "עיגול מסורה",
        "the circellus that flags a word as bearing a masoretic note",
    ),
)
_TERM_KEY = (
    (
        "תלישא גדולה",
        "telisha gedolah — a prepositive disjunctive, written at the head of its chanted word wherever it is chanted",
    ),
    (
        "גרש / גרשיים",
        "geresh / gershayim — impositive disjunctives, written on the stressed letter",
    ),
    (
        "תרי טעמי / תרין טעמים",
        "“two accents” (Aramaic) — a masoretic note recording that the word bears two accents",
    ),
)


def _intro_section() -> tuple[object, ...]:
    return (
        H.heading_level_1(REPORT_TITLE),
        H.para(
            (
                "An English rendering of MAM's documentation (",
                unpointed("נוסח"),
                ", text-variant) notes on the five chanted words that carry both a"
                " telisha gedolah (“telg”) and a geresh or gershayim (a"
                " “gerstar”). It is the deep-dive companion to the ",
                link("telg + gerstar exhibit", "almost-errors.html"),
                " on the “almost errors” page, which argues why the checker keeps"
                " both accents; here we simply translate what MAM's own notes say"
                " about each word. Source: ",
                link(
                    "MAM-with-doc",
                    accgram_site.href("MAM-with-doc/index.html"),
                ),
                ".",
            )
        ),
        H.para(
            "The telisha gedolah is prepositive — written at the very head of its"
            " chanted word no matter where that word is stressed — while the geresh or"
            " gershayim is impositive, written on the stressed letter. So when"
            " the stress is initial the two marks crowd onto the first letter"
            " (the same-letter words: Genesis 5:29, Zephaniah 2:15, 2 Kings"
            " 17:13), and when it is not they land on different letters of the"
            " one chanted word (the cross-letter words: Leviticus 10:4, Ezekiel 48:10)."
            " Most of what these notes argue is the relative order of the two"
            " marks on a shared letter — which one “is read first” —"
            " and which sources have which first. In 2 Kings 17:13 the leading"
            " mark is technically a geresh muqdam, which the checker reads as a"
            " geresh."
        ),
        H.para(
            (
                "Some conventions of the notes, which their English keeps: “X = Y”"
                " means that source X has Y, and a note that opens with “=” has MAM"
                " itself before it, so its English opens with “MAM =”. An exclamation"
                " mark beside a source, as in “X! = Y”, marks what X has as striking or"
                " unexpected (for instance a transcript or edition that departs from"
                " the codex it otherwise follows); one that ends a clause is the same"
                " emphasis on the clause. A question mark beside a source marks doubt."
                " Sigils and terms are in Hebrew, and hovering over one shows its"
                " meaning or its transliteration. Square brackets hold our additions."
                " The lemma shown in each heading is the chanted word as it appears in"
                " MAM-with-doc — the note states exactly what MAM adopts. See the ",
                link("key", "#key"),
                " for the sigils, the translated names and the accent terms.",
            )
        ),
    )


def _key_section() -> tuple[object, ...]:
    def _key_table(headings: tuple[str, ...], rows, attrs) -> object:
        header = H.table_row_of_headers(headings)
        body = tuple(H.table_row_of_data(row, attrs) for row in rows)
        return H.table((header, *body), {"class": "limited-width"})

    def _in_hebrew(text: str) -> object:
        # A sigil or a term has no point or accent: it keeps the surrounding font.
        return unpointed(text) if any("֐" <= ch <= "׿" for ch in text) else text

    rtl = {"dir": "rtl"}
    sigla_rows = [(unpointed(s), sigla.EXPANSIONS[s][1]) for s in _SIGLA_KEY]
    names_rows = [
        (_english_name(english), _in_hebrew(hebrew), meaning)
        for english, hebrew, meaning in _NAMES_KEY
    ]
    term_rows = [(_in_hebrew(term), meaning) for term, meaning in _TERM_KEY]
    return (
        H.heading_level_2("Key to the sigils", {"id": "key"}),
        H.heading_level_3("Sigils that stay in Hebrew"),
        _key_table(("sigil", "meaning"), sigla_rows, (rtl, None)),
        H.heading_level_3("Names and phrases that are translated"),
        _key_table(("English", "Hebrew", "meaning"), names_rows, (None, rtl, None)),
        H.heading_level_3("Accent terms and masoretic notation"),
        _key_table(("term", "meaning"), term_rows, (rtl, None)),
    )


def _english_name(text: str) -> object:
    """A translated name as the renderings have it, but for the printed tradition's hover:
    the key itself defines that."""
    if text == "the printed tradition":
        return text
    return tuple(doc_note_english.elements(text))


def _hebrew_blockquote(note: dict) -> object:
    """The verbatim Hebrew note, RTL, for checking the English against."""
    contents: list[object] = [H.para(note["intro"])]
    if note["parts"]:
        contents.append(H.unordered_list(tuple(note["parts"])))
    return H.blockquote(tuple(contents), {"dir": "rtl", "lang": "hbo"})


def _note_section(bcv: str, note_he: dict) -> tuple[object, ...]:
    hebrew = (note_he["intro"], *note_he["parts"])
    intro, *parts = (
        tuple(doc_note_english.translation(english, hebrew_part))
        for english, hebrew_part in zip(_EN[bcv], hebrew, strict=True)
    )
    items: list[object] = [
        H.heading_level_2((ref_display(bcv), " — ", hbo(note_he["lemma"]))),
        verse_links(bcv),
        H.para(intro),
    ]
    if parts:
        items.append(H.unordered_list(tuple(parts)))
    if bcv in _REMARKS:
        items.append(H.para(_REMARKS[bcv]))
    items.append(H.para(H.small("MAM’s note, verbatim:")))
    items.append(_hebrew_blockquote(note_he))
    return tuple(items)


def _load_notes() -> dict:
    return telg_mam_doc_notes.NOTES


def render_body_contents() -> tuple[object, ...]:
    notes = _load_notes()
    sections: list[object] = [*_intro_section(), *_key_section()]
    for bcv in _REFS:
        sections.extend(_note_section(bcv, notes[bcv]))
    wrapper = H.div(tuple(sections), {"class": "goerwitz-tms-width-limited"})
    return (wrapper,)


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def default_html_out_path(repo_root: Path) -> Path:
    return paths.wlc_pages_dir() / "accgram" / "telg-doc-notes.html"


def add_args(parser: argparse.ArgumentParser, repo_root: Path) -> None:
    parser.add_argument(
        "--html-out",
        type=Path,
        default=default_html_out_path(repo_root),
        help="Output HTML path for the telg documentation-notes page.",
    )


def run(args: argparse.Namespace) -> None:
    html_out: Path = args.html_out
    html_out.parent.mkdir(parents=True, exist_ok=True)
    H.write_html_to_file(
        body_contents=render_body_contents(),
        write_ctx=H.WriteCtx(
            title=REPORT_TITLE,
            path=str(html_out),
            html_comment=provenance.generated_html_comment(__file__),
        ),
        path_to_style=rtms_report.path_to_gh_pages_style(html_out),
    )
    print(f"HTML: {html_out}")
