"""What explains a page: the key under its first table, its signs and terms, its sources, and how it was made."""

import html
import re

from intro_doc_evidence import html_parts as H
from mam_intro import sigla, terms as intro_terms

# a pattern that a page's text has when it names a source -> the source.  @BTJC@ is the short name of Breuer's book
# on the Jerusalem Crown, in parentheses, on a page that uses it.
SOURCES = (
    (
        r"Da’at Miqra",
        "<b>Breuer’s lists and notes in Da’at Miqra</b>: Mordechai Breuer, “The Text and Its Sources”, at the front of"
        " the volumes of the series Da’at Miqra (Jerusalem: Mossad Harav Kook). The list has places where Breuer’s"
        " sources differ, and what each of them has. It leaves out, among other things, most differences in gaya marks"
        " and some errors of the scribes. Square brackets around a page number are the volume’s.",
    ),
    (
        r"Breuer, The Biblical Text|The Biblical Text in the Jerusalem Crown",
        "<b>The Biblical Text in the Jerusalem Crown Edition</b>@BTJC@: Mordechai Breuer,"
        ' <span data-hebrew-plural-ok="the title that the book gives itself in English">The Biblical Text in the'
        " Jerusalem Crown Edition and Its Sources in the Masora and Manuscripts</span> (Jerusalem: Keren Ha-Masora, 2003;"
        " in Hebrew). It is about the letters and the Masorah.",
    ),
    (
        r"Jerusalem Crown(?! Edition)",
        "<b>The Jerusalem Crown</b> (2000): an edition of the Bible that Yosef Ofer edited according to Breuer’s method."
        " It follows the Aleppo Codex where that survives, and the Leningrad Codex elsewhere. Its lists say what the"
        " manuscript has where the edition departs from it, apart from some kinds of difference, such as the Leningrad"
        " Codex’s spellings in the Torah, the points of the divine names, and the qere notes in the margin.",
    ),
    (
        r"Dotan|Biblia Hebraica Leningradensia",
        "<b>Dotan’s edition</b>: Aron Dotan, Biblia Hebraica Leningradensia (2001), an edition of the Leningrad Codex."
        " Its Appendix A lists places where Dotan’s text departs from the codex.",
    ),
    (
        r"Biblia Hebraica Stuttgartensia",
        "<b>BHS</b>: Biblia Hebraica Stuttgartensia, an edition of the Leningrad Codex (5th edition, Stuttgart: Deutsche"
        " Bibelgesellschaft, 1997). Gérard E. Weil edited its Masorah. The image is from"
        ' <a href="https://archive.org/details/biblia-hebraica-stuttgartensia-bhs-5th_202210">a copy at the Internet'
        " Archive</a>. Weil’s preface was read in the Russian translation at the front of that copy.",
    ),
    (
        r"Biblia Hebraica Quinta",
        "<b>BHQ</b>: Biblia Hebraica Quinta, the edition of the Leningrad Codex that is to replace BHS. Its volume 18, the"
        " Megilloth, is of 2004.",
    ),
    (
        r"Masora Thesaurus",
        "<b>The Masora Thesaurus</b>: Aron Dotan and Nurit Reich’s collection of the Masoretic notes of the Leningrad Codex,"
        " arranged by the words that the notes are about. It is part of the Bible program Accordance.",
    ),
    (
        r"the facsimile edition of 1998",
        "<b>The facsimile edition of 1998</b>: The Leningrad Codex: A Facsimile Edition, edited by David Noel Freedman (Grand"
        " Rapids: Eerdmans, 1998). Its photographs are the ones that Sefaria shows in color, and most of its pages are"
        ' printed in black and white. The image is from <a href="https://archive.org/details/Leningrad_Codex">a scan at the'
        " Internet Archive</a>.",
    ),
    (
        r"\bCoS\b",
        "<b>@CoS@</b>: Mordechai Breuer’s book on the accents, in Wengrov’s English translation.",
    ),
    (
        r"\bITM\b",
        "<b>@ITM@</b>: Israel Yeivin’s introduction to the Masorah, translated and edited by E. J. Revell (1980).",
    ),
    (
        r"The Aleppo Codex of the Bible",
        "<b>The Aleppo Codex of the Bible</b>: Israel Yeivin, The Aleppo Codex of the Bible: A Study of Its Vocalization"
        " and Accentuation (Jerusalem: Magnes, 1968; in Hebrew).",
    ),
    (
        r"The Biblical Masorah",
        "<b>The Biblical Masorah</b>: Israel Yeivin, The Biblical Masorah, edited by Yosef Ofer (2003; in Hebrew).",
    ),
    (
        r"Golinets",
        "<b>Golinets</b>: Viktor Golinets, “Dageš, Mappiq, Specks on Vellum, and Editing of the Codex Leningradensis”, in"
        " the journal KUSATU, volume 15 (2013).",
    ),
    (
        r"Penkower",
        "<b>Penkower</b>: Jordan S. Penkower, New Evidence for the Pentateuch Text in the Aleppo Codex (Ramat Gan:"
        " Bar-Ilan University Press, 1992; in Hebrew).",
    ),
    (
        r"Wickes",
        "<b>Wickes</b>: William Wickes, A Treatise on the Accentuation of the Twenty-One So-Called Prose Books of the Old"
        " Testament (Oxford, 1887).",
    ),
    (
        r"Haketer",
        "<b>Mikra’ot Gedolot Haketer</b>: the edition of Bar-Ilan University, edited by Menachem Cohen. Its digital"
        " edition is at mgketer.org.",
    ),
    (
        r"\bKoren\b",
        "<b>Koren</b>: the Koren edition of the Hebrew Bible (Jerusalem, 1962).",
    ),
    (
        r"The Koren Classic Tanakh",
        "<b>The Koren Classic Tanakh</b>: the printing of Koren that the image here is from (Classic Edition, Large Size;"
        " Koren Publishers Jerusalem, 2020).",
    ),
    (
        r"Minḥat Shai",
        "<b>Minḥat Shai</b>: a work on the text of the Bible by Yedidyah Shelomoh Raphael Norzi, one of the later scholars of"
        " the Masorah.",
    ),
    (
        r"Simanim Tanakh",
        "<b>The Simanim Tanakh</b>: an edition of the Hebrew Bible (Feldheim, 2008), based in part on the Aleppo Codex.",
    ),
    (
        r"Mechon Mamre",
        "<b>Mechon Mamre</b>: an online edition of the Hebrew Bible, based on Breuer’s editions.",
    ),
    (
        r"\bWLC\b",
        "<b>WLC</b>: the Westminster Leningrad Codex, a digital transcription of the Leningrad Codex from which MAM began.",
    ),
    (
        r"\bUXLC\b",
        "<b>UXLC</b>: the Unicode/XML Leningrad Codex at tanach.us, a digital transcription that began from WLC. Its"
        " change records say what it has changed since, and why.",
    ),
)

