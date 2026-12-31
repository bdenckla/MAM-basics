"""The question on twenty doc-notes that have no exclamation mark at the Leningrad Codex's spelling.

It came up at Daniel 5:7, in the work on Ecclesiastes 1:17.  Ben settled it on 2026-12-31: the doc-notes stay as
they are.
"""

import re

from intro_doc_evidence import data
from intro_doc_evidence import html_parts as H
from intro_doc_evidence.page import Page, issue, link
from mb_cmn import hebrew_letters

SLUG = "doc-notes-without-exclamation-mark"
PHOTOGRAPHS = "https://manuscripts.sefaria.org/leningrad-color/BIB_LENCDX_"
IN_3, IN_4 = "yes (chapter 3)", "yes (chapter 4)"
UNMARKED, UNLISTED = "no (chapter 4)", "not in its lists"
# For each place: whether the Introduction's lists have the mark there; the codex's note, in English and as Breuer's
# book on the Jerusalem Crown prints it; where the note stands, if not at the place itself; the page of the book's
# entry on the place; and why the note contradicts the codex's spelling.
NOTES = {
    "Genesis 46:14": (
        IN_3,
        (("Nine times so written", "ט׳ כת׳ כן"),),
        "Genesis 30:20",
        9,
        "Genesis 46:14 is one of the nine.",
    ),
    "Leviticus 19:4": (
        IN_3,
        (("Twice defective", "ב׳ חסי׳"),),
        "Leviticus 26:1",
        22,
        "Leviticus 19:4 is one of the two.",
    ),
    "Numbers 9:7": (
        IN_3,
        (("Ten times defective", "י׳ חס׳"),),
        "Daniel 6:13",
        27,
        "Numbers 9:7 is not one of the ten.",
    ),
    "Numbers 13:32": (
        IN_3,
        (("Three times full, and all the Writings likewise", "ג׳ מל וכל כתי כות"),),
        "2 Chronicles 29:16",
        29,
        "Numbers 13:32 is not one of the three, and it is not in the Writings.",
    ),
    "Jeremiah 31:17": (
        IN_4,
        (("Twice defective", "ב׳ חס׳"),),
        "",
        183,
        "Jeremiah 31:17 is one of the two.",
    ),
    "Micah 2:7": (
        IN_4,
        (("Three times full in the book", "ג׳ מל בסיפ׳"),),
        "Jonah 1:11",
        235,
        "Micah 2:7 is not one of the three. The book is that of the twelve Minor Prophets.",
    ),
    "Micah 5:4": (
        UNLISTED,
        (("Four times defective", "ד׳ חס׳"),),
        "Isaiah 34:13",
        235,
        "Micah 5:4 is not one of the four.",
    ),
    "Zechariah 1:17": (
        IN_4,
        (("Nowhere else so written", "ל׳ כת׳ כן"),),
        "",
        241,
        "It may not contradict it: see below.",
    ),
    "Zechariah 5:8": (
        IN_4,
        (("Four times defective", "ד׳ חס׳"),),
        "Zechariah 5:7",
        242,
        "Zechariah 5:8 is not one of the four.",
    ),
    "Zechariah 8:21": (
        IN_4,
        (("Thirty-four times full", "ל״ד מל׳"),),
        "Hosea 4:1",
        244,
        "Zechariah 8:21 is one of the 34.",
    ),
    "Ruth 2:13": (
        UNLISTED,
        (("Nowhere else defective, without a [[ו]]", "ל׳ חס׳ ו׳"),),
        "",
        309,
        "It does not contradict it: see below.",
    ),
    "Lamentations 4:13": (
        IN_4,
        (("Six times full", "ו׳ מל"),),
        "Nehemiah 9:2",
        314,
        "Lamentations 4:13 is not one of the six.",
    ),
    "Lamentations 4:15": (
        IN_4,
        (("Four times defective", "ד׳ חס׳"), ("Three times full", "ג׳ מל׳")),
        "Hosea 13:2 and Jeremiah 31:11",
        315,
        "Lamentations 4:15 is one of the four, and not one of the three.",
    ),
    "Lamentations 5:19": (
        IN_4,
        (("Nowhere else so written", "ל׳ כת כן"),),
        "Psalm 89:5",
        315,
        "The note is on the codex’s spelling, so only Psalm 89:5 should have it.",
    ),
    "Esther 9:22": (
        IN_4,
        (("Three times defective in this and similar forms", "ג׳ חס׳ בליש׳"),),
        "",
        325,
        "Esther 9:22 is one of the three.",
    ),
    "Daniel 5:7": (
        IN_4,
        (
            (
                "Five words in the book have letters out of order",
                "ה׳ מילין בקרי׳ מוקדם ומוחר",
            ),
        ),
        "Daniel 8:11",
        333,
        "The word is a ketiv. The note’s list has the codex’s spelling of it only at Daniel 5:16.",
    ),
    "Daniel 5:19": (
        IN_4,
        (("Three times, twice full and once defective", "ג׳ ב׳ מל׳ וחד חס׳"),),
        "Psalm 147:6",
        334,
        "By the note, the defective one is the last of the three, which is Daniel 5:19.",
    ),
    "Daniel 7:24": (
        UNMARKED,
        (("Nowhere else defective", "ל׳ חס׳"),),
        "",
        338,
        "The codex’s spelling is full.",
    ),
    "Nehemiah 7:61": (
        IN_4,
        (("Five times defective", "ה׳ חס׳"),),
        "",
        351,
        "Nehemiah 7:61 is one of the five.",
    ),
    "Nehemiah 11:26": (
        UNMARKED,
        (("Nowhere else [does this word occur], and [it is] defective", "ל׳ וחס׳"),),
        "",
        355,
        "The codex’s spelling is full.",
    ),
}


