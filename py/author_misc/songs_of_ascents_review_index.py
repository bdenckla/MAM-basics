"""Exports gen_html_file, which writes gh-pages/songs-of-ascents-review/index.html.

Ported from the Google Doc 'Review of Mitchell's "The Songs of Ascents"', Ben's review of
a book by David C. Mitchell. Its published copy is
https://docs.google.com/document/d/e/2PACX-1vRahgc2mWcB5AVwJp7XYcTpmohdh8X3eeAadN0Ute7QbfLMjP9g82wICDi7CWaEfyLKtkn-GzE5j6wx/pub
and the document itself is
https://docs.google.com/document/d/1wQlELb2BDyy1VWnToQqf2uq2SU1SSVD2Fqw93GI0y8g/edit
A throwaway converter generated this module from the document's zip export of
2026-12-28, whose words agreed with the published copy's word for word, so no
prose and no Hebrew was retyped.

THE WORDS ARE THE DOCUMENT'S, except where Ben's decisions 80-1 to 80-4 of the same
day changed them. The document has none of these changes:

* in the second table, on Psalm 126:6, the accent under the lamed is named mahapakh in
  both columns, where the document has merkha, and the legarmeh in the consensus's
  column is red, as in the first table.
* the sentence in parentheses on Flender's list has its period inside them.
* two accents' names have the site's spellings, mahapakh and oleh veyored. The title of
  Mitchell's Appendix IV and the name in Mitchell's column of the first table keep their
  spelling, each in a constant with the pragma of py/tests/test_transliterations.py.

THE H1 IS THE DOCUMENT'S NAME. The document has no title in its text, so the h1 is
its file's name, with the curly quotation marks that the site's main page already
gave it in its link to the document.

INVISIBLE CHARACTERS. The document's 16 no-break spaces are ordinary spaces here,
for the reason that review_of_hebrew_reader_for_the_pentateuch.py gives. Its 24
combining marks of Latin letters, such as the dot of an "h" with a dot below, are
composed with their letters (NFC).

THE REST IS HOUSE STYLE, not rewording:

* the $ keys that dollar_sub requires. Each renders the document's own spelling, apart
  from the two names above. An italic name with no such key is urwotm_common.romanized.
* bold is author.emphasis, except in the tables' header cells, which a <th> makes
  bold by itself, and the italic titles are author.book_title.
* the tables' Hebrew is author.hbo_big, since the document drew it at twice the size
  of the text beside it.
* the tables have no borders.
* an image is as wide, against the line, as the document drew it: the document's
  line of 624 pixels is 40em here.
"""

from author_misc import urwotm_common
from mb_author import author
from mb_cmn import paths
from mb_cmn import site_links
from mb_misc import mb_html


def gen_html_file():
    """Write the page into the review's folder, and return its path."""
    cbody = [
        author.heading_level_1(_TITLE),
        author.para(_P01),
        author.para(_P02),
        author.unordered_list(_UL01),
        author.para(_P03),
        author.para(_P04),
        author.para(_P05),
        author.para(_P06),
        author.unordered_list(_UL02),
        author.para(_P07),
        author.para(_P08),
        author.para(_P09),
        author.para(_P10),
        author.para(_P11),
        author.para(_P12),
        author.para(_P13),
        author.para(_P14),
        author.para(_P15),
        author.para(_P16),
        author.para_for_img(
            "List of accents -- Yeivin ITM section 358.png", width_em=33.8
        ),
        author.para(_P17),
        author.para_for_img("List of accents -- Flender page 19.png", width_em=33.8),
        author.para(_P18),
        author.para(_P19),
        author.para(_P20),
        author.para_for_img("Psalm 131v1 -- Mitchell.jpg", width_em=33.8),
        author.para(_P21),
        author.std_table(_TABLE01, coldirs=_COLDIRS, arg_to_troh=_TABLE_HEAD01),
        author.para(_P22),
        author.para_for_img("Psalm 126v6 -- Mitchell.jpg", width_em=33.8),
        author.std_table(_TABLE02, coldirs=_COLDIRS, arg_to_troh=_TABLE_HEAD02),
    ]
    fname, _title = author.help_gen_html_file(
        __file__, (_OUT_DIR, _CSS_HREFS), _FNAME, _TITLE, cbody, viewport=True
    )
    return _OUT_DIR / fname


def _red(contents):
    """What the tables have in red: where Mitchell and the consensus differ."""
    return author.span_color(contents, "#ff0000")


_TITLE = "Review of Mitchell’s “The Songs of Ascents”"
_FNAME = "index.html"
_OUT_DIR = paths.gh_pages_dir() / "songs-of-ascents-review"
_PAGE = (_OUT_DIR / _FNAME).relative_to(paths.gh_pages_dir()).as_posix()
_CSS_HREFS = (
    site_links.site_href(_PAGE, "document.css"),
    site_links.site_href(_PAGE, "MAM-with-doc/misc/style.css"),
)
_COLDIRS = ("rtl", "ltr", "ltr", "ltr")