# a Hebrew term of the passages, or of a book's translation -> what it is; its transliteration is its hover's
TERMS = {
    "דגש": "the dot inside a letter",
    "געיה": "another name of the meteg",
    "הטעם התחתון": "the lower cantillation of the Decalogue, which divides it by verses",
    "הטעם העליון": "the upper cantillation of the Decalogue, which divides it by commandments",
    "תחתון": "the lower cantillation of the Decalogue, which divides it by verses",
    "עליון": "the upper cantillation of the Decalogue, which divides it by commandments",
    "חולם": "a vowel point, a dot above the letter",
    "חטף": "a shewa with the points of a short vowel beside it",
    "חטף פתח": "a shewa with a pataḥ beside it",
    "חטף קמץ": "a shewa with a qamats beside it",
    # The next two are Ben's definitions, of 2026-12-31, nearly in his words.  The points of a pointed ketiv belong to
    # the qere, so no page may call them the ketiv's.
    "כתיב": "the official letter-text for a given word. If those letters are pointed, those points belong to the qere,"
    " even though they are shown against the ketiv letters.",
    "קרי": "the phonetic notation (letters and points) for how a given word should, in practice, be read aloud"
    " (including chanting). The points of the qere may be shown against the ketiv letters and/or against the qere"
    " letters.",
    "לגרמיה": "a disjunctive accent, which has a stroke after its atom",
    "מונח": "a conjunctive accent",
    "מקף": "the hyphen that joins atoms into one chanted word",
    "מרכא": "a conjunctive accent",
    "סילוק": "the accent at the end of a verse; it looks like a meteg",
    "פזר": "a disjunctive accent",
    "פסק": "a stroke after an atom",
    "פתח": "a vowel point, a line",
    "קמץ": "a vowel point, a line with a dot below it",
    "קמץ חטוף": "another name of the qamats qatan",
    "קמץ קטן": "the qamats that is a short o",
    "קמץ רחב": "the qamats that is a long a; also called qamats gadol",
    "רביע": "a disjunctive accent, a dot above the letter",
    "רביע גדול": "a disjunctive accent of the poetic verses",
    "שווא": "two dots, one above the other",
    "שוא": "two dots, one above the other",
    "שווא נע": "a shewa that is pronounced",
    "תביר": "a disjunctive accent",
    "טפחא": "a disjunctive accent",
}
# the terms whose hover says by itself what they are
_EXPLAINED = {intro_terms.HEBREW[key] for key in intro_terms.EXPLANATIONS}
_MASORAHS = (
    ("masorah qetannah", "Masorah Parva (masorah qetannah)"),
    ("masorah sofit", "Masorah finalis (masorah sofit)"),
    ("masorah gedolah", "Masorah Magna (masorah gedolah)"),
)
PRINTED = "the printed tradition"
EXCLAMATION = "An exclamation mark means an error, or something unusual, in a manuscript or in a transcription of one."


def _hovered(markup):
    """Each sign, term and phrase that has a hover, with the hover's words."""
    found = re.findall(
        r'<(abbr|span) class="explained"[^>]*title="([^"]*)"[^>]*>(.*?)</\1>', markup
    )
    return {
        (
            " ".join(html.unescape(re.sub(r"<[^>]+>", "", inner)).split()),
            html.unescape(title),
        )
        for _, title, inner in found
    }


