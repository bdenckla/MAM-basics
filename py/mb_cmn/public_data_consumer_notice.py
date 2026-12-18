"""Canonical warning labels embedded in public structured-data products."""

MAM_PARSED_PLUS_DOCUMENTATION = (
    "https://bdenckla.github.io/MAM-basics/MAM-parsed/plus/html/"
    "mpplus.html#consumer-notice"
)
MAM_SIMPLE_DOCUMENTATION = (
    "https://bdenckla.github.io/MAM-basics/MAM-simple/"
    "reading-mam-simple.html#consumer-notice"
)
LENINGRAD_INDEX_DOCUMENTATION = (
    "https://github.com/bdenckla/MAM-basics/blob/main/"
    "doc/scan-pages.md#codex-entry-indexes"
)
ALEPPO_INDEX_DOCUMENTATION = (
    "https://github.com/bdenckla/MAM-basics/blob/main/"
    "aleppo/README.md#consumer-guide"
)
CAMBRIDGE_INDEX_DOCUMENTATION = (
    "https://github.com/bdenckla/MAM-basics/blob/main/"
    "cam1753/README.md#consumer-guide"
)
EVR_INDEX_DOCUMENTATION = (
    "https://github.com/bdenckla/MAM-basics/blob/main/"
    "evr-ii-b-55/README.md#consumer-guide"
)
WORD_INDEX_DOCUMENTATION = (
    "https://github.com/bdenckla/MAM-basics/blob/main/doc/scan-pages.md"
    "#word-level-index-of-koren-the-simanim-tanakh-and-the-simanim-tiqqun"
)

# What a Koren box at a ketiv/qere frames, and where Koren has the pointed qere: session
# 293's words of 2026-12-17, in section 5.6 of the word index's plan in doc/scan-pages.md,
# for Ben's answer to session 289's decision 289-6: "the hi-res indexing needs to be clear,
# if it has only indexed the Koren body text, that what it has indexed, in k/q cases, is
# the accented ketiv, not the pointed qere".
KOREN_KETIV_QERE_RULE = (
    "At a slot flagged kq, Koren's box frames the text, never the margin. Koren's text "
    "there has the accented ketiv, the ketiv's letters with their accents and no vowel "
    "points, and the pointed qere stands in the page's outer margin beside the line: the "
    "right margin on an even printed page and the left on an odd one, a second qere "
    "beside it in the verse's order, a third on a row just above or below. At some "
    "ketiv/qere, including every one in MAM's mater-lectionis template, Koren's text has "
    "the ketiv's letters with the qere's points, and the margin has nothing. A word read "
    "but not written has no slot: Koren's text has a space for it, holding only the "
    "qere's accent, and its pointed qere stands in the margin."
)


# What the Simanim Tanakh's text has at the ketiv/qere that step 6 of the word
# index's plan looked at, as section 11 of that plan in doc/scan-pages.md records it,
# for Ben's 295-3 A of 2026-12-18. Nobody has looked at its other ketiv/qere.
SIMANIM_TANAKH_KETIV_QERE_RULE = (
    "At a slot flagged kq, the box frames what the locator matched in the text column. "
    "At the four ordinary ketiv/qere looked at, 1 Kings 8:26, Joshua 15:63, Jeremiah "
    "48:20 and Jeremiah 51:34, the Simanim Tanakh's text has the pointed qere, which "
    "the box frames, and beside it, before or after it, the ketiv's letters unpointed "
    "in grey type, which no box frames. At Genesis 49:11, in MAM's mater-lectionis "
    "template, its text has the ketiv's letters with the qere's points and no grey "
    "ketiv. Nobody has looked at its other ketiv/qere."
)


def word_index_notice(edition_title: str) -> dict[str, object]:
    """Return the notice for one edition's word index, in in/scan-pages/words/.

    ``edition_title`` is the edition's title in ``scan_pages.editions.TITLES``. Koren's and
    the Simanim Tanakh's notices say what the edition has at a ketiv/qere; nobody has
    looked at the Simanim Tiqqun's.
    """
    if edition_title == "Koren Classic Tanakh":
        ketiv_qere = KOREN_KETIV_QERE_RULE
    elif edition_title == "Feldheim Simanim Tanakh":
        # Session 295e, 2026-12-18, for Ben's 296-8 A (doc/scan-pages.md, 5.7).
        ketiv_qere = (
            f"{SIMANIM_TANAKH_KETIV_QERE_RULE} OCR does not check a slot flagged kq: "
            "it reads letters only, and cannot tell the grey ketiv from the qere."
        )
    elif edition_title == "Feldheim Simanim Tiqqun":
        ketiv_qere = (
            "At a slot flagged kq, the box frames what the locator matched in the text "
            "column. Nobody has looked at what this edition has at a ketiv/qere."
        )
    else:
        raise ValueError(f"no word index for {edition_title!r}")
    return {
        "summary": (
            f"This file gives the place on each scanned page of the {edition_title} of "
            "every atom of MAM's text that the page index puts there, as MAM-basics' "
            "word locator found it, checked by OCR. It is not a transcription of the "
            "edition."
        ),
        "critical_rules": [
            (
                "A box is the word locator's alignment of the page's ink with MAM's "
                "atoms, unchecked by eye unless the verdict codes say otherwise. OCR, "
                "reading each line by itself, checks the boxes: where it found the atom "
                "elsewhere, with at least two of its letters, and half of them, exactly "
                "as MAM has them, the slot has the code ocr and the page's ocr_boxes give "
                "OCR's box. A box is doubtful where its slot has the code width, line, "
                "merged, ocr, verdict-wrong or verdict-doubt, or its page has the code "
                "cost: the word is on the slot's line or within two lines of it, or, "
                "where the slot has ocr, at OCR's box, and the box is only a hint, "
                "which no check takes as the word's place. Neither a doubtful box, nor "
                "OCR's box, nor an unplaced slot is a statement about the printed page."
            ),
            (
                "Boxes are in the stored JPEG's pixels, origin at the top left, after "
                "the image is turned clockwise by the page's rotation_clockwise. The "
                "scan's EXIF orientation is ignored."
            ),
            (
                "A slot is an atom of MAM's text, as the page index projects it, and its "
                "address is MAM's: the edition's word there can differ from MAM's atom, "
                "and at a ketiv/qere the slot is spelled as MAM's qere."
            ),
            ketiv_qere,
        ],
        "documentation": WORD_INDEX_DOCUMENTATION,
    }


