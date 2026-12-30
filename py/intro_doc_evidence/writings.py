"""The questions on the Writings, and one on a footnote of chapter 2."""

import re

from intro_doc_evidence import data
from intro_doc_evidence import html_parts as H
from intro_doc_evidence.page import Page, images, issue, link
from mb_cmn import site_links

INTRO = f"{site_links.SITE_URL}mam-intro/"  # the site's edition of the Introduction


def _wlc_code():
    """What WLC's files have at Psalm 17:14."""
    quoted = data.quoted("psalm-17v14")
    # the page says that UXLC has the same as Dotan's edition; the two spaces before the stroke differ in width
    both = (
        "".join(re.sub("<[^>]+>", "", form).split())
        for form in (quoted["pieces"]["uxlc"], quoted["forms"]["dotan"])
    )
    assert len(set(both)) == 1
    return f"<p><code>{quoted['pieces']['wlc']}</code></p>"


def _at_81v8():
    """Chapter 5's item on the similar atom at Psalm 81:8."""
    piece = data.quoted("psalm-18v2")["pieces"]["chapter-5-81v8"]
    return H.claims("The Introduction, chapter 5, the item on Psalm 81:8", piece)


def _footnote_9():
    piece = data.quoted("ecclesiastes-1v17")["pieces"]["chapter-4-footnote-9"]
    return H.claims("The Introduction, chapter 4, footnote 9", piece)


def _thesaurus():
    """The Masora Thesaurus's entry on the atom that the note beside Ecclesiastes 1:17 belongs to."""
    piece = data.quoted("ecclesiastes-1v17")["pieces"]["masora-thesaurus"]
    heading = "The Masora Thesaurus, the entry on [[ושכלות]], with its footnote"
    return H.claims(H.rich(heading), piece)


def _exodus():
    """The doc-note on another place where the Leningrad Codex seems to have a [[ו]] and a [[ת]] made into one letter."""
    piece = data.quoted("ecclesiastes-1v17")["pieces"]["doc-note-exodus-36v21"]
    address = H.place({"doc_note": ("Exodus", 36, 21)})
    heading = "The doc-note at Exodus 36:21, the second of its two doc-parts"
    return H.claims(H.link(address, heading), piece)


def _numbers():
    """What the doc-note at Numbers 33:52 says of another manuscript."""
    note = link(
        H.place({"doc_note": ("Numbers", 33, 52)}), "MAM’s doc-note at Numbers 33:52"
    )
    words = (
        f"By {note}, an attempt at erasure in another manuscript, Firkovich B 17, damaged the [[ו]] and the [[ת]] of"
        " [[במותם]], and did not succeed."
    )
    return f"<p>{H.relinked(H.rich(words))}</p>"


def _ezra():
    """What the doc-note and chapter 4 have at Ezra 2:42, where the codex's spelling is in doubt."""
    pieces = data.quoted("ecclesiastes-1v17")["pieces"]
    address = H.place({"doc_note": ("Ezra", 2, 42)})
    return H.claims(
        H.link(address, "The doc-note at Ezra 2:42, the second of its three doc-parts"),
        pieces["doc-note-ezra-2v42"],
        H.link(
            f"{INTRO}ch4.html#unusual-letters",
            "The Introduction, chapter 4, the list of spellings in Ezra",
        ),
        pieces["chapter-4-ezra-2v42"],
    )


def _daniel():
    """Chapter 4's items on Daniel 5:7 and 5:29, and the doc-notes' parts on the same atom."""
    pieces = data.quoted("ecclesiastes-1v17")["pieces"]
    return H.claims(
        "The Introduction, chapter 4, the list of ketiv and qere in Daniel",
        pieces["chapter-4-5v7"],
        pieces["chapter-4-5v29"],
        "The doc-note at Daniel 5:7, the doc-part on the Leningrad Codex’s ketiv",
        pieces["doc-note-5v7"],
        "The doc-note at Daniel 5:29, the doc-part on the Leningrad Codex’s ketiv",
        pieces["doc-note-5v29"],
    )