def _printed(note):
    """A note as the book prints it, on one line."""
    outside = set(note) - data.characters("The Biblical Text, entries")
    assert not outside, ascii(outside)
    return f"[[{note.replace(' ', '\N{NO-BREAK SPACE}')}]]"


def _spellings(passage):
    """MAM's spelling, which a doc-note's heading names, above the codex's, which the second doc-part has."""
    mam = re.search("<bdi>(.*?)</bdi>", passage["heading"])[1]
    atoms = re.findall('<bdi lang="hbo">([^<]*)</bdi>', passage["texts"][1][0])
    codex = " ".join(map(hebrew_letters.letters, atoms))
    assert mam != codex, ascii(mam)
    return f"[[{mam}]]<br>[[{codex}]]"


def _notes_of_the_codex():
    """The codex's Masoretic note behind each of the twenty doc-notes, by Breuer's book on the Jerusalem Crown."""
    doc_notes = {
        re.match(r"The doc-note at (\D+\d+:\d+)", passage["heading"])[1]: passage
        for passage in data.quoted(SLUG)["places"]
        if "doc_note" in passage
    }
    assert list(doc_notes) == list(NOTES)
    assert sum(bool(where) for _, _, where, _, _ in NOTES.values()) == 13
    rows = []
    for place, (listed, notes, where, page, why) in NOTES.items():
        says = "; ".join(f"“{english}”, {_printed(note)}" for english, note in notes)
        rows.append(
            (
                _spellings(doc_notes[place]),
                f'<span class="unbroken">{H.link(H.place(doc_notes[place]), place)}</span>',
                listed,
                says,
                f"{where or f'{place} itself'} (page\N{NO-BREAK SPACE}{page})",
                why,
            )
        )
    return H.table(
        (
            "MAM’s spelling, and below it the codex’s",
            "Doc-note at",
            "Exclamation mark in the Introduction?",
            "What the codex’s note says",
            "Where the note stands, and BTJC’s page",
            "Why the note contradicts the codex’s spelling",
        ),
        *rows,
    )


def _places():
    """What the twenty doc-notes say, and the Introduction's items, closed until a reader opens them."""
    summary = "The twenty doc-notes, and the Introduction’s items on the same words, in Hebrew and English"
    return f"<details>\n<summary>{summary}</summary>\n{H.passages(SLUG, 'places')}\n</details>"