def _narpas_grouping_rule(label: str) -> str:
    """The narpas rule, naming narrow-sense paseq as the product itself has it."""
    return (
        f"Narpas (narrow-sense paseq, {label}) forms no compound of any kind: only "
        "maqaf joins atoms into a chanted word. Within the Scripture stream, MAM "
        "encodes no whitespace before or after narpas; that absence expresses "
        "neither grouping nor a display-spacing preference. An edition chooses "
        "whether to display spacing before and/or after narpas, while an analytical "
        "consumer need not make a display-spacing decision."
    )


# MAM-parsed has the template מ:פסק; MAM-simple has the element lp-paseq instead.
MAM_PARSED_NARPAS_GROUPING_RULE = _narpas_grouping_rule("מ:פסק")
MAM_SIMPLE_NARPAS_GROUPING_RULE = _narpas_grouping_rule("lp-paseq")


def _ketiv_qere_rule(structure: str) -> str:
    """The ketiv/qere rule, naming the structure as the product itself has it.

    Ben's decision, 2026-10-16: an edition may show both ketiv and qere, as every
    edition MAM-basics makes except Phonetic MAM does, and one that shows an unpointed
    ketiv beside its pointed qere makes a legitimate editorial decision. So ketiv/qere
    is not among the choices the notice says to resolve.
    """
    return (
        f"{structure} is not a choice that must be resolved: an edition may show its "
        "ketiv and its qere together, separated by a space and kept distinguishable, "
        "as an unpointed ketiv beside its pointed qere is, or only one of them."
    )


# MAM-parsed has ketiv/qere templates; MAM-simple has the element kq instead.
MAM_PARSED_KETIV_QERE_RULE = _ketiv_qere_rule("A ketiv/qere template")
MAM_SIMPLE_KETIV_QERE_RULE = _ketiv_qere_rule("A kq element")

MAM_PARSED_WHITESPACE_TEMPLATE_RULE = (
    "A whitespace template can be the only separator between adjacent Scripture "
    "strings: for example, מ:ששש and ססס can have no literal whitespace at that "
    "boundary. Do not drop the template or collect a descriptive parameter as "
    "Scripture. A plain-text projection that does not preserve layout must supply "
    "a separator; a layout-preserving renderer must implement the documented space "
    "or break. This rule does not apply to narpas, whose missing literal whitespace "
    "prescribes no display spacing."
)


def _gray_maqaf_rule(label: str, what: str) -> str:
    """The gray-maqaf sentences, naming the gray maqaf as the product itself has it.

    Ben's position, 2026-10-20, as relayed to this change: a consumer is free to read MAM's
    gray maqaf as a space, as an ordinary maqaf or as some other kind of maqaf, such as a
    visibly gray one, and is free to drop it and join the atoms on either side of it only at
    its peril, since that is very unlikely to be what anyone wants.  So the sentences permit
    the readings and warn about the drop without forbidding it.
    """
    return (
        f"MAM's gray maqaf ({label}) {what}, and no whitespace stands on either side of "
        "it. A consumer may read it as a maqaf, as a space or as a distinct kind of maqaf, "
        "such as a gray one; a consumer that drops it runs the atoms on either side of it "
        "together into one atom, which is very unlikely to be what it wants."
    )


# MAM-parsed has the template מ:מקף אפור; MAM-simple has the element implicit-maqaf instead.
MAM_PARSED_GRAY_MAQAF_RULE = _gray_maqaf_rule(
    "מ:מקף אפור", "is a template with no parameters"
)
MAM_SIMPLE_GRAY_MAQAF_SENTENCES = _gray_maqaf_rule("implicit-maqaf", "also has no text")