def _wickes_and_breuer():
    """The footnote's four wrong verses, and what the two source lists and MAM's text have."""
    return H.table(
        (
            "The Hebrew footnote",
            "Wickes, page 129",
            "Breuer, @CoS@, ch. 6 §11",
            "MAM’s text has the legarmeh at",
        ),
        ("1 Samuel 11:9", "1 Sam. ix. 9", "1 Samuel 9:9", "1 Samuel 9:9"),
        ("1 Samuel 11:12", "1 Sam. ix. 12b", "1 Samuel 9:12", "1 Samuel 9:12"),
        ("Zechariah 10:12", "Zech. xiv. 12b", "Zechariah 14:12", "Zechariah 14:12"),
        (
            "1 Chronicles 18:10",
            "1 Chr. xxviii. 10",
            "1 Chronicles 28:10",
            "1 Chronicles 28:10",
        ),
    )


PAGES = (
    Page(
        "psalm-17v14",
        "Psalm 17:14",
        "should the doc-note say that WLC has no maqaf, as it says of Koren?",
        "The doc-note quotes [[ממתים ידך]] from WLC, a transcription of the Leningrad Codex, with a maqaf. WLC has none.",
        "Yes. None of the six versions of WLC that were checked has a maqaf there.",
        wrong=(
            "The doc-note quotes [[ממתים ידך]] from WLC, a digital transcription of the Leningrad Codex, with a maqaf between"
            " the two atoms. It adds that Koren, a printed edition, has the same without the maqaf. But WLC has no maqaf"
            " there either.",
            "For the Leningrad Codex the Introduction’s chapter 2 gives the same two possibilities as the doc-note, its chapter"
            " 4 gives those and a third, and neither chapter names WLC.",
        ),
        forms=(
            ("MAM’s text", "mam"),
            ("The doc-note, for WLC: with a maqaf", "doc-note"),
            ("The same without the maqaf, as WLC has it", "without-maqaf"),
            ("The doc-note, for Dotan’s edition", "dotan"),
        ),
        answer=(
            "Koren has a merkha and no maqaf, as the doc-note says. It also has a meteg under the [[י]] of the second atom,"
            " which the doc-note does not mention.",
            *images("ps17-koren"),
            "WLC too has a merkha and no maqaf. None of the six versions of WLC that were checked, from 4.12 to 4.22, has a"
            " maqaf between the two atoms. In the code of WLC’s files a maqaf is a hyphen. Here a space stands at the"
            " highlighted place:",
            _wlc_code,
            "The Leningrad Codex itself does have a maqaf by Dotan’s edition, as the doc-note says after “or”.",
            *images("ps17-bhl"),
            "UXLC, another digital transcription of the codex, has had the same as Dotan’s edition since its version of 19"
            " October 2026.",
        ),
        change=(
            "The doc-note would quote WLC and Koren without the maqaf, and give the maqaf to Dotan’s edition.",
        ),
        uxlc=("2026.10.19/2026.08.05-49",),
        issues=(444,),
    ),
    Page(
        "psalm-18v2",
        "Psalm 18:2",
        "should the Introduction’s chapter 5 name the doc-note’s four manuscripts, not the Aleppo Codex?",
        "The Introduction (chapter 5) quotes [[ארחמך]] from the Aleppo Codex, which is lost at this verse. The doc-note names"
        " four other manuscripts.",
        "Yes. The Aleppo Codex is lost at this verse.",
        wrong=(
            "The Introduction’s chapter 5 quotes [[ארחמך]] from the Aleppo Codex, but the part of the codex that had this verse"
            " is lost. The doc-note names four other manuscripts for the atom.",
            "Whether the vowel under the [[ח]] is a qamats gadol or a qamats qatan is not in question here: chapter 5 and the"
            " doc-note both give both possibilities.",
        ),
        forms=(
            ("MAM’s text, with a qamats qatan", "mam"),
            ("The Introduction’s chapter 5, with an ordinary qamats", "chapter-5"),
        ),
        answer=(
            "The doc-note is right. The Aleppo Codex lacks Psalms 15:1 to 25:1, as the Introduction’s chapter 4 and Breuer both"
            " say.",
            *images("ps18v2-breuer-lost"),
            "The Aleppo Codex’s sign, [[א]], probably comes from the item on a similar atom at Psalm 81:8, two places below in"
            " the same list, where the codex is preserved:",
            _at_81v8,
        ),
        change=("The signs of the doc-note’s four manuscripts would replace [[א]].",),
        more=(
            "Breuer’s list in Da’at Miqra at the two verses:",
            *images("ps18v2-breuer", "ps18v2-breuer-81-8"),
            "In photographs, each of the doc-note’s four manuscripts has a qamats under the [[ח]] and no meteg. Three of the"
            " four are the Leningrad Codex, Sassoon 1053 and Or. 9879:",
            *images("ps18v2-leningrad", "ps18v2-sassoon1053", "ps18v2-or9879"),
            "The fourth is Cairo 13. Claude saw it in a photograph that is not shown here. Its qamats is faint, and no stroke"
            " stands beside it.",
        ),
        issues=(445,),
    ),
    Page(
        "psalm-18v7",
        "Psalm 18:7",
        "should four passages say the same about the mark under the [[א]] of [[אקרא]]?",
        "The Introduction’s chapter 4 doubts whether the Leningrad Codex has a merkha or a meteg under the [[א]] of [[אקרא]]."
        " Its chapters 2 and 5, and the doc-note, have a merkha without a doubt.",
        "Open. Some sources have a merkha in the Leningrad Codex’s [[אקרא]], and others a meteg.",
        wrong=(
            "The Leningrad Codex has a small stroke under the [[א]] of [[אקרא]]. The Introduction’s chapter 4 doubts whether it"
            " is a merkha or a meteg. Its chapters 2 and 5, and the doc-note, have a merkha there without a doubt.",
        ),
        forms=(
            ("MAM’s text", "mam"),
            ("The Leningrad Codex with a merkha, by all four passages", "merkha"),
            (
                "The Leningrad Codex with a meteg, by chapter 4 as the other possibility",
                "meteg",
            ),
        ),
        key=(
            "The Aleppo Codex is lost at this verse. “The method of [[א]]” in the doc-note means what it would have here by its"
            " practice elsewhere.",
        ),
        answer=(
            "The sources do not settle it. In the photograph the stroke leans only a little, and on that page of the codex"
            " undisputed merkha accents and undisputed meteg marks overlap in their slant.",
            *images("ps18v7-photo", "ps18v7-compare"),
            "Yeivin’s The Aleppo Codex of the Bible and the Jerusalem Crown’s list have a merkha.",
            *images("ps18v7-yeivin-word", "ps18v7-crown-list"),
            "Dotan’s edition, WLC and UXLC have a meteg.",
            *images("ps18v7-bhl"),
        ),
        left=(
            "Should the four passages say the same? Then either chapter 4 would drop its doubt, or chapters 2 and 5 and the"
            " doc-note would have it too.",
        ),
        more=(
            "Yeivin’s next line names the manuscripts, and further on Yeivin says how such a merkha came to look like a gaya:",
            *images("ps18v7-yeivin-manuscripts", "ps18v7-yeivin-shape"),
            "Breuer’s list in Da’at Miqra names only the ḥataf of the Leningrad Codex at this atom. UXLC considered a merkha in"
            " 2026 and kept its meteg, because the stroke has “too slight an inclination”.",
        ),
        related=(
            "A related question: the ḥataf in Mikra’ot Gedolot Haketer",
            "The doc-note says that Mikra’ot Gedolot Haketer has no ḥataf in [[אקרא]]. The digital edition has a ḥataf pataḥ"
            f" there (and a merkha under the [[א]]): see its text of {link('https://www.mgketer.org/mikra/27/18/1/mg/106', 'Psalm 18')}. Does the doc-note"
            " mean the printed volume, which was not at hand?",
        ),
        uxlc=("2026.10.19/2026.08.05-50",),
        issues=(446,),
    ),
    Page(
        "psalm-27v13",
        "Psalm 27:13",
        "should the doc-note cite the Leningrad Codex’s own Masorah Parva, not the Aleppo Codex’s?",
        "The Introduction (chapter 5) says that the Leningrad Codex’s six dots at [[לולא]] agree with that codex’s own Masorah"
        " Parva. The doc-note says that they agree with the Aleppo Codex’s.",
        "Yes. The doc-note’s quotation, except its last clause, fits the note in the Leningrad Codex’s margin.",
        wrong=(
            "The atom [[לולא]] has special dots, which are neither vowels nor accents. The Aleppo Codex has eight, one above"
            " and one below each of the four letters. The Leningrad Codex has six, and none at the [[ו]]. The Introduction’s"
            " chapter 5 says that the six agree with the Leningrad Codex’s own Masorah Parva, the short notes in its margin."
            " The doc-note says that they agree with the Masorah Parva of the Aleppo Codex.",
        ),
        forms=(
            ("MAM’s text, as in the Aleppo Codex: eight dots", "mam"),
            ("The Leningrad Codex: six dots", "six"),
        ),
        answer=(
            "Chapter 5 is right. The note in the Leningrad Codex’s margin says that the atom is dotted above and below, except"
            " the [[ו]]. The doc-note’s quotation says the same, and then adds a clause that is not there.",
            *images("ps27-leningrad-note"),
            "The Aleppo Codex’s own note names no exception.",
            *images("ps27-aleppo-note"),
            "Breuer’s The Biblical Text in the Jerusalem Crown Edition quotes both notes, each from its codex.",
        ),
        change=(
            "The doc-note would name the Leningrad Codex’s Masorah Parva, [[מ״ק-ל]], and not the Aleppo Codex’s, [[מ״ק-א]]. The"
            f" Hebrew would also get the comma that it lacks between the two signs at the start, which {issue(430)} lists; the"
            " English already has it.",
            "The last clause of the doc-note’s quotation, “and one of 15 that are dotted”, is not in the Leningrad Codex’s"
            " margin, and its source was not found. The proposal leaves it as it is. Whether it stays is for MAM’s editor to"
            " decide.",
        ),
        more=(
            "The dots in the two codices:",
            *images("ps27-leningrad", "ps27-aleppo"),
            "Breuer’s entry on the dots, and its two notes:",
            *images("ps27-breuer-entry", "ps27-breuer-note", "ps27-breuer-note24"),
            "Sassoon 1053, which the doc-note names beside the Leningrad Codex:",
            *images("ps27-sassoon"),
            "Dotan’s edition has the six dots, and the Jerusalem Crown has the eight.",
        ),
        related=(
            "A related question: the dots in the printed tradition",
            "The doc-note says that the printed tradition has the six dots too. By the printed tradition MAM means widespread"
            " editions of the 19th and early 20th centuries, which go back to the Second Rabbinic Bible. By Breuer’s entry,"
            " shown above, the Second Rabbinic Bible has only the three upper dots. Should the doc-note say so?",
        ),
        issues=(427, 430),
    ),
    Page(
        "psalm-31v12",
        "Psalm 31:12",
        "should the Introduction’s chapter 2 list [[ולשכני]] among the atoms that have a ḥataf?",
        "The Introduction’s chapter 2 counts [[ולשכני]] among the atoms that have a plain shewa in the Aleppo Codex. Its chapter"
        " 5 and the doc-note give it a ḥataf pataḥ.",
        "Yes. The Aleppo Codex has a ḥataf pataḥ there, not a plain shewa.",
        wrong=(
            "The Introduction’s chapter 2 counts [[ולשכני]] among the atoms that have a plain shewa in the Aleppo Codex. Its"
            " chapter 5 and the doc-note give it a ḥataf pataḥ there, under the [[ש]].",
        ),
        forms=(
            (
                "MAM’s text, with a shewa and a small sign above the letter, by which MAM marks a shewa that is a ḥataf in the"
                " codex",
                "mam",
            ),
            ("Chapter 2, for the Aleppo Codex: a plain shewa", "chapter-2"),
            (
                "Chapter 5 and the doc-note, for the Aleppo Codex: a ḥataf pataḥ",
                "xataf",
            ),
        ),
        answer=(
            "The Aleppo Codex has a ḥataf pataḥ. In the photograph the marks under the [[ש]] are the same as those under a letter"
            " with an undisputed ḥataf pataḥ in the line above.",
            *images("ps31-aleppo", "ps31-aleppo-compare"),
            "The Jerusalem Crown’s list, Breuer’s list in Da’at Miqra and Yeivin’s The Aleppo Codex of the Bible all give the"
            " codex the ḥataf pataḥ.",
        ),
        change=(
            "Four passages of the Introduction would change:",
            H.numbered(
                "Chapter 2, the list of atoms that have a ḥataf after a merkha: the atom would be added, and the count would"
                " become 26.",
                "Chapter 2, the list of atoms that have a plain shewa after a merkha: the atom would be deleted, and the count"
                " would become 10.",
                "Chapter 2, a table with the atoms as they are in MAM’s text: the atom would get the varika, the small sign that"
                " MAM’s text has above the letter.",
                "Chapter 5, the list of ḥataf vowels: at three items the Hebrew has the verse’s number twice in a row, and the"
                " second number would be deleted. The English already has each number once.",
            ),
        ),
        enlarged=(2, "The atom in chapter 2’s table, now and as proposed, enlarged:"),
        more=(
            "What the three books have at this atom:",
            *images(
                "ps31-crown-list", "ps31-breuer", "ps31-yeivin-word", "ps31-yeivin"
            ),
        ),
        issues=(411, 414),
    ),
    Page(
        "psalm-39v13",
        "Psalm 39:13",
        "should the merkha and the meteg in the doc-note’s quotation from the Leningrad Codex change places?",
        "In the Leningrad Codex’s [[שמעה]] the Introduction (chapter 2) has a merkha and then a meteg, and the doc-note a meteg"
        " and then a merkha.",
        "Yes. Yeivin and Breuer both have the merkha first, as chapter 2 has it.",
        wrong=(
            "In [[שמעה]] the Leningrad Codex has one stroke under the [[ש]] and one under the [[ע]]. The Introduction’s chapter 2"
            " has a merkha under the [[ש]] and a meteg under the [[ע]]. The doc-note has a meteg under the [[ש]] and a merkha"
            " under the [[ע]].",
        ),
        forms=(
            ("MAM’s text", "mam"),
            ("Chapter 2, for the Leningrad Codex: a merkha, then a meteg", "chapter-2"),
            (
                "The doc-note, for the Leningrad Codex: a meteg, then a merkha",
                "doc-note",
            ),
        ),
        key=(
            "The maqaf in MAM’s text is gray because MAM adds it: the Aleppo Codex has none there.",
        ),
        answer=(
            "Chapter 2 is right. Yeivin and Breuer both have the merkha first.",
            *images("ps39-yeivin-leningrad", "ps39-breuer"),
            "The photograph agrees as far as it goes. The stroke under the [[ע]] leans the other way from nearly all the"
            " undisputed merkha accents on that page of the codex, and further than any of them. The stroke under the [[ש]] is"
            " nearly upright, and could be either mark.",
            *images("ps39-leningrad"),
            "The doc-note has the same as WLC and UXLC. Dotan’s edition has a meteg in both places.",
        ),
        change=("The two marks would change places.",),
        more=(
            "An undisputed merkha of the codex, to compare:",
            *images("ps39-leningrad-merkha"),
            "The Masorah Magna of the codex, the long notes in its margins, quotes the atom at Psalm 59:6. Yeivin has a merkha"
            " and a meteg in it, in this order:",
            *images(
                "ps39-leningrad-masorah",
                "ps39-leningrad-masorah-compare",
                "ps39-yeivin-masorah",
            ),
            "Yeivin’s rule for such atoms, by which the merkha comes first:",
            *images("ps39-yeivin-rule"),
            "Dotan’s edition:",
            *images("ps39-bhl"),
        ),
        issues=(411,),
    ),
    Page(
        "psalm-119v138",
        "Psalm 119:138",
        "should the Introduction’s chapter 5 quote [[ואמונה]] from the Aleppo Codex, without the meteg?",
        "Both the Introduction (chapter 5) and the doc-note report a superfluous dot on [[ואמונה]]. The doc-note says it of"
        " the Aleppo Codex. The Introduction’s item has no manuscript’s sign, and what it quotes has a meteg too.",
        "Yes. The Aleppo Codex has the superfluous dot, and no meteg. The meteg is the Leningrad Codex’s.",
        wrong=(
            "Both the Introduction’s chapter 5 and the doc-note say that the [[נ]] of [[ואמונה]] has a superfluous dot, that of a"
            " revia. The doc-note says it of the Aleppo Codex, and quotes the atom without a meteg. In chapter 5 the item has no"
            " manuscript’s sign, though its list is of places in the Aleppo Codex, and its atom also has a meteg under the first"
            " [[ו]].",
        ),
        forms=(
            ("MAM’s text", "mam"),
            ("The Introduction’s chapter 5: a dot and a meteg", "chapter-5"),
            ("The doc-note, for the Aleppo Codex: a dot and no meteg", "doc-note"),
        ),
        answer=(
            "The doc-note is right about the Aleppo Codex, which has the dot and no meteg. The Leningrad Codex has the meteg and"
            " no dot. So chapter 5’s atom mixes the two.",
            *images("ps119-aleppo", "ps119-leningrad"),
            "The doc-note’s first doc-part says that MAM has the same as the Leningrad Codex. That is right for the dot, but"
            " not for the meteg, which MAM’s text does not have.",
        ),
        change=(
            "The meteg would be deleted. The Aleppo Codex’s sign would be added, with the exclamation mark that chapter 5 puts"
            " at a mistake, or at something unusual.",
        ),
        more=(
            "The Jerusalem Crown’s list, and Breuer’s list in Da’at Miqra:",
            *images("ps119-crown-list", "ps119-breuer"),
            "Dotan’s edition of the Leningrad Codex has the meteg and no dot.",
        ),
        issues=(414,),
    ),
    Page(
        "ecclesiastes-1v17",
        "Ecclesiastes 1:17",
        "should the exclamation mark in the Introduction’s chapter 4 be deleted?",
        "The Introduction (chapter 4) has an exclamation mark at the Leningrad Codex’s spelling of [[הוללות]], which by its key"
        " means that a Masoretic note of the codex contradicts the spelling. The doc-note mentions no such note.",
        "Yes, it seems. No Masoretic note of the codex that contradicts the spelling was found. A question mark may belong"
        " there, since the codex may have been corrected.",
        wrong=(
            "Regarding [[הוללות]] in Ec 1:17, both MAM’s Introduction and its doc-note say that the Leningrad Codex spells it"
            " this way, namely with two vav letters. The Introduction’s chapter 4 adds an exclamation mark. By that chapter’s"
            " key, an exclamation mark at a spelling means that a Masoretic note of the codex contradicts it. The doc-note"
            " mentions no such note.",
        ),
        forms=(
            ("MAM’s text, with one [[ו]]", "mam"),
            (
                "The Leningrad Codex by the Introduction and by the doc-note, with two",
                "two",
            ),
        ),
        key=(
            "Chapter 4’s key, which is quoted here, says what an exclamation mark means in that chapter’s lists of spellings."
            " In its lists of points and accents, and in a doc-note, it means an error, or something unusual, in the"
            " manuscript.",
            "The words [note 9] stand for footnote 9 of the Introduction’s chapter 4, which is quoted further down.",
        ),
        answer=(
            "Claude found no Masoretic note of the codex that contradicts this spelling. A note does stand in the margin beside"
            " this place: [[ל כת]], “nowhere else so written”. If it were about [[הוללות]], it would contradict the two vav"
            " letters: the codex has two at the noun’s four other places as well, so only a spelling with one could stand"
            " nowhere else. The exclamation mark may come"
            " from understanding the note in that way.",
            "But the note belongs to the next atom, [[ושכלות]], whose noun has a [[ש]] only here. At its six other places, all"
            " in Ecclesiastes too, the noun has a [[ס]]. In Biblia Hebraica Stuttgartensia (BHS), an edition of the codex, the"
            " circle that ties the note to its atom stands above [[ושכלות]], and none stands above [[הוללות]]:",
            *images("eccl1-bhs"),
            "In Biblia Hebraica Quinta (BHQ) the circle stands above [[ושכלות]] too. The Masora Thesaurus has the note under"
            " [[ושכלות]], and its footnote says that the note is about the letter sin:",
            _thesaurus,
            "In the photograph of the codex no circle can be seen above either atom, but the ink of this line has flaked:",
            *images("eccl1-leningrad-margin"),
        ),
        change=("The exclamation mark would be deleted.",),
        second=(
            "Should a question mark take the exclamation mark’s place?",
            "Claude thinks so, since the codex may have only one [[ו]] here. The doc-note says that the second [[ו]] is clear"
            " in the codex, and that an attempt to erase it, if there was one, did not succeed. The photograph supports"
            " another account: what was erased is not the [[ו]] but the right leg of"
            " the [[ת]] after it. Without that leg, the leg of the [[ו]] is the right leg of one wide [[ת]], and the spelling"
            " is [[הוללת]], with one [[ו]], as in MAM’s text. By this account the correction succeeded.",
            *images("eccl1-leningrad", "eccl1-leningrad-gray", "eccl1-leningrad-1998"),
            "That the [[ת]] once had a leg there is nearly certain. That somebody erased it is likely, and no more than that:"
            " ink has flaked off all over this line, and a stain, though a paler one, stands between the legs of the next"
            " atom’s [[ת]] too, where no leg is missing. At the four other places where the codex has these letters, which are"
            " shown further down, the [[ת]] has both of its legs and its usual width.",
            "The codex seems to have the same correction at Exodus 36:21, from [[אמות]] to [[אמת]]:",
            *images("ex36-leningrad"),
            "MAM’s doc-note describes it, and says that the leg of the [[ת]] was not fully erased:",
            _exodus,
            "At Proverbs 3:17 the codex has such a wide [[ת]], with three legs. The photograph shows no erasure. But Dotan’s"
            " edition of the codex has a spelling without a [[ו]] there, [[נתיבתיה]], and its Appendix A says that the first"
            " hand had a [[ו]]. WLC and UXLC have the [[ו]], as MAM’s text has, and MAM has no doc-note on this.",
            *images("prov3-leningrad", "prov3-bhl", "prov3-bhl-appendix"),
            _numbers,
            "At two more places in the codex a [[ו]] seems to have been erased where no [[ת]] stands after it. The first is"
            " 2 Samuel 2:5. Dotan’s Appendix A has [[ברוכים]] there as the spelling of the first hand, and UXLC’s"
            f" {H.uxlc_change('2022.12.07/2022.08.30-2')} says that a letter seems to have been erased.",
            *images("sam2-leningrad"),
            "The second is Ezra 2:42, where the smear looks the most like the one at Ec 1:17. UXLC’s"
            f" {H.uxlc_change('2024.04.01/2023.09.13-1')} says that the ink of the [[ו]] may have been erased or may have"
            " flaked off, and keeps the [[ו]]. MAM’s doc-note and chapter 4 both have a question mark there, for doubt, beside"
            " the exclamation mark:",
            *images("ezra2-leningrad"),
            _ezra,
            "So chapter 4 already has a way to say that a spelling of the codex is in doubt. At Ezra 2:42 it has the"
            " exclamation mark too, because the codex’s Masorah contradicts the spelling with a [[ו]] there. At 2 Kings 17:31"
            " it has a question mark alone, as it would have at Ec 1:17. And its"
            f" {link(f'{INTRO}ch4.html#unusual-points-and-accents', 'key for unusual points and accents')} says that a question"
            " mark stands, among other cases, where the codex is blurred or was corrected. The Jerusalem Crown’s list, which is"
            " shown further down, also has a question mark at Ec 1:17."
            " With a question mark in chapter 4, the end of the doc-note and footnote 9 would need other words too.",
            "Dotan’s edition, WLC, UXLC and BHS have two vav letters here and mention no doubt about them. BHQ has two as well."
            " Only the codex itself, or a better photograph, could settle it.",
        ),
        more=(
            "The doc-note and footnote 9 name Breuer, but not which book. Breuer’s list in Da’at Miqra and the later The"
            " Biblical Text in the Jerusalem Crown Edition (2003) give the codex one [[ו]] here. The Jerusalem Crown’s list"
            " (2000), which Yosef Ofer edited by Breuer’s method, gives it two, with a question mark. Footnote 9 takes the one"
            " [[ו]] to be a mistake. If the codex was corrected, Breuer’s one [[ו]] may be right.",
            _footnote_9,
            *images(
                "eccl1-breuer",
                "eccl1-breuer-note9",
                "eccl1-breuer-note13",
                "eccl1-crown-list",
            ),
            "The noun [[הוללות]] occurs at five places, all in Ecclesiastes: 1:17, 2:12, 7:25, 9:3 and 10:13. (At 10:13 its last"
            " vowel is a shuruq, and at the others a ḥolam.) MAM’s text has two vav letters at all of them but 1:17. The"
            " Biblical Text in the Jerusalem Crown Edition has an entry for each spelling on which Breuer’s sources differ. Of"
            " the five places only 1:17 has one:",
            *images("eccl1-jc3"),
            "So by this book the codex has one [[ו]] at 1:17, as MAM’s text has, and Breuer had no contradiction to mention."
            " But a note of the codex against two vav letters would support the one [[ו]]. Breuer writes in the book’s foreword"
            " that he looked in the manuscripts for the notes that can decide between the spellings, and added all that he"
            " found. Here he quotes none, not even the [[ל כת]] beside this place.",
            "Chapter 4 lists nine more spellings of the codex in Ecclesiastes that MAM does not adopt. Five of them have an"
            " exclamation mark: 2:8, 2:15, 7:3, 8:15 and 11:9. At each of the five this book quotes a note of the codex that"
            " supports MAM’s spelling. The four without an exclamation mark are 2:26, 8:2, 12:5 and 12:6, and there it quotes"
            " no note of the codex. Only at 1:17 is there an exclamation mark and no such note.",
            "The noun’s four other places have no entry in the book. This is where their entries would stand:",
            *images(
                "eccl2v12-jc3",
                "eccl7v25-jc3",
                "eccl9v3-jc3-before",
                "eccl9v3-jc3-after",
                "eccl10v13-jc3",
            ),
            "In the codex those four have two vav letters, a [[ת]] with both of its legs, and no circle that can be seen:",
            *images(
                "eccl2v12-leningrad",
                "eccl7v25-leningrad",
                "eccl9v3-leningrad",
                "eccl10v13-leningrad",
            ),
        ),
        unchecked=(
            "A Masoretic note elsewhere in the codex cannot be ruled out. Only MAM’s editor can say what the exclamation mark"
            " was meant for.",
            "Claude has not seen BHQ or the Masora Thesaurus. What this page says of them comes from Ben Denckla, who publishes"
            " this site and looked them up in Accordance. Whether the Thesaurus also has an entry on [[הוללות]] is not yet"
            " known.",
        ),
        related=(
            "A related question: an exclamation mark that is missing",
            "At Daniel 5:7 it is the other way round. The ketiv of the Leningrad Codex is the same there and at Daniel 5:29, and"
            " at both verses the doc-note says, in the doc-part before the one quoted here, that the codex’s Masorah has"
            " another ketiv. Chapter 4 has the exclamation mark at both verses, and the doc-note at 5:29 has it too. The"
            " doc-note at 5:7 does not. Should it?",
            _daniel,
        ),
        issues=(447,),
        revised="2026-12-30",
    ),
    Page(
        "legarmeh-before-revia",
        "The Introduction’s chapter 2, footnote 53",
        "should four verse numbers be corrected?",
        "The footnote lists verses where a legarmeh stands right before a revia. At four of them MAM’s text has no legarmeh.",
        "Yes. Wickes’s list, which the footnote mainly follows, has the four right ones.",
        wrong=(
            "The footnote lists, mainly after Wickes, the places where a legarmeh stands right before a revia. These are two"
            " disjunctive accents. At four of the verses in its list MAM’s text has no legarmeh: 1 Samuel 11:9 and 11:12,"
            " Zechariah 10:12 and 1 Chronicles 18:10. The English translation of the footnote already has the right numbers,"
            " and gives the Hebrew’s on hover.",
        ),
        key=(
            "The letter “b” after a verse number, for which the Hebrew has a 2, means the second half of the verse.",
        ),
        answer=(
            "The four are slips in copying. Wickes’s list has 1 Samuel 9:9 and 9:12, Zechariah 14:12 and 1 Chronicles 28:10. So"
            " do Breuer’s lists, and MAM’s text has a legarmeh right before a revia at each.",
            _wickes_and_breuer,
            *images("legarmeh-wickes"),
        ),
        change=(
            "In the Hebrew the four numbers would change, and so would the links behind them.",
        ),
        more=(
            "The four verses in Breuer’s lists:",
            *images(
                "legarmeh-breuer-1sam9v9",
                "legarmeh-breuer-ata",
                "legarmeh-breuer-zech14",
            ),
        ),
        related=(
            "A related question: nine places that the footnote does not have",
            "MAM’s text has a legarmeh right before a revia at nine places more. Three of them are in Wickes’s list and in"
            " Breuer’s, so they may have been missed in copying: Judges 20:31, 21:19 and 21:22.",
            *images("legarmeh-breuer-judg20-21", "legarmeh-breuer-judg21v22"),
            "The other six are not in Wickes’s list. Breuer has only one of them, Joshua 2:4. The rest are Leviticus 13:3, which"
            " Yeivin has as an example, Genesis 19:9, Numbers 32:1, 2 Samuel 15:12 and 1 Chronicles 26:14.",
            *images("legarmeh-yeivin"),
            "Wickes says in a note that some places may have been missed. If the footnote is meant to be a full list, should the"
            " nine be added?",
        ),
        issues=(46, 413),
    ),
)