PAGE = Page(
    SLUG,
    "Twenty doc-notes without an exclamation mark",
    "should they have one at the Leningrad Codex’s spelling?",
    "In 174 doc-notes an exclamation mark shows that a spelling of the Leningrad Codex contradicts the codex’s own"
    " Masorah. Twenty doc-notes on such spellings have none. At 16 of the twenty the Introduction (chapters 3 and 4) has"
    " one.",
    "Settled on 2026-12-31: no. Nothing that the twenty say is wrong, and Ben Denckla, who publishes this site, decided to"
    " leave them as they are.",
    wrong=(
        "Where MAM does not adopt a spelling of the Leningrad Codex, the codex’s own Masoretic notes may support the"
        " spelling that MAM has. The codex then contradicts itself, and the doc-note shows it: it names the codex’s Masorah"
        " among the sources of MAM’s spelling, and gives the codex the other spelling. MAM has 194 such doc-notes, by a"
        " count of 2026-12-31. In 174 of them an exclamation mark stands at the codex’s spelling. In the other 20 none does.",
        "The Introduction’s lists of spellings, in its chapters 3 and 4, have an exclamation mark at 183 spellings of the"
        " codex, and at 166 of these the doc-note has one too. The other 17 are 16 of the twenty places, and Exodus 28:28,"
        f" where it is the Introduction’s own mark that is in question, in {issue(410)}. At four of the twenty places the"
        " Introduction has no mark either: its lists do not have Micah 5:4 and Ruth 2:13, and their items on Daniel 7:24 and"
        f" Nehemiah 11:26 have none, which {issue(448)} asks about.",
        "Lamentations 4:13 has a doc-note of each kind, on two of its words. The Introduction’s chapter 4 has an exclamation"
        " mark at both words:",
    ),
    key=(
        "By the Introduction’s key, an exclamation mark in its lists of spellings means that the spelling contradicts the"
        " codex’s own Masoretic notes. In a doc-note it means an error, or something unusual, in the manuscript.",
    ),
    settled="2026-12-31",
    decision=(
        "Ben Denckla, who publishes this site, decided on 2026-12-31 to leave the twenty doc-notes as they are, because"
        " nothing that they say is wrong. Each gives the Leningrad Codex’s spelling, and names the codex’s own Masorah among"
        " the sources of MAM’s spelling. The Introduction’s lists of spellings have an exclamation mark where the codex’s"
        " Masorah contradicts the codex’s spelling. The twenty would lack something only if a doc-note always had to have"
        f" that mark too, and the Introduction gives no such rule. So {issue(449)} was closed as not planned.",
        "The day before, he had remarked that it is not necessarily surprising when the Leningrad Codex contradicts its own"
        " Masorah. It is more surprising when the Aleppo Codex does so, and there the doc-note should probably have an"
        " exclamation mark.",
    ),
    answer=(
        "At each of the twenty places Breuer’s The Biblical Text in the Jerusalem Crown Edition (BTJC) quotes a Masoretic note"
        " of the codex in support of MAM’s spelling. So the doc-notes are right to name the codex’s Masorah. Most of these"
        " notes say how many times a spelling occurs. Such a note need not stand at the word itself: at 13 of the twenty"
        " places it stands at another verse.",
        _notes_of_the_codex,
        "“Full” means with the vowel letter, and “defective” without it. The English of the notes is Claude’s. BTJC gives each"
        " note in the words of the first manuscript that it names. That is the codex itself at Genesis 46:14, Numbers 9:7,"
        " Jeremiah 31:17, Zechariah 1:17, Ruth 2:13, Daniel 5:7, Daniel 5:19 and Nehemiah 7:61, and in the second note at"
        " Lamentations 4:15. At Daniel 7:24 the table has the codex’s own words, which BTJC gives in a footnote. By another"
        " footnote, the codex’s own note at 2 Chronicles 29:16 counts four times, the Writings being the fourth. At Daniel 5:7"
        " BTJC corrects the note’s [[בקרי׳]] to [[בסיפ׳]], “in the book”.",
        "At 18 of the twenty places the note contradicts the codex’s spelling. At the other two that is not so plain:",
        H.numbered(
            "At Zechariah 1:17, “nowhere else so written” fits MAM’s [[תפוצנה]]. Whether it fits the codex’s [[תפוצינה]] too"
            " depends on [[ותפוצינה]], which the codex has twice in Ezekiel 34:5. If that counts as the same spelling, the"
            " note contradicts the codex. If the added [[ו]] makes it another spelling, the note does not.",
            "At Ruth 2:13 the codex has MAM’s spelling, by BTJC and by UXLC, a digital transcription of the codex. The"
            " doc-note is in doubt about it: it names the codex on both sides, each time with a question mark.",
        ),
        "At the 19 places other than Ruth 2:13, BTJC and UXLC both give the codex the spelling that the doc-note gives it.",
    ),
    more=(
        "Other doc-notes give the codex another spelling than MAM’s without naming the codex’s Masorah. There an exclamation"
        " mark at the codex’s spelling is rare: 10 of them have one, and 435 do not.",
        _places,
    ),
    unchecked=(
        "Claude has seen only two of the codex’s Masoretic notes in photographs: those beside Daniel 7:24"
        f" ({link(f'{PHOTOGRAPHS}F444A.jpg', 'page F444A')}, column 2, line 21) and Nehemiah 11:26"
        f" ({link(f'{PHOTOGRAPHS}F461B.jpg', 'page F461B')}, column 1, line 8). The others are known here from BTJC.",
    ),
    signs=(
        (
            "!",
            "In the Introduction’s lists of spellings: the codex’s own Masoretic notes contradict the spelling. In a doc-note:"
            " a sign of surprise, since this is unexpected",
        ),
        (
            "In a Masoretic note, [[ל׳]]",
            "“Nowhere else”: what the note is about occurs only where the note stands",
        ),
        (
            "In a Masoretic note, [[ב׳]], [[ט׳]], [[ל״ד]] and the like",
            "A number, here two, nine and thirty-four: how many times what the note is about occurs",
        ),
    ),
    issues=(449,),
    written="2026-12-31",
)