def mam_parsed_notice() -> dict[str, object]:
    """Return the notice for a MAM-parsed-plus payload."""
    return {
        "summary": (
            "This is a structured dataset, not ready-to-display Scripture; interpret "
            "each structure by its documented role and choose a projection wherever "
            "the payload presents alternatives."
        ),
        "critical_rules": [
            (
                "Use a closed, role-aware template dispatch: recurse only through "
                "documented Scripture-bearing fields, and fail on an unknown template "
                "instead of guessing from its parameters or skipping it."
            ),
            (
                "Choose one documented branch of each choice-bearing structure, "
                "including dual cantillation, qamats, and poetic stress-helper "
                "alternatives where present; do not concatenate the branches."
            ),
            MAM_PARSED_KETIV_QERE_RULE,
            (
                "A special-letter template's interrupted spelling and uninterrupted "
                "atom-form are two representations of one atom-form; select one text "
                "representation rather than collecting both."
            ),
            (
                "Reassemble text fragments before identifying atoms or chanted words; "
                "array, template, and element boundaries are not segmentation "
                "boundaries."
            ),
            MAM_PARSED_NARPAS_GROUPING_RULE,
            MAM_PARSED_WHITESPACE_TEMPLATE_RULE,
            MAM_PARSED_GRAY_MAQAF_RULE,
            (
                "For literal search, byte comparison, or MAM-compatible output, "
                "preserve MAM mark order or transform both sides deliberately; "
                "Unicode-normalized text can look identical while comparing "
                "differently."
            ),
        ],
        "documentation": MAM_PARSED_PLUS_DOCUMENTATION,
    }


def mam_simple_notice() -> dict[str, object]:
    """Return the notice shared by every MAM-simple JSON file."""
    return {
        "summary": (
            "This is an extract of MAM, not a complete representation of the "
            "source; consume its documented roles and retained alternatives "
            "explicitly."
        ),
        "critical_rules": [
            (
                "If a requested BHS or Sefaria book-group file is absent, read the MAM "
                "file for that book group and confirm that its "
                "versification-tradition value names the requested tradition."
            ),
            (
                "Use a closed, role-aware element dispatch and fail on an unknown "
                "element; choose one branch where alternatives remain, including "
                "cant-all-three, and do not concatenate note branches or repeated "
                "endings. MAM-simple has already resolved or removed some MAM-parsed "
                "choices, so absence here does not establish absence there."
            ),
            MAM_SIMPLE_KETIV_QERE_RULE,
            (
                "The children of slh-word spell one atom-form and slhw-desc-0 repeats "
                "that atom-form without letter formatting; do not collect both as "
                "running text."
            ),
            (
                "Reassemble fragments before identifying atoms or chanted words; "
                "structural boundaries do not define units of cantillation. An "
                "lp-legarmeih node represents a mark that belongs with the preceding "
                "atom. Narrow-sense paseq (lp-paseq) is not part of the preceding atom."
            ),
            MAM_SIMPLE_NARPAS_GROUPING_RULE,
            (
                "An element with no text can still matter. spi-invnun stands for the "
                "inverted nun, followed by a space when its class is "
                "including-trailing-space. Within a verse, shirah-space and the "
                "parashah markers spi-samekh2, spi-samekh3, spi-pe2 and spi-pe3 can be "
                "the only separator between adjacent Scripture strings, with no literal "
                "whitespace at that boundary. Do not drop such an element. A plain-text "
                "projection that does not preserve layout must supply the inverted nun "
                "and each such separator; a layout-preserving renderer must implement "
                "the documented space or break. " + MAM_SIMPLE_GRAY_MAQAF_SENTENCES
            ),
            (
                "For a break between verses, the parashah marker and the adjacent "
                "starts-with-sampe and ends-with-sampe fields describe one break, "
                "not three."
            ),
            (
                "For literal search, byte comparison, or MAM-compatible output, "
                "preserve MAM mark order or transform both sides deliberately; "
                "Unicode-normalized text can look identical while comparing "
                "differently."
            ),
        ],
        "documentation": MAM_SIMPLE_DOCUMENTATION,
    }


def codex_index_notice(documentation: str) -> dict[str, object]:
    """Return the notice for one of the four public manuscript entry indexes."""
    if documentation not in {
        LENINGRAD_INDEX_DOCUMENTATION,
        ALEPPO_INDEX_DOCUMENTATION,
        CAMBRIDGE_INDEX_DOCUMENTATION,
        EVR_INDEX_DOCUMENTATION,
    }:
        raise ValueError(f"unknown codex-index documentation URL: {documentation!r}")
    return {
        "summary": (
            "This file is a locator index, not a manuscript transcription or a Bible "
            "edition."
        ),
        "critical_rules": [
            (
                "Text ranges and text cues locate content on photographed pages; they "
                "must not be cited as a diplomatic transcription of the manuscript."
            ),
            (
                "Gaps and mid-verse boundaries are meaningful locator evidence; do not "
                "round them to whole verses or fill them from another edition."
            ),
            (
                "Line-break and page-geometry annotations are separate supporting data; "
                "do not infer either from this entry index."
            ),
        ],
        "documentation": documentation,
    }
