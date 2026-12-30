"""The questions on the Torah."""

from intro_doc_evidence.page import Page, images, issue

BRACKETS = "In chapter 3’s lists square brackets enclose what MAM or a source has."

PAGES = (
    Page(
        "genesis-2v10",
        "Genesis 2:10",
        "should the Introduction’s chapter 3 stop quoting [[ונהר]] as an example of an unexpected dagesh?",
        "The Introduction (chapter 3, footnote 50) gives [[ונהר]] in the Leningrad Codex as an example of an unexpected"
        " dagesh. The doc-note says that the dot is a stain.",
        "Yes. The dot is a stain on the parchment, not a dagesh.",
        wrong=(
            "A footnote in the Introduction’s chapter 3 quotes [[ונהר]] from the Leningrad Codex with a dagesh in the [[ר]],"
            " as an example of an unexpected dagesh. The doc-note says that the dot is a stain on the parchment.",
        ),
        forms=(
            ("MAM’s text", "mam"),
            ("The footnote, for the Leningrad Codex", "leningrad"),
        ),
        answer=(
            "The dot is a stain. In the color photograph it is orange-brown, like the spots in the empty margin above the"
            " column, while the letters, the points and the dagesh marks are black.",
            *images("gen2-photo", "gen2-photo-wide"),
            "Golinets, who examined such dots in the codex itself, says that almost all of them are specks, and that the"
            " specks are brown while the text is in black ink. Golinets does not name this verse, and warns that even color"
            " photographs do not always settle such a case. Here the difference of color is plain. Dotan’s edition has no"
            " dot here.",
        ),
        change=(
            "The example would be deleted from the footnote. In the Hebrew it also has the wrong verse, 1:10; the English"
            " translation already has the right one.",
        ),
        more=(
            "An undisputed dagesh, two lines below the dot, to compare:",
            *images("gen2-photo-dagesh"),
            "Golinets on such dots:",
            *images("gen2-golinets-specks", "gen2-golinets-brown"),
            "Dotan’s edition:",
            *images("gen2-bhl"),
            "Breuer’s list in Da’at Miqra, the Jerusalem Crown’s list and Dotan’s Appendix A have nothing at this verse. WLC"
            " had the dot, with a note, up to version 4.20, and has none in version 4.22. UXLC removed it in 2021, as"
            " “probably an artifact”.",
        ),
        related=(
            "A related question: the other examples in the footnote",
            "Two other examples in the footnote, at Ecclesiastes 9:15 and at Lamentations 1:1, are brown specks too,"
            " according to Golinets. The proposed footnote still has them, because the photographs alone do not settle them:"
            " a brown smear runs from the dot at Ecclesiastes 9:15, but the dot at Lamentations 1:1 has the color of the"
            " dagesh in the next letter. If Golinets is right, these two examples would be deleted as well, and MAM’s"
            " doc-notes on the two verses and their items in the Introduction’s chapter 4 would change.",
            *images("eccl9v15-leningrad", "lam1-leningrad"),
            "What Golinets says of the two. In these lines BH, BHS and BHQ are three successive editions of the Biblia"
            " Hebraica, and BHL is Dotan’s edition. SESB 3, BibleWorks and Accordance are Bible programs.",
            *images("gen2-golinets-eccl", "gen2-golinets-lam", "gen2-golinets-others"),
            "Golinets does not mention the remaining example, at Ecclesiastes 7:29. Its dot looks like the dagesh in the next"
            " letter, only smaller and paler. Dotan’s Appendix A has this dagesh with a question mark, MAM’s doc-note calls"
            " it certain, and UXLC added it in 2023. WLC has none.",
            *images("eccl7v29-leningrad"),
        ),
        issues=(410,),
        uxlc=(
            "2021.04.01/2020.12.29-1",
            "2023.10.19/2023.09.11-19 (Ecclesiastes 7:29)",
        ),
    ),
    Page(
        "leviticus-3v17",
        "Leviticus 3:17",
        "should the meteg in the doc-note’s quotation be deleted?",
        "The doc-note contradicts itself: it quotes [[מושבתיכם]] from three manuscripts with a meteg, and says that they have"
        " none.",
        "Yes. In photographs, two of the three manuscripts that it quotes have no meteg there, and the doc-note itself says"
        " that there is none.",
        wrong=(
            "The doc-note contradicts itself. Its third doc-part quotes [[מושבתיכם]] from Firkovich B 17, Or. 4445 and"
            " Sassoon 1053 with a meteg under the [[ב]], and adds “no [[געיה]]”. The [[געיה]], or gaya, is another name of"
            " the meteg. At Leviticus 23:3 the doc-note quotes the same atom from the same three manuscripts without a"
            " meteg, and adds the same words. The atom ends that verse, so the stroke under its [[כ]] is a silluq, which has"
            " the shape of a meteg.",
        ),
        forms=(
            ("MAM’s text; the doc-note gives the three manuscripts the same", "mam"),
            ("The atom that “no [[געיה]]” describes", "without"),
        ),
        answer=(
            "The photographs of two of the three manuscripts show no meteg under the [[ב]]. In that of Or. 4445 nothing"
            " stands there. In that of Sassoon 1053 there is no stroke either, but a gray rubbed patch lies where a meteg would"
            " stand, so this manuscript is less certain. The third, Firkovich B 17, is blurred there, and its photograph"
            " settles nothing.",
            *images("lev3-or4445", "lev3-sassoon1053"),
            "The doc-notes at Leviticus 23:14 and 23:31 also quote the atom from these three manuscripts without a meteg."
            " What the third doc-part quotes at 3:17 is the same as MAM’s own text, meteg and all, so the meteg was probably"
            " left in by mistake.",
        ),
        change=("The meteg would be deleted from the quotation.",),
        more=(
            "An undisputed silluq in each of the two manuscripts, to compare:",
            *images("lev3-or4445-silluq", "lev3-sassoon1053-silluq"),
            "Firkovich B 17, the third manuscript, is blurred here, as the doc-note’s first doc-part says. Claude saw it in a"
            " photograph that is not shown here. Under the [[מ]] is a gray smudge, in which no stroke can be seen. Under the"
            " [[ב]], at the edge of a dark stain, is a pale gray patch with no clear shape. So the photograph does not settle"
            " whether a meteg stood under the [[ב]], and the third doc-part rightly has a question mark after this"
            " manuscript’s sign, [[ל1]].",
            "The Leningrad Codex has its meteg under the first letter and perhaps, as the doc-note’s second doc-part says, an"
            " erased one under the [[ב]]:",
            *images("lev3-leningrad", "lev3-crown"),
            "Breuer’s list in Da’at Miqra has only a difference of spelling at Leviticus 3:17. It leaves out most differences"
            " in gaya marks, so its silence says nothing about this one.",
        ),
        unchecked=(
            "Breuer’s “Doubts That Cannot Be Resolved”, which the doc-note’s first doc-part cites, was not at hand.",
        ),
        issues=(425,),
    ),
    Page(
        "numbers-1v10",
        "Numbers 1:10",
        "should [[פדהצור]] be deleted from the list of joined words in the Introduction’s chapter 3?",
        "The Introduction (chapter 3, the list of joined words) doubts whether the Leningrad Codex has [[פדהצור]] as one atom"
        " or as two. The doc-note gives one, without a doubt.",
        "Yes. The Leningrad Codex has one atom there, and no source that was consulted doubts it.",
        wrong=(
            "The Introduction’s chapter 3 has a list of joined words: what some of its sources have as one atom, and others as"
            " two. Its four sources are the Sephardic and Ashkenazic Torah scrolls, the Yemenite scrolls, the Aleppo Codex"
            " (or testimonies to it) and the Leningrad Codex. At this verse the list doubts whether the Leningrad Codex has"
            " [[פדהצור]] as one atom or as two. The doc-note gives one atom, without a doubt.",
        ),
        forms=(
            ("MAM’s text: one atom", "mam"),
            ("The other possibility in chapter 3: two atoms", "two"),
        ),
        key=(BRACKETS,),
        answer=(
            "The codex has one atom. Breuer’s list in Da’at Miqra gives it one, without a question mark.",
            *images("num1-breuer"),
            "Breuer’s The Biblical Text in the Jerusalem Crown Edition (page 25) and Dotan’s edition (page 193) give the codex"
            " one atom too. In the photograph the gap before [[צור]] is no wider than gaps inside other atoms of the line."
            " The photograph could not settle this alone, because whole atoms of the line stand almost as close together.",
            *images("num1-photo"),
        ),
        change=(
            "The item would be deleted. The list is of places where its four sources differ, and as far as is known they do"
            " not differ here if the codex has one atom. The list’s count, 11 words, would become 10, unless another item is"
            f" added: at Numbers 7:59 the doc-note gives the codex two atoms in the same name, without a doubt, and {issue(410)}"
            " asks to add it. With both changes the count stays at 11.",
        ),
        more=(
            "The same place, enlarged:",
            *images("num1-photo-near"),
            "WLC, UXLC and the Jerusalem Crown’s text have one atom. In Breuer’s list only Sassoon 507 has two atoms, which a"
            " maqaf joins.",
        ),
        issues=(410,),
    ),
    Page(
        "numbers-10v19",
        "Numbers 10:19",
        "should the doc-note have the question mark that the Introduction’s chapter 3 has?",
        "The Introduction (chapter 3, the list of joined words) doubts whether the Leningrad Codex has [[צורישדי]] as one"
        " atom or as two. The doc-note gives two, without a doubt.",
        "Yes. The doubt is real: Breuer has a question mark too, and a maqaf may have been erased there.",
        wrong=(
            "The Introduction’s chapter 3 has a list of joined words: what some of its sources have as one atom, and others as"
            " two. It doubts whether the Leningrad Codex has [[צורישדי]] as one atom or as two. The doc-note gives two atoms,"
            " without a doubt.",
        ),
        forms=(
            ("MAM’s text: one atom", "mam"),
            ("The doc-note, for the Leningrad Codex: two atoms", "two"),
        ),
        key=(BRACKETS,),
        answer=(
            "The doubt is justified. In the photograph the gap is as wide as gaps between atoms. But at the height of a"
            " maqaf two brown stubs stand in it, with a pale patch between them, as if a maqaf had been scraped off. UXLC’s"
            " change record of 2022 also says that a maqaf may have been erased there.",
            *images("num10-photo-near"),
            "A maqaf joins two atoms into one chanted word. If it was erased, the scribe may have wanted two atoms with"
            " nothing between them, or one undivided atom. No source that was consulted says which.",
            "Breuer’s list in Da’at Miqra gives the codex two atoms, with a question mark, and so does Breuer’s The Biblical"
            " Text in the Jerusalem Crown Edition (page 28).",
            *images("num10-breuer"),
            "WLC and UXLC have two atoms. Dotan’s edition has one, and its Appendix A has nothing here. The Jerusalem Crown’s"
            " text has one too, and its list has nothing at this verse, though it has the codex’s two atoms in the same name"
            " at Numbers 2:12. So the editors of these two editions seem to have seen one atom in the codex.",
        ),
        change=(
            "The doc-note would get a question mark after the sign of the Leningrad Codex. The two passages would also agree"
            " the other way round, if chapter 3 gave the codex two atoms without a doubt and the doc-note stayed as it is,"
            " but then neither would record the doubt.",
        ),
        more=(
            "This line and the line above it, both whole, to compare the spaces:",
            *images("num10-photo"),
            "Dotan’s edition:",
            *images("num10-bhl"),
            "Breuer’s list has a merkha under the [[ר]] in the codex. UXLC’s change record says that the mark is a meteg, as in"
            " the doc-note.",
        ),
        issues=(410,),
        uxlc=("2022.10.19/2022.07.02-19",),
    ),
    Page(
        "numbers-22v5",
        "Numbers 22:5",
        "should the Introduction’s chapter 3 name Cassuto’s lists, [[א(ר)]], and not Saphir’s notes, [[א(ס)]]?",
        "The Aleppo Codex has lost this page. As the testimony for [[בעור]] there, the Introduction (chapter 3, footnote 33)"
        " names the silence of Saphir’s notes, and the doc-note that of Cassuto’s lists. Both prefer the testimonies for"
        " [[בער]].",
        "Yes. The silence is that of a list of differences that Cassuto copied.",
        wrong=(
            "The Aleppo Codex has lost its page with this verse, so its spelling is known only from testimonies. Some of them"
            " say that it had [[בער]], without a [[ו]]. Against them both the Introduction and the doc-note set a testimony from"
            " silence: somebody noted where the codex differs from a book that has [[בעור]], and does not mention this atom, as"
            " if the codex had the same. The Introduction’s chapter 3 means the silence of Saphir’s notes, whose sign is"
            " [[א(ס)]]. The doc-note means the silence of Cassuto’s lists, whose sign is [[א(ר)]].",
            "The Hebrew of chapter 3 has [[א(ס)]]. Its English translation already has [[א(ר)]].",
        ),
        forms=(
            ("MAM’s text, without a [[ו]]", "mam"),
            ("The spelling that the silence speaks for, with a [[ו]]", "with-vav"),
        ),
        answer=(
            "The silence is that of Cassuto’s lists. Cassuto copied a list, by Sithon, of the places where the codex differs"
            " from a printed Ḥumash. That Ḥumash has [[בעור]], and the list does not mention the atom.",
            *images("num22-penkower-77"),
            "Saphir’s notes only answer questions about particular atoms, and this one is not among them. So their silence says"
            " nothing.",
            *images("num22-sapir"),
        ),
        change=(
            "One letter of the Hebrew would be replaced. The English translation already has [[א(ר)]].",
        ),
        more=(
            "Penkower’s evidence for the other spelling, [[בער]]. Amadi and Vital, like Sithon, noted spellings of the codex."
            " The “books of Yemen” here are Yemenite manuscripts of the Torah. They have the same spelling as the Yemenite"
            " scrolls of MAM’s passages:",
            *images("num22-penkower-87", "num22-penkower-87-note", "num22-penkower-68"),
        ),
        unchecked=(
            "Ofer’s article on Cassuto’s papers, which the doc-note cites, was not at hand. For what these papers have, this"
            " page depends on Penkower.",
        ),
        issues=(410,),
    ),
    Page(
        "deuteronomy-5v13",
        "Deuteronomy 5:13",
        "should the Introduction’s chapter 3 stop dividing the Leningrad Codex’s two accents between the two cantillations?",
        "At [[ליהוה]] the Leningrad Codex has a munaḥ and a merkha. The Introduction (chapter 3) gives one to each of the"
        " Decalogue’s two cantillations, and the doc-note does not.",
        "Yes. Both cantillations have a munaḥ here, so the merkha fits neither.",
        wrong=(
            "The Decalogue has two cantillations: the [[תחתון]] (taḥton, “lower”), which divides it by verses, and the"
            " [[עליון]] (ʿelyon, “upper”), which divides it by commandments. At [[ליהוה]] the Leningrad Codex has a munaḥ and"
            " a merkha. The Introduction’s chapter 3 gives the munaḥ to the [[עליון]] and the merkha to the [[תחתון]]. The"
            " doc-note names the two accents and does not divide them.",
        ),
        forms=(
            ("MAM’s text, in both cantillations: a munaḥ", "mam"),
            (
                "The Leningrad Codex, by chapter 3 and by the doc-note: a munaḥ and a merkha",
                "leningrad",
            ),
        ),
        answer=(
            "The doc-note is right. By its first doc-part seven other manuscripts, and perhaps the Aleppo Codex, have a munaḥ"
            " alone, for both cantillations. The Jerusalem Crown and Dotan’s edition have the two cantillations as separate"
            " texts, with a munaḥ in each. So the merkha fits neither.",
            *images("deut5-crown-taxton", "deut5-crown-elyon"),
            "Breuer’s list, Dotan’s Appendix A and the Jerusalem Crown’s list record the codex’s two accents, and do not"
            " divide them either.",
        ),
        change=(
            "The Introduction’s chapter 3 would name the two accents, as the doc-note does, and no cantillation. In the"
            f" Hebrew the parenthesis would also open before the codex’s sign, not after it, as {issue(410)} already asks.",
        ),
        more=(
            "The codex’s two marks, and an undisputed merkha in the same column, to compare:",
            *images("deut5-photo", "deut5-photo-merkha"),
            "Yeivin on the conjunctives, which Yeivin calls servi. The next atom has atnaḥ in the [[תחתון]] and revia in the"
            " [[עליון]], and before both a munaḥ is usual:",
            *images("deut5-itm-atnax", "deut5-itm-revia"),
            "Breuer’s list in Da’at Miqra, and two of its notes on another verse of the Decalogue. Where Breuer gives a mark to"
            " one cantillation, a note says so, and here there is none:",
            *images("deut5-breuer", "deut5-breuer-notes"),
            "Dotan’s edition has a munaḥ in both cantillations (pages 266 and 1228), and its Appendix A lists the codex’s two"
            " accents (page 1231).",
            "One source divides the accents as chapter 3 does. UXLC’s change record of 2022 says that the order of the two"
            " marks is probably not “the usual lower-then-upper” one, which takes the munaḥ as the accent of the [[עליון]] and"
            " the other mark as that of the [[תחתון]]. The record gives no reason. Before that change UXLC had a tipeḥa in"
            " place of the merkha, as WLC still has.",
            "No source that was consulted says why the codex has the merkha.",
        ),
        uxlc=("2022.07.04/2022.04.07-4 (Deuteronomy 5:14 in UXLC’s numbering)",),
        issues=(439,),
    ),
    Page(
        "deuteronomy-32v6",
        "Deuteronomy 32:6",
        "should the Introduction’s chapter 3 quote the Leningrad Codex’s [[ליהוה]] with a shewa, in two lists?",
        "The Introduction (chapter 3) quotes [[ליהוה]] from the Leningrad Codex in two lists with no point under the [[י]]."
        " The doc-note has a shewa there.",
        "Yes. The shewa under the [[י]] is clear in the photograph.",
        wrong=(
            "Two lists of the Introduction’s chapter 3 quote [[ליהוה]] from the Leningrad Codex with no point under the"
            " [[י]]. The doc-note quotes it with a shewa there. The [[ה]] before it is an atom of its own, and in MAM’s text"
            " it is a large letter.",
        ),
        forms=(
            ("MAM’s text", "mam"),
            ("The Introduction’s chapter 3, for the Leningrad Codex", "chapter-3"),
            ("The doc-note, for the Leningrad Codex", "doc-note"),
        ),
        key=(BRACKETS,),
        answer=(
            "There is a shewa. In the photograph two dots stand one above the other under the [[י]], as under the [[י]] of"
            " the divine name elsewhere on the same page.",
            *images("deut32-photo"),
        ),
        change=("The shewa would be added to the quotation in both lists.",),
        more=(
            "The divine name in two other verses of the same page, to compare:",
            *images("deut32-photo-31-29", "deut32-photo-32-3"),
            "WLC and UXLC have the shewa. So does Dotan’s edition (page 306), and it does not add one as a matter of course:"
            " at Deuteronomy 5:13, where the codex has [[ליהוה]] without a shewa, Dotan’s edition has none either (page 266)."
            " Breuer’s list in Da’at Miqra has the shewa too, but it writes the name here in a short"
            " form, with the same points for every source, so it proves little.",
        ),
        issues=(410,),
    ),
)