def key(both, passages, own):
    """The line under a page's first table that says what the signs in its passages mean.

    both is the HTML of the first table, passages that of every passage of the page, and own has the page's own
    sentences.
    """
    text = re.sub(r"<[^>]+>", "", passages)
    out = (
        ["The highlighted words are the ones in question."] if "<mark>" in both else []
    )
    if "*" in text:
        out.append(
            "In the Introduction’s lists an asterisk marks the text that MAM adopts."
        )
    if "?" in text:
        out.append("A question mark means doubt.")
    if "!" in text and not any("exclamation mark" in sentence for sentence in own):
        out.append(EXCLAMATION)
    if "‹" in text:
        out.append("The signs ‹ › enclose what a source has.")
    out += own
    if "[…]" in text:
        out.append("The sign […] stands for what is left out here.")
    if (note := re.search(r"\[note \d+\]", text)) and not any(
        note[0] in sentence for sentence in own
    ):
        out.append(f"The words {note[0]} stand for a footnote of the Introduction.")
    if 'class="added"' in passages:
        out.append(
            "Gray words in the English are not in the Hebrew: they are added here, or by the translation."
        )
    if 'class="explained"' in passages:
        out.append(
            "A dotted underline marks a sign or a term that is explained on hover, and in"
            ' <a href="#signs">the table near the end of this page</a>.'
        )
    return f'<p class="key">{H.rich(" ".join(out))}</p>'


def signs(markup, own=()):
    """What the signs of manuscripts and books and the Hebrew terms on a page mean: a heading and a table.

    own has the page's own words for a sign, in place of the general ones, and the signs that no hover explains.
    """
    own = dict(own)
    sources, terms, others = set(), set(), set()
    printed = ""
    for text, title in _hovered(markup):
        if text in TERMS:
            terms.add((title, text))
        elif text in _EXPLAINED:
            sources.add((title[0].upper() + title[1:], text))
        elif text[0].lower() + text[1:] == PRINTED:
            printed = title
        elif H.HEBREW.search(text):
            meaning = sigla.hovers(text)[1].removeprefix("the ")
            for name, words in _MASORAHS:
                meaning = meaning.replace(name, words)
            sources.add((meaning[0].upper() + meaning[1:], text))
        elif text in ("?", "!", "WLC", "UXLC"):
            others.add((text, title[0].upper() + title[1:]))
        else:
            assert title.startswith("The Hebrew has "), text
    rows = [
        (f"[[{sign}]]", meaning)
        for meaning, sign in sorted(sources, key=lambda row: (row[0].lower(), row[1]))
    ]
    rows += [
        (f"[[{term}]]", f"{name}: {TERMS[term]}")
        for name, term in sorted(terms, key=lambda row: (row[0].lower(), row[1]))
    ]
    if printed:
        others.add((PRINTED[0].upper() + PRINTED[1:], printed))
    rows += [
        (
            sign,
            own.pop(sign, "")
            or re.sub("[א-ת]+", r"[[\g<0>]]", html.escape(meaning, quote=False)),
        )
        for sign, meaning in sorted(others)
    ]
    rows += own.items()
    if not rows:
        return ""
    heading = '<h2 id="signs">The signs and Hebrew terms on this page</h2>\n'
    return heading + H.table(
        ("Sign or term", "What it means"), *rows, kind="grid signs"
    )


def named(text):
    """The sources that the page's text names."""
    short = " (BTJC)" if re.search(r"\bBTJC\b", text) else ""
    items = "".join(
        f"<li>{H.rich(source.replace('@BTJC@', short))}</li>\n"
        for pattern, source in SOURCES
        if re.search(pattern, text)
    )
    return f"<ul>\n{items}</ul>" if items else ""


def about(text, has_images, has_arrows, has_transcription, quoted_on, changed):
    """How the texts and the images on the page were made."""
    since = (
        " Those that were changed stand under “What was decided” in their new words too, and some of the English of those"
        " words is Ben Denckla’s."
        if changed
        else ""
    )
    out = [
        f"The passages of the Introduction and of the doc-notes are as they were on {quoted_on}. Their Hebrew is MAM’s."
        f" Their English is Claude’s translation, which awaits human review.{since}",
    ]
    if "געיה" in text and re.search("gaya|meteg", text):
        out.append(
            "The mark that MAM calls [[געיה]] is called meteg here, or gaya in the words of a source."
        )
    if has_transcription:
        out.append(
            "The Hebrew text under an image, and any English translation of it, are Claude’s too. Words of the Bible are"
            " translated only where their meaning matters here. In that English, square brackets hold words that the"
            " translation adds. Where the book itself has square brackets, the English has round ones. A second agent"
            " transcribed the same images without seeing the first transcription, and every difference was settled on"
            " enlarged images."
        )
    if has_images:
        added = " The arrows beside them are added here." if has_arrows else ""
        out.append(
            "The images are small parts of photographed or printed pages, shown as evidence for this question."
            f"{added} The rights in the images stay with their holders."
        )
    return "\n".join(f"<p>{H.rich(paragraph)}</p>" for paragraph in out)