_URL_SONGS_OF_ASCENTS = "https://brightmorningstar.org/publications/songs-of-ascents/"
_URL_FLENDER = "http://www.jewish-music.huji.ac.il/index.php/en/content/hebrew-psalmody-structural-investigation"

_SILLUQ = urwotm_common.romanized("silluq")
_TIFXA = urwotm_common.romanized("tifḥa")
_REVIA_QATAN = urwotm_common.romanized("revia qatan")
# Mitchell's names: the first in the title of his Appendix IV, the second in the table.
_OLEH_VEYORED = urwotm_common.romanized("oleh ve-yored")  # translit-ok
_AYIN_OLEH_VEYORED = urwotm_common.romanized("ʿoleh ve-yored")  # translit-ok

_P01 = [
    "This is a review of ",
    author.anchor_h(
        author.book_title(
            "The Songs of Ascents: Psalms 120 to 134 in the Worship of Jerusalem’s Temples"
        ),
        _URL_SONGS_OF_ASCENTS,
    ),
    " by David C. Mitchell.",
]
_P02 = "I can only review with some authority the following parts of this book:"
_UL01 = [
    "Chapter 12 (“Restoring the Temple Song”)",
    "the start of Chapter 13 (“The Songs of Zion”)",
    [
        "Appendix IV (4) (“",
        urwotm_common.romanized("Revia mugrash"),
        " and ",
        _OLEH_VEYORED,
        "”)",
    ],
]
_P03 = (
    "Yet, these parts seem so central to the book that I feel it is fair to"
    " judge the book as a whole based on these parts."
)
_P04 = (
    "Commendably, Mitchell engages with (and even accepts!) the rediscovery of"
    " the Tiberian distinction between $ah and $galgal. As Mitchell notes,"
    " Israel Yeivin made this advance in understanding the poetic trope about"
    " 60 years ago."
)
_P05 = (
    "On the other hand, Mitchell fails to engage with (and therefore"
    " implicitly rejects) many more basic premises of the consensus"
    " understanding of the poetic trope. This consensus was established at"
    " least as early as Wickes' treatise, published about 140 years ago."
    " (Mitchell lists this treatise in his bibliography but does not seem to"
    " engage with the contents of this treatise or later similar works. Or, at"
    " least, Mitchell does not engage in the most basic ways I would expect; I"
    " may have missed a few passing references to Wickes or later similar"
    " works.)"
)
_P06 = (
    "The basic premises that Mitchell implicitly rejects include the following"
    " (I summarize them here and then proceed to give more details further"
    " below):"
)
_UL02 = [
    [
        "There are several sub- and superlinear marks that the consensus",
        " interprets as having two context-dependent meanings. Mitchell implicitly",
        " rejects all such distinctions for his purposes, presumably because",
        " Haïk-Vantoura did the same. I describe these rejected distinctions",
        " further below.",
    ],
    [
        "There is a vertical bar (neither sub- nor superlinear) that the consensus",
        " interprets as having two context-dependent meanings. Mitchell implicitly",
        " rejects this bar entirely, i.e. implicitly rejects the relevance of any",
        " meaning of this bar for his purposes. Presumably he implicitly rejects",
        " this bar because Haïk-Vantoura did the same. I describe the consensus",
        " meanings of this bar further below.",
    ],
]
_P07 = "Now for the details:"
_P08 = [
    "By far the most radical rejection Mitchell makes (implicitly no less!) is",
    " of the consensus distinction between the accents ",
    _SILLUQ,
    " and $meteg, which share a sublinear mark of the same shape. (",
    urwotm_common.romanized("Meteg"),
    " is also known as $gaya_with_half_ring_for_ayin.) In consensus theory and",
    " practice, $meteg is sometimes not even considered part of the trope",
    " system, or only at the edges of the trope system. Yet, Mitchell treats",
    " $meteg as a first-class accent identical to ",
    _SILLUQ,
    ", without comment. (Or without comment I could find.)",
]
_P09 = [
    "Although our topic here is the poetic system, I think it is worth noting",
    " that the distinction between ",
    _SILLUQ,
    " and $meteg is part of the consensus on both the prose and poetic",
    " systems. Indeed it is one of the few things in common between the",
    " systems, and is viewed as basic to both systems. It is one of the first",
    " things one would typically learn about either system. Immediately",
    " thereafter, one might then move on to learn about $atnax, where one",
    " would find that things already start to diverge between the two",
    " systems. Or, in learning about the poetic system, one might move on",
    " from ",
    _SILLUQ,
    " to $oleh_veyored rather than $atnax, showing this divergence even more",
    " clearly.",
]
_P10 = (
    "I hope I have shown how surprising it is that Mitchell chooses to"
    " implicitly rather than explicitly reject a distinction that is so basic"
    " to both the prose and poetic trope systems."
)
_P11 = [
    "Mitchell also implicitly rejects the consensus sublinear distinction",
    " between $tarxa and $dexi. (Mitchell uses the name ",
    _TIFXA,
    " to describe his conflation of $tarxa and $dexi. ",
    urwotm_common.romanized("Tifḥa"),
    " is a name that, at least in the modern sources I see, is more often",
    " restricted in use to a prose-system accent using the same-shaped mark as",
    " $tarxa and $dexi. But this naming choice of Mitchell's matters little,",
    " since, confusingly, the names of the accents vary widely across time and",
    " place and same-shaped marks often interchange accent names between the",
    " poetic and prose system if we move from one naming system to another.",
    " So, it is likely that Mitchell's choice of ",
    _TIFXA,
    " has precedent in some naming system as the name for either $tarxa or",
    " $dexi but not both. I find it unlikely that any system uses the name ",
    _TIFXA,
    " for ",
    author.emphasis("both"),
    " $tarxa and $dexi, as Mitchell does.)",
]
_P12 = (
    "Mitchell also implicitly rejects the consensus superlinear distinction"
    " between $tsinnor and $tsinnorit."
)
_P13 = (
    "There is a vertical bar (neither sub- nor superlinear) that the consensus"
    " interprets as having two context-dependent meanings: one meaning being"
    " $paseq, and the other meaning being $legarmeh. Mitchell implicitly"
    " rejects the relevance of any meaning of this bar for his purposes. It is"
    " common for $paseq to be considered not a part of (or at most only at the"
    " edges of) the trope system, but one would expect Mitchell to at least"
    " note this."
)
_P14 = (
    "Far more radical than ignoring this bar's role as $paseq is ignoring its"
    " role as $legarmeh. The consensus considers $legarmeh to be part of the"
    " poetic trope system, not as an accent in its own right but as a"
    " modifier to three other marks: $shalshelet, $mahapakh, and $azla. Of"
    " these three, $mahapakh would presumably be of great interest to"
    " Mitchell since it is one of the below-marks. (The below-marks are the"
    " marks that he (via Haïk-Vantoura) considers to be the most important.)"
    " So, it is surprising that Mitchell does not at least explain his"
    " reasons for rejecting the distinction between $mahapakh and $mahapakh"
    " $legarmeh. I.e., it is surprising that he rejects it implicitly rather"
    " than explicitly."
)
_P15 = (
    "Above I have given Mitchell the benefit of the doubt in my assumption"
    " that he is aware of certain distinctions, but rejects them implicitly,"
    " i.e. finds them so clearly irrelevant to his purposes as to not even"
    " merit explicit rejection. Although it is less charitable of me to"
    " suggest it, another possibility I feel we must consider is that he fails"
    " to mention these distinctions simply because he is unaware of them."
)
_P16 = [
    "Below I provide a list of accents from section 358 (page 264) of Revell’s",
    " 1980 translation of Yeivin’s ",
    author.book_title("Introduction to the Tiberian Masorah"),
    ". This shows the set of distinctions observed in the consensus. ($icap_Ah",
    " is not included in this list but is covered elsewhere in that book.)",
    " (This list is divided according to another consensus set of distinctions",
    " rejected by Mitchell, that of disjunctives and conjunctives. As far as I",
    " know he rejects the distinction between conjunctives and disjunctives",
    " implicitly rather than explicitly.)",
]
_P17 = [
    "Similarly, here is a list of accents from page 19 of ",
    author.anchor_h(
        [
            "Reinhard Flender’s ",
            author.book_title("Hebrew Psalmody: A Structural Investigation"),
        ],
        _URL_FLENDER,
    ),
    ". (Flender’s list is itself derived from Breuer’s 1989 work on the",
    " accents.)",
]
_P18 = [
    "Flender includes both the ",
    urwotm_common.romanized("gadol"),
    " and ",
    urwotm_common.romanized("qatan"),
    " “flavor” of $revia even though they cannot be locally distinguished,",
    " i.e. to distinguish them requires context broader than just that of the",
    " word in question. As one would expect, Yeivin covers these two “flavors”",
    " of $revia but he happens to not include them in his list, presumably",
    " because of their “non-locality.” (The fact that in Flender’s list, the ",
    _REVIA_QATAN,
    " dot appears in a slightly off-center location relative to its $alef",
    " placeholder is an unintentional typographic error.)",
]
_P19 = (
    "(Incidentally, Flender is cited by Mitchell, but I would have expected"
    " Mitchell to engage much more deeply with Flender’s work, as it seems to"
    " me quite relevant.)"
)
_P20 = [
    "To illustrate some of the distinctions implicitly rejected by Mitchell,",
    " I’ll conclude by looking at the first verse of Psalm 131. Here is how it",
    " appears in ",
    author.book_title("The Songs of Ascents"),
    " (apologies for the low resolution photo):",
]
_P21 = [
    "Let’s look at how Mitchell’s trope signs for this verse compare with the",
    " consensus reading. (My phonetic transcription differs a little from",
    " Mitchell’s but those differences are not relevant to our purposes here.)",
    " (I put $meteg in square brackets since the consensus considers it to be",
    " at most on the edges of the trope system and certainly not an accent in",
    " its own right.) (I ignore the (non-local) distinction between ",
    urwotm_common.romanized("revia gadol"),
    " and ",
    _REVIA_QATAN,
    ", but this too could be considered a consensus distinction implicitly",
    " rejected by Mitchell.)",
]
_TABLE_HEAD01 = [
    "",
    "",
    "Mitchell",
    ["consensus", mb_html.line_break(), "(if different)"],
]
_TABLE01 = [
    [author.hbo_big("שִׁ֥יר"), author.emphasis("shír"), "$merkha", ""],
    [
        author.hbo_big("הַֽמַּעֲל֗וֹת"),
        ["ham·ma·‘ă·", author.emphasis("lót")],
        [_red(_SILLUQ), mb_html.line_break(), "$revia"],
        [_red("[$meteg]"), mb_html.line_break(), "$revia"],
    ],
    [
        author.hbo_big("לְדָ֫וִ֥ד"),
        ["l", mb_html.sup("e"), "·da·", author.emphasis("vid")],
        _AYIN_OLEH_VEYORED,
        "",
    ],
    [
        author.hbo_big("אֲדֹנָ֤י׀"),
        ["’ă·dó·", author.emphasis("nay")],
        [_red("generic"), " $mahapakh"],
        ["$mahapakh ", _red("$legarmeh")],
    ],
    [author.hbo_big("לֹא־גָבַ֣הּ"), ["ló-ga·", author.emphasis("vah")], "$munax", ""],
    [
        author.hbo_big("לִ֭בִּ֭י"),
        ["lib·", author.emphasis("bí")],
        _red(_TIFXA),
        _red("$dexi"),
    ],
    [
        author.hbo_big("וְלֹא־רָמ֣וּ"),
        ["v", mb_html.sup("e"), "·ló-ra·", author.emphasis("mu")],
        "$munax",
        "",
    ],
    [author.hbo_big("עֵינַ֑י"), ["‘é·", author.emphasis("nay")], "$atnax", ""],
    [
        author.hbo_big("וְלֹֽא־הִלַּ֓כְתִּי׀"),
        ["v", mb_html.sup("e"), "·ló-hil·", author.emphasis("lakh"), "·tí"],
        [_red("generic"), " $shalshelet"],
        ["$shalshelet ", _red(urwotm_common.romanized("gedolah"))],
    ],
    [
        author.hbo_big("בִּגְדֹל֖וֹת"),
        ["big·dó·", author.emphasis("lót")],
        _red(_TIFXA),
        _red("$tarxa"),
    ],
    [
        author.hbo_big("וּבְנִפְלָא֣וֹת"),
        ["uv·nif·la·", author.emphasis("’ót")],
        "$munax",
        "",
    ],
    [
        author.hbo_big("מִמֶּֽנִּי׃"),
        ["mim·", author.emphasis("men"), "·ní"],
        _SILLUQ,
        "",
    ],
]
_P22 = (
    "Although Psalm 131:1 shows many of Mitchell’s rejections, it does not"
    " show his rejection of the distinction between $tsinnor and $tsinnorit."
    " For that, the first three words of Psalm 126:6 serve:"
)
_TABLE_HEAD02 = ["", "", "Mitchell", "consensus"]
_TABLE02 = [
    [
        author.hbo_big("הָ֘ל֤וֹךְ"),
        ["ha·", author.emphasis("lókh")],
        [_red("generic"), " $tsinnor", mb_html.line_break(), "$mahapakh"],
        [_red("$tsinnorit"), mb_html.line_break(), "$mahapakh"],
    ],
    [
        author.hbo_big("יֵלֵ֨ךְ׀"),
        ["yé·", author.emphasis("lékh")],
        [_red("generic"), " $azla"],
        ["$azla ", _red("$legarmeh")],
    ],
    [
        author.hbo_big("וּבָכֹה֮"),
        ["u·va·", author.emphasis("khó")],
        [_red("generic"), " $tsinnor"],
        [_red("specific"), " $tsinnor"],
    ],
]
