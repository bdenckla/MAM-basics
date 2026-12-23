"""The body of gh-pages/wlc/accgram/ps17v14-mam-doc-notes.html, an English rendering of MAM's
four documentation notes on Psalms 17:14.  accgram/ps17v14_doc_notes.py writes the page.

Each note is stored as its lemma and its doc-parts, each doc-part's Hebrew, as
MAM-with-doc shows it, beside its English.  The page shows the English alone; the Hebrew
is what the English is checked against.  The English follows the policy of
doc/english-translation-decisions.md, through mb_misc/doc_note_english.py, whose docstring
lists the constructs of its text.

The page was hand-authored HTML once, and then a JSON sidecar (issue wlc-utils#33) and
literal htels in this module.  The policy of 2026-12-22 replaced those.
"""

from accgram import accgram_site
from accgram.almost_errors_html_shared import link, unpointed
from mb_misc import doc_note_english
from py_html import wlc_utils_html as H

TITLE = "MAM documentation notes on Psalms 17:14 — translation"

# One (lemma, ((hebrew_part, english_part), ...)) for each note.
_NOTES = (
    (
        "מִ֥מְﬞתִֽים־יָדְךָ֨\u202f׀",
        (
            (
                (
                    "=ש1,ק13,ל-א,גסטר1 (לגבי מרכא כטעם משני וגעיה בהברה המוטעמת ומקף); בכתבי־היד "
                    "האלה (ש1,ק13,ל-א,גסטר1) ולפי דרכו של הכתר יש גם חטף להורות על התנעת השווא "
                    "לאחר מרכא כטעם משני: ‹מִ֥מֲתִֽים־יָדְךָ֨\u202f׀›."
                ),
                (
                    "MAM = {ש1}, {ק13}, {ל-א}, {גסטר1} (with regard to $merkha as a secondary "
                    "accent, $gaya on the stressed syllable, and $maqaf). In these manuscripts "
                    "({ש1}, {ק13}, {ל-א}, {גסטר1}), and in keeping with the practice of the "
                    "Aleppo Codex, there is also a $xataf, to show that the $shewa is mobile "
                    "after a $merkha that is a secondary accent: ‹{q:מִ֥מֲתִֽים־יָדְךָ֨\u202f׀}›."
                ),
            ),
            (
                (
                    "לגבי המרכא והגעיה ראו ברויאר, טעמי המקרא, יא.3 (עמ' 264-265): \"הטעמה "
                    "מיוחדת נוהגת לפני לגרמיה המשמש בתחום שלטון פזר: מרכא משני יבוא בראש התיבה "
                    "שלפני הלגרמיה – בתנאי שיש חציצה בין המרכא לבין התנועה הראויה להיות מוטעמת. "
                    'המרכא המשני בא בלא טעם עיקרי, וגעיה באה במקום הטעם" (והשוו לדוגמה להלן יט, '
                    "טו). וכך הטעמים אצל ברויאר ומג״ה, אך הם משמיטים את המקף."
                ),
                (
                    "On the $merkha and the $gaya, see Breuer, ''Taʿamei ha-Miqra'', 11.3 (pp. "
                    "264–265): “A special accentuation applies before a $legarmeh that serves "
                    "within the domain of a $pazer: a secondary $merkha comes at the head of the "
                    "word before the $legarmeh, on condition that there is a separation between "
                    "the $merkha and the vowel that ought to be stressed. The secondary $merkha "
                    "comes without a primary accent, and a $gaya comes in place of the accent” "
                    "(and compare the example below, 19:15). And so the accents are in Breuer "
                    "and in {מג״ה}, but they omit the $maqaf."
                ),
            ),
            (
                (
                    "ל=‹מִֽמְתִ֥ים־יָדְךָ֨\u202f׀› (געיה ומרכא ומקף, ואין חטף) לפי המקליד (וכן הוא "
                    "בקורן בהשמטת המקף), או ‹מִֽמְתִֽים־יָדְךָ֨\u202f׀› (שתיהן געיות) לפי דותן (וכך "
                    "נראה יותר בכתי״ל)."
                ),
                (
                    "{ל} = ‹{q:מִֽמְתִ֥ים־יָדְךָ֨\u202f׀}› ($gaya, $merkha and $maqaf, with no "
                    "$xataf) according to the transcriber (and so it is in Koren, which omits "
                    "the $maqaf), or ‹{q:מִֽמְתִֽים־יָדְךָ֨\u202f׀}› (both of them $gaya marks) "
                    "according to Dotan (and that seems the likelier in {כתי״ל})."
                ),
            ),
            (
                "ברויאר, מקראות גדולות הכתר, סימנים, מכון ממרא",
                "Breuer, Mikra’ot Gedolot Haketer, the Simanim Tanakh, Mechon Mamre",
            ),
        ),
    ),
    (
        "מִֽמְﬞתִ֬ים",
        (
            (
                "=ל,ש1,גסטר1",
                "MAM = {ל}, {ש1}, {גסטר1}",
            ),
            (
                "ק13,ל-א ושיטת-א=מִֽמֲתִ֬ים (חטף) וכך במג״ה.",
                (
                    "{ק13}, {ל-א} and the method of {א} = מִֽמֲתִ֬ים (with a $xataf), and so in "
                    "{מג״ה}."
                ),
            ),
        ),
    ),
    (
        "יִשְׂבְּע֥וּ",
        (
            (
                "=ש1,ק13,גסטר1 ובדפוסים",
                "MAM = {ש1}, {ק13}, {גסטר1} and the printed tradition",
            ),
            (
                "ל!=יִשְׂבּ֥עוּ (חסר שווא באות בי״ת) אבל המקליד תיקן בלי להעיר",
                (
                    "{ל!} = יִשְׂבּ֥עוּ (without a $shewa under the letter {h:ב}), but the "
                    "transcriber corrected it without remarking on it"
                ),
            ),
            (
                "הערות דותן וברויאר",
                "The notes of Dotan and Breuer",
            ),
        ),
    ),
    (
        "לְעוֹלְלֵיהֶֽם",
        (
            (
                "=ש1?,ק-מ (מקום הסילוק)",
                "MAM = {ש1?}, {ק-מ} (the place of the $silluq)",
            ),
            (
                "גסטר1=לְעֽוֹלְלֵיהֶֽם (געיה וסילוק)",
                "{גסטר1} = לְעֽוֹלְלֵיהֶֽם ($gaya and $silluq)",
            ),
            (
                (
                    "ל!=לְעוֹלְלֵֽיהֶם (מקום הסילוק) אבל המקליד ציין סילוק ימני באות ה״א דווקא "
                    "(!)"
                ),
                (
                    "{ל!} = לְעוֹלְלֵֽיהֶם (the place of the $silluq), but the transcriber "
                    "marked a right-hand $silluq on the letter {h:ה} specifically ({!})"
                ),
            ),
            (
                "הערות ברויאר ודותן",
                "The notes of Breuer and Dotan",
            ),
        ),
    ),
)


