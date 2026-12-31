"""The questions on the Prophets."""

from intro_doc_evidence import html_parts as H
from intro_doc_evidence.page import Page, images, link
from mb_cmn import site_links

HAKETER = "Mikra’ot Gedolot Haketer, whose sign is [[מג״ה]],"


def _letter_count():
    """The lost text at five of the Aleppo Codex's gaps, measured in letters of MAM's text."""
    asked = ("Amos 8:13 to Micah 5:1", "8,110", "2,621", "3.1", "three")
    return H.table(
        (
            "Lost text",
            "Its letters",
            "Letters on a leaf near the gap",
            "Leaves by the count",
            "Leaves in chapter 4",
        ),
        ("2 Kings 14:21 to 18:13", "7,686", "2,758", "2.8", "three"),
        ("Jeremiah 29:9 to 31:34", "4,869", "2,512", "1.9", "two"),
        tuple(f"<b>{cell}</b>" for cell in asked),
        ("Zephaniah 3:20 to Zechariah 9:17", "10,184", "2,613", "3.9", "four"),
        ("Psalms 15:1 to 25:1", "5,541", "2,770", "2.0", "two"),
        kind="grid counts",
    )


PAGES = (
    Page(
        "joshua-14v7",
        "Joshua 14:7",
        "should the Introduction’s chapter 5 give the Aleppo Codex’s meteg a question mark, and no asterisk?",
        "The Introduction (chapter 5) gives [[לבבי]] a meteg in the Aleppo Codex, and marks this as MAM’s own text. MAM’s text"
        " has no meteg there, and the doc-note doubts that the codex has one.",
        "Yes. MAM’s text has no such meteg, and the photograph leaves it in doubt whether the codex has one.",
        wrong=(
            "The Introduction’s chapter 5 gives the Aleppo Codex a meteg under the [[ל]] of [[לבבי]], with an asterisk, which"
            " means that MAM’s text has the same. But MAM’s text has no such meteg, and the doc-note doubts that the codex has"
            " one.",
        ),
        forms=(
            ("MAM’s text", "mam"),
            (
                "The Introduction’s chapter 5, for the Aleppo Codex and for MAM",
                "chapter-5",
            ),
        ),
        answer=(
            "The asterisk is wrong, since MAM’s text has no meteg there, and the doc-note’s doubt is right. In the photograph a"
            " worn brown streak stands beside the shewa: what is left of a meteg, or a blot. A sharper photograph, or the codex"
            " itself, could tell which.",
            *images("jos14-photo", "jos14-photo-certain"),
            "Breuer’s list in Da’at Miqra, which includes differences of this kind, has nothing at this verse, and the"
            f" Jerusalem Crown’s text has no meteg. {HAKETER} has the meteg in its printed edition and not in its digital one,"
            " by the doc-note.",
        ),
        change=(
            "A question mark would replace the asterisk, and another would be added at the end of the item.",
        ),
        more=(
            "Breuer’s list, which passes from verse 6 straight to verse 8, and what its key says of the gaya. The one in question here"
            " would be a gaya on a shewa, the last kind that the key names:",
            *images("jos14-breuer", "jos14-key"),
            "The Jerusalem Crown’s text:",
            *images("jos14-crown"),
            "In Yeivin’s The Aleppo Codex of the Bible, neither the chapter on the meteg beside a shewa nor the index of"
            " verses mentions this verse. The index is not complete, so its silence proves little. Dotan’s edition has no meteg"
            " here, and its Appendix A lists nothing, so by Dotan"
            " the Leningrad Codex has none.",
        ),
        issues=(414,),
    ),
    Page(
        "2-samuel-6v5",
        "2 Samuel 6:5",
        "should the exception in the Introduction’s chapter 2 cover the ḥataf segol too?",
        "MAM’s text has a ḥataf segol under the second [[צ]] of [[ובצלצלים]]. By the rule of the Introduction’s chapter 2 a"
        " shewa would stand there, and the one exception that it names does not cover this place.",
        "Open. MAM’s text has such a ḥataf segol at eight places, and chapter 2 does not mention them.",
        wrong=(
            "The Introduction’s chapter 2 has a rule: MAM’s text does not have the ḥataf vowels that manuscripts have under"
            " letters that are no gutturals. Where such a ḥataf shows that a shewa is pronounced, MAM’s text has a plain shewa,"
            " with a small sign above the letter. The chapter names one exception, for certain places with a ḥataf qamats. But"
            " under the second [[צ]] of [[ובצלצלים]] MAM’s text has a ḥataf segol. No doc-note says why this atom differs.",
        ),
        forms=(
            ("MAM’s text, with a ḥataf segol", "mam"),
            (
                "As chapter 2’s rule would have it, with a shewa and the small sign",
                "by-the-rule",
            ),
        ),
        answer=(
            "MAM’s text is right about the Aleppo Codex: the photograph, Breuer’s list in Da’at Miqra and Yeivin’s The Aleppo"
            " Codex of the Bible all have the ḥataf segol.",
            *images("sam6-photo", "sam6-photo-certain", "sam6-breuer", "sam6-yeivin"),
            "It is chapter 2 that leaves something out. MAM’s text has a ḥataf segol under such a letter at seven more"
            " places: Psalm 144:15; Daniel 2:30, 4:27, 7:7 and 7:11; Ezra 4:18 and 4:23. The doc-note on Daniel 2:30 says that"
            " the ḥataf segol shows a morphological segol vowel, that is, a segol that belongs to the grammatical form. The"
            " divine name is not counted here: where it is pointed like [[אלהים]], its [[י]] has a ḥataf segol.",
        ),
        left=(
            "Should chapter 2’s exception name the ḥataf segol beside the ḥataf qamats, and for what reason? That is a"
            " question for MAM’s editor.",
        ),
        more=(
            "The Leningrad Codex, which has a segol under both letters, as Dotan’s edition does:",
            *images("sam6-photo-len"),
            "The Jerusalem Crown’s text has the ḥataf segol, and its list has nothing at this verse.",
        ),
        issues=(440,),
    ),
    Page(
        "2-samuel-16v23",
        "2 Samuel 16:23",
        "should the doc-note say that it is about the Aleppo Codex?",
        "The doc-note says that there is only a narrow space for [[איש]], which is read aloud but not officially written, and does"
        " not say in which manuscript. The Introduction (chapter 5) says it of the Aleppo Codex.",
        "Yes. In the Aleppo Codex the space is empty. Other sources have two marks in it.",
        wrong=(
            "Here [[איש]] is a qere without a ketiv: it should be read aloud, though the official letter-text does not have"
            " it. The doc-note says that there is “only a narrow space” for it, without points. It does not say in which"
            " manuscript. The Introduction’s chapter 5 says the same of the Aleppo Codex. So the two do not contradict each"
            " other, but the doc-note leaves something out.",
        ),
        forms=(
            ("MAM’s text, with the qere in brackets", "mam"),
            ("The Introduction’s chapter 5, for the Aleppo Codex", "aleppo"),
        ),
        key=(
            "The small circle in chapter 5’s item is the one that stands above the gap in the codex.",
        ),
        answer=(
            "The gap is the Aleppo Codex’s. In the photograph it is empty.",
            *images("sam16-photo"),
            "By Breuer’s list in Da’at Miqra, the Leningrad Codex, the Cairo Codex and the Second Rabbinic Bible have the"
            " ḥiriq and the tipeḥa of [[איש]] in the gap, so the doc-note’s sentence cannot be about them.",
            *images("sam16-breuer"),
            "The doc-note itself named the Aleppo Codex until 9 February 2023.",
        ),
        change=(
            "The doc-note would begin with the codex’s sign, [[א]]. The word “narrow” would stay, since chapter 5 has it too."
            " By this site’s page on qere without ketiv the gap has room for the ḥiriq and the tipeḥa of [[איש]], so “narrow”"
            " seems to mean too narrow for the letters.",
        ),
        more=(
            "Yeivin on qere without ketiv in the two codices, and Dotan’s edition of the Leningrad Codex:",
            *images("sam16-yeivin", "sam16-bhl"),
            "The Jerusalem Crown’s list has nothing in the Aleppo Codex’s gap. Ben Denckla, who publishes this site, looked at"
            " the gap in October 2026 and found it empty too: see this site’s page on "
            + link(
                f"{site_links.SITE_URL}near-aleppo/foi/qere-without-ketiv.html#2S16-23",
                "qere without ketiv in that codex",
            )
            + ".",
        ),
        issues=(441,),
        revised="2026-12-31",
    ),
    Page(
        "2-samuel-21v12",
        "2 Samuel 21:12",
        "should the Introduction’s chapter 5 say that one qere note serves all three atoms?",
        "The Introduction (chapter 5) says that one qere note of the Aleppo Codex serves two atoms. The doc-note says that it"
        " serves three.",
        "Yes. The Aleppo Codex has a single note, with one [[ק]], for the three atoms. Three counts elsewhere in the"
        " Introduction would change too.",
        wrong=(
            "For three atoms of this verse the ketiv, the official letter-text, is [[תלום שם הפלשתים]]. The qere, the phonetic"
            " notation for how they should be read aloud (including chanting), has the letters [[תלאום שמה פלשתים]], which manuscripts"
            " have in notes in the margin. The Introduction’s chapter 5 has two items on the verse, one on the first atom and"
            " one on the other two, and says that the Aleppo Codex has one qere note for these two. The doc-note says that one"
            " note serves all three. Two footnotes of the Introduction’s chapter 2 and an item of its appendices count the"
            " verse in chapter 5’s way.",
        ),
        forms=(
            ("MAM’s ketiv, the official letter-text", "ketiv"),
            (
                "MAM’s qere, the phonetic notation for reading aloud (including chanting)",
                "qere",
            ),
        ),
        answer=(
            "The doc-note is right. In the codex’s margin [[תלאום]], [[שמה]] and [[פלשתים]] stand one under another, with a"
            " single [[ק]], for [[קרי]], after the third.",
            *images("sam21-note"),
            "The other notes on the page that give a qere have a [[ק]] or a [[קרי]] each.",
            *images("sam21-others"),
        ),
        change=(
            "Four passages of the Introduction would change:",
            H.numbered(
                "Chapter 5, the second of the two items: it would say that one note serves three atoms together. The first item"
                " would stay. The two could also become one.",
                "Chapter 2, footnote 10, on verses that have separate qere notes one after another: the verse would be deleted,"
                " and the count would become 14.",
                "Chapter 2, footnote 11, on places where one note serves two atoms: the verse would be deleted, and the count"
                " would become 8.",
                "The appendices, the item on the template that MAM uses at such places: the verse would be deleted, and the"
                " count would become 8. The next item there already lists the verse, as the one place with one note for three"
                " atoms, and it would stay.",
            ),
        ),
        more=(
            "The three atoms, with the note beside them:",
            *images("sam21-photo"),
            "On page 77 of The Aleppo Codex of the Bible, Yeivin quotes only the last two atoms with their [[ק]], because"
            " that section is about places where the ketiv and the qere divide the atoms differently.",
            "Breuer’s list in Da’at Miqra has only the letters of the ketiv, with points shown against them. So does the"
            " Jerusalem Crown’s list, which leaves out qere notes by rule.",
            "By the doc-note’s fourth doc-part the Leningrad Codex has two notes, [[תלאום שמה]] and [[פלשתים]]. Dotan’s edition"
            " sets the qere on two lines, divided at the same place.",
        ),
        issues=(414, 413, 412),
        revised="2026-12-31",
    ),
    Page(
        "isaiah-10v15",
        "Isaiah 10:15",
        "should the Introduction’s chapter 5 mark the first [[י]] as the doubtful letter, not the second?",
        "The Introduction (chapter 5) marks the second [[י]] of [[מרימיו]] in the Aleppo Codex as doubtful in two places. In"
        " another place, as in the doc-note, it is the first [[י]] that is half erased.",
        "Yes. In the photograph of the Aleppo Codex the first [[י]] has lost its lower half, and the second is whole.",
        wrong=(
            "The Introduction’s chapter 5 contradicts itself about [[מרימיו]] in the Aleppo Codex. Its list of doubts has the"
            " second [[י]] in brackets, as the doubtful letter, and its table of spellings leaves the second [[י]] out."
            " Another item says that the lower part of the first [[י]] was erased, and the doc-note says so too.",
        ),
        forms=(
            ("MAM’s text", "mam"),
            (
                "Chapter 5’s list of doubts, with the second [[י]] in doubt",
                "list-of-doubts",
            ),
            ("The doc-note, with the first [[י]] in doubt and left out", "doc-note"),
        ),
        key=(
            "In chapter 5’s table of spellings, a colored letter is one that the other spelling lacks.",
        ),
        answer=(
            "The doubtful letter is the first [[י]]. In the photograph only its head is left, above a rubbed patch, and the"
            " second [[י]] is whole.",
            *images("isa10-close"),
            "Breuer’s list in Da’at Miqra gives the codex’s doubtful spelling without the first [[י]], and so do Breuer’s The"
            " Biblical Text in the Jerusalem Crown Edition and the Jerusalem Crown’s list.",
            *images("isa10-breuer"),
        ),
        change=(
            "The marks of doubt would move to the first [[י]], in the list of doubts and in the table of spellings.",
        ),
        more=(
            "The whole of the atom, and the two other lists:",
            *images("isa10-photo", "isa10-nusax", "isa10-crown"),
            "The Jerusalem Crown’s text, UXLC and the digital edition of Mikra’ot Gedolot Haketer have both of the yod"
            " letters.",
        ),
        issues=(414,),
    ),
    Page(
        "isaiah-55v5",
        "Isaiah 55:5",
        "which accent does Mikra’ot Gedolot Haketer have on [[ולקדוש]]?",
        "The Introduction (chapter 5) says that the edition Mikra’ot Gedolot Haketer decided for a merkha on [[ולקדוש]]. The"
        " doc-note says that it has a tevir.",
        "Open. Its digital edition has a merkha. The printed volume was not seen, and either passage may mean it.",
        wrong=(
            "In [[ולקדוש]] the Aleppo Codex seems to have a tevir, where the Leningrad Codex and the Cairo Codex have a"
            " merkha. So an edition that follows the Aleppo Codex must decide between the two. The Introduction’s chapter 5"
            f" says that Breuer and {HAKETER} both decided for the merkha. The doc-note says that Breuer did, and that Mikra’ot"
            " Gedolot Haketer has the tevir. Its third doc-part names the editions that have the merkha, and Mikra’ot Gedolot"
            " Haketer is not among them.",
        ),
        forms=(
            (
                "With a merkha: MAM’s text, and by chapter 5 Mikra’ot Gedolot Haketer",
                "mam",
            ),
            ("With a tevir: by the doc-note Mikra’ot Gedolot Haketer", "tevir"),
        ),
        answer=(
            "The digital edition of Mikra’ot Gedolot Haketer has the merkha: see its text of "
            + link("https://www.mgketer.org/mikra/12/55/1/mg/106", "Isaiah 55")
            + ". The printed volume of Isaiah was not at hand, and it may differ: at Joshua 14:7, by the doc-note there, the"
            " printed edition and the digital one do.",
            "The doc-note may mean the printed volume, and so may chapter 5. By "
            + link(
                f"{site_links.SITE_URL}mam-intro/appendices.html#editions-from-tiberian-manuscripts",
                "the Introduction’s appendices",
            )
            + ", MAM used the printed volumes, and convenient access to the digital edition of the whole Bible came only about"
            " 2018.",
        ),
        left=(
            "Which accent does the printed volume of Isaiah have? If it has a tevir, each of the two passages could name the"
            " edition that it means. If it has a merkha, the doc-note would say that Mikra’ot Gedolot Haketer has the merkha.",
        ),
        more=(
            "The images show the accent in the manuscripts, which the editions had to judge. They do not answer this page’s"
            " question, which is about an edition. First the Aleppo Codex, with an undisputed tevir and an undisputed merkha on"
            " the same page, to compare:",
            *images("isa55-aleppo", "isa55-aleppo-tevir"),
            "The Leningrad Codex, and Breuer’s list in Da’at Miqra:",
            *images("isa55-leningrad", "isa55-breuer"),
            "The Jerusalem Crown’s list gives the Aleppo Codex a tevir, and its text has a merkha. Dotan’s edition has a"
            " merkha.",
        ),
        unchecked=(
            "The printed volume of Isaiah in Mikra’ot Gedolot Haketer was not seen.",
        ),
        issues=(414,),
    ),
    Page(
        "isaiah-59v19",
        "Isaiah 59:19",
        "should the Introduction’s chapter 5 say that the manuscripts close to the Aleppo Codex have no maqaf?",
        "The Aleppo Codex joins [[רוח יהוה]] with a maqaf. The Introduction (chapter 5) says that the manuscripts close to it do"
        " so too, and the doc-note gives them no maqaf.",
        "Yes. In photographs, none of the five manuscripts that chapter 5 names here has a maqaf.",
        wrong=(
            "The Aleppo Codex joins [[רוח יהוה]] with a maqaf, though the first atom seems to have a merkha, a conjunctive accent. The"
            " Introduction’s chapter 5 says that it is so too in the manuscripts close to that codex and in the printed"
            " tradition. The doc-note gives them the same as MAM’s text, a merkha and a tipeḥa, and speaks of a maqaf only in"
            " the Aleppo Codex.",
        ),
        forms=(
            ("MAM’s text, and by the doc-note the close manuscripts: no maqaf", "mam"),
            ("The close manuscripts by chapter 5: a maqaf", "with-maqaf"),
        ),
        key=("In chapter 5’s item, square brackets enclose a list of manuscripts.",),
        answer=(
            "The doc-note is right. In photographs, none of the five manuscripts that chapter 5 names here has a maqaf"
            " between the two atoms. Three of the five are the Leningrad Codex, Sassoon 1053 and the Cairo Codex:",
            *images(
                "isa59-leningrad",
                "isa59-sassoon1053",
                "isa59-sassoon1053-maqaf",
                "isa59-cairo",
            ),
            "The other two are EVR II B 55 and Cairo 25. Claude saw them in photographs that are not shown here. Neither has"
            " a maqaf between these atoms, and in both of them other maqaf marks near this place are clear.",
            "Under the [[ר]] each of the five has one stroke. It leans like a merkha in Sassoon 1053 and the Cairo Codex, and"
            " less in the Leningrad Codex and EVR II B 55. In Cairo 25 it is almost upright. The doc-note takes it for a"
            " merkha in all five. That fits, since an atom with no maqaf after it normally has an accent of its own.",
            "Breuer’s list in Da’at Miqra gives no maqaf to the Leningrad Codex, the Cairo Codex and the Second Rabbinic"
            " Bible. What they share with the Aleppo Codex, by that list, is the merkha.",
            *images("isa59-breuer"),
            "As for the printed tradition, "
            + link(
                f"{site_links.SITE_URL}mam-intro/ch2.html#fn-en-86",
                "footnote 86 of the Introduction’s chapter 2",
            )
            + " says that it has no maqaf after an atom with a conjunctive accent. The list that follows there, of places where"
            " MAM’s text leaves such a maqaf out, begins with this verse.",
        ),
        change=(
            "The Introduction’s chapter 5 would say that these manuscripts and the printed tradition have the merkha, without a"
            " maqaf.",
        ),
        more=(
            "The Aleppo Codex, and Yeivin on a maqaf after a conjunctive in it:",
            *images("isa59-aleppo", "isa59-yeivin"),
            "Dotan’s edition of the Leningrad Codex has no maqaf either.",
        ),
        issues=(414,),
    ),
    Page(
        "ezekiel-17v17",
        "Ezekiel 17:17",
        "should the Introduction’s chapter 5 give the ḥataf to the Aleppo Codex, not to the Leningrad Codex?",
        "The Introduction (chapter 5) gives the ḥataf of [[סללה]] to the Leningrad Codex, and the doc-note gives it to the"
        " Aleppo Codex.",
        "Yes. The Aleppo Codex has a ḥataf pataḥ there, and the Leningrad Codex a plain shewa.",
        wrong=(
            "The Introduction’s chapter 5 lists the ḥataf vowels under letters that are no gutturals in the Aleppo Codex or in"
            " the Leningrad Codex. At this verse the ḥataf of [[סללה]] has the sign of the Leningrad Codex, [[ל]], which these"
            " lists otherwise have only where the Aleppo Codex is lost. The doc-note gives the ḥataf to the Aleppo Codex,"
            " [[א]].",
        ),
        forms=(
            (
                "MAM’s text, with a shewa and a small sign above the letter, by which MAM marks a shewa that is a ḥataf in the"
                " codex",
                "mam",
            ),
            ("The ḥataf that chapter 5 and the doc-note speak of", "xataf"),
        ),
        answer=(
            "The doc-note is right. In the photographs the Aleppo Codex has a ḥataf pataḥ, and the Leningrad Codex a plain"
            " shewa.",
            *images("ezek17-aleppo", "ezek17-leningrad"),
            "Breuer’s list says the same of both, and the Jerusalem Crown’s list gives the Aleppo Codex the ḥataf.",
        ),
        change=(
            "In chapter 5’s list [[ל]], the Leningrad Codex, would be replaced by [[א]], the Aleppo Codex.",
        ),
        more=(
            "Breuer’s list in Da’at Miqra, with the note that it cites, and the note that this note cites:",
            *images("ezek17-breuer", "ezek17-breuer-note12", "ezek17-breuer-note1"),
            "The Jerusalem Crown’s list:",
            *images("ezek17-crown-list"),
            "Dotan’s edition of the Leningrad Codex has a plain shewa.",
        ),
        issues=(442,),
    ),
    Page(
        "amos-8v13",
        "Amos 8:13",
        "should the doc-note say that three leaves are lost, not four?",
        "The Introduction (chapter 4) says that the Aleppo Codex has lost three leaves here, and the doc-note says four.",
        "Yes. By a count of letters, the lost text filled about three leaves.",
        wrong=(
            "The Aleppo Codex lacks the text from here to Micah 5:1. The Introduction’s chapter 4 says that three leaves are"
            " lost, and the doc-note says four.",
        ),
        key=(
            "In chapter 4’s words “the first place” is the first of two gaps in the book of the Twelve Prophets.",
        ),
        answer=(
            "Three leaves are lost. Yeivin’s The Aleppo Codex of the Bible, page 2, names the lost parts but does not count the"
            " leaves, so Claude counted letters. The lost text has as many letters as about 3.1 leaves of the codex. As a test"
            " of the method, the same was done for four other gaps, and each time the result comes close to the number that"
            " chapter 4 has. The row of this page’s question is in bold.",
            _letter_count,
            "The letters are those of MAM’s text, and the third column is an average of the six whole leaves nearest to the"
            " gap. With the fullest of these leaves the count for this gap would be 2.8, and with the least full 3.2. Four does"
            " not fit. This is a calculation, not a report by somebody who saw the codex.",
        ),
        change=("The doc-note would say three, as chapter 4 does.",),
        issues=(443,),
    ),
)