def _note(number, lemma, parts):
    part_0, *others = (
        tuple(doc_note_english.translation(english, hebrew))
        for hebrew, english in parts
    )
    lemma_span = H.span(lemma, {"class": "lemma", "lang": "hbo"})
    return (
        H.heading_level_2((f"Note {number} — on ", lemma_span)),
        H.para(part_0),
        H.unordered_list(tuple(others)),
    )


BODY = (
    H.heading_level_1("MAM documentation notes on Psalms 17:14 (translated)"),
    H.para(
        (
            "An English rendering of the four MAM ",
            unpointed("נוסח"),
            " (text-variant) documentation notes on this verse, one per chanted word."
            " Manuscript sigils and the technical names of accents and marks are in"
            " Hebrew, as in the notes, and hovering over one shows its meaning or its"
            " transliteration. The implicit subject “MAM” is supplied wherever a note"
            " begins with “=”. Elsewhere “X = Y” means that source X has Y, where “!”"
            " beside a source marks surprise and “?” marks doubt. Source: ",
            link(
                "MAM-with-doc, Psalms 17:14",
                accgram_site.href("MAM-with-doc/D1-Psalms.html#c17v14"),
            ),
            ".",
        ),
        {"class": "note-lead"},
    ),
    *(
        element
        for number, (lemma, parts) in enumerate(_NOTES, 1)
        for element in _note(number, lemma, parts)
    ),
)
