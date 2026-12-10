"""The near-Aleppo consumer notice shared by dataset headers and documentation.

The notice summarizes common pitfalls in template roles, projections, spacing and mark
order. set_in_header checks that MAM-parsed-plus's notice is still _MAM_NOTICE, the
copy that NOTICE was adapted from, before replacing it, so that a change to MAM's
consumer rules is carried into NOTICE deliberately rather than disappearing.
The documentation renders the same NOTICE object used in every book header.
"""

import copy

from near_aleppo.phase2_templates import MARKS_WITHOUT_LETTER
from near_aleppo.phase2_templates import MARKS_WITHOUT_LETTER_OR_SPACE
from near_aleppo.phase2_templates import POINTED_KETIV_PARAMETER
from near_aleppo.phase2_templates import SPACE_WITHOUT_MARKS
from near_aleppo.phase6_mam_targets import MAM_TARGET_PARAMETER

# MAM-parsed-plus's notice, the same in all 24 books: the notice that NOTICE was last
# adapted from, on 2026-10-16, when ketiv/qere left the choices the notice says to
# resolve and gained a rule of its own, by Ben's decision that day. On 2026-10-20 MAM's
# notice gained a rule on its gray maqaf, מ:מקף אפור, which NOTICE leaves out: near-Aleppo
# has a space wherever MAM has a gray maqaf (doc_choices, "The gray maqaf"), so the
# template is left only in the copies of MAM's target, all 23 of them, which NOTICE
# already says are not Scripture. The copy before,
# made by script on 2026-10-05, followed all 24 input notices in qualifying poetic
# stress-helper alternatives and omitting the redundant parser-boundary rule.
_MAM_NOTICE = {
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
        (
            "A ketiv/qere template is not a choice that must be resolved: an edition "
            "may show its ketiv and its qere together, separated by a space and kept "
            "distinguishable, as an unpointed ketiv beside its pointed qere is, or only "
            "one of them."
        ),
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
        (
            "Narpas (narrow-sense paseq, מ:פסק) forms no compound of any kind: only "
            "maqaf joins atoms into a chanted word. Within the Scripture stream, MAM "
            "encodes no whitespace before or after narpas; that absence expresses "
            "neither grouping nor a display-spacing preference. An edition chooses "
            "whether to display spacing before and/or after narpas, while an "
            "analytical consumer need not make a display-spacing decision."
        ),
        (
            "A whitespace template can be the only separator between adjacent "
            "Scripture strings: for example, מ:ששש and ססס can have no literal "
            "whitespace at that boundary. Do not drop the template or collect a "
            "descriptive parameter as Scripture. A plain-text projection that does "
            "not preserve layout must supply a separator; a layout-preserving "
            "renderer must implement the documented space or break. This rule does "
            "not apply to narpas, whose missing literal whitespace prescribes no "
            "display spacing."
        ),
        (
            "MAM's gray maqaf (מ:מקף אפור) is a template with no parameters, and no "
            "whitespace stands on either side of it. A consumer may read it as a maqaf, "
            "as a space or as a distinct kind of maqaf, such as a gray one; a consumer "
            "that drops it runs the atoms on either side of it together into one atom, "
            "which is very unlikely to be what it wants."
        ),
        (
            "For literal search, byte comparison, or MAM-compatible output, preserve "
            "MAM mark order or transform both sides deliberately; Unicode-normalized "
            "text can look identical while comparing differently."
        ),
    ],
    "documentation": "https://bdenckla.github.io/MAM-basics/MAM-parsed/plus/html/mpplus.html#consumer-notice",
}

NOTICE = {
    "summary": (
        "The near-Aleppo dataset is similar to MAM-parsed-plus. The Hebrew of "
        "near-Aleppo is nearer to the Aleppo Codex's body text than the Hebrew "
        "of MAM-parsed-plus. Like MAM-parsed-plus, it is a "
        "structured dataset, not ready-to-display Scripture; interpret each "
        "structure by its documented role and choose a projection wherever the "
        "payload presents alternatives."
    ),
    "critical_rules": [
        (
            "Use aleppo_availability in the book header to locate surviving "
            "Aleppo Codex text. Text marked missing cannot be read from the "
            "surviving codex."
        ),
        (
            "Use a closed, role-aware template dispatch: recurse only through "
            "documented Scripture-bearing fields, and fail on an unknown template "
            "instead of guessing from its parameters or skipping it. Near-Aleppo "
            f"adds note templates, {MARKS_WITHOUT_LETTER}, "
            f"{MARKS_WITHOUT_LETTER_OR_SPACE}, and {SPACE_WITHOUT_MARKS}; follow their "
            "documented roles."
        ),
        (
            "Do not collect MAM's preserved targets, note clauses or flags "
            "as Scripture. The stored pointed ketiv, "
            f"{POINTED_KETIV_PARAMETER}, is a Scripture alternative."
        ),
        (
            "GA and GV artificial carriers are not ketiv consonants. Both carrier "
            "template names have only parameter 1 and accept GA and GV payloads. Medial "
            "GA/GV orphans without adjacent literal separators use the no-space "
            "name; leading orphans and explicit separators retain their representations. "
            "The no-space "
            f"template {MARKS_WITHOUT_LETTER_OR_SPACE} accepts "
            "DALET + DAGESH + TSERE with exactly MAHAPAKH, MUNAH or ETNAHTA (GD). "
            "With MAHAPAKH, GD immediately follows the final nun at Isaiah 54:16 "
            "and accommodates that nun's marks. With MUNAH at Ezekiel 14:14 and "
            "14:20, or ETNAHTA at 28:3, GD follows nun and carries all marks of the "
            "qere yod absent from the ketiv; nun retains only its qere ḥiriq. "
            "These dalet carriers add no consonant or space. GA and GV "
            "still forbid dagesh. Never collect any artificial carrier as a ketiv "
            "consonant or insert a separator at a carrier-template boundary. "
            "The mixed alef/vav payload in the original template requires "
            "ALEF + SHEVA, ALEF + QAMATS, ALEF + TIPEHA, then VAV + HOLAM "
            "at 2 Kings 19:31; the final vav retains the ḥolam-male carrier meaning. "
            "The no-space qere-without-ketiv body payload is exactly "
            "ALEF + TSERE + MERKHA, with no dagesh, at 2 Samuel 18:20. "
            f"The parameterless {SPACE_WITHOUT_MARKS} records horizontal space "
            "without marks. Each qere-without-ketiv body template immediately "
            "precedes the unchanged קרי ולא כתיב call in the same sequence; "
            "the body template and qere call describe the same site. A body "
            "projection uses the first template; a reading projection uses the qere."
        ),
        (
            "Choose one documented branch of each choice-bearing structure; do not "
            "concatenate the branches. Near-Aleppo has evaluated away MAM's "
            "templates for dual cantillation, qamats, and poetic stress-helper "
            "alternatives, so the branches left in near-Aleppo's text are those "
            "of the special-letter words it keeps. A copy of MAM's target in "
            f"{MAM_TARGET_PARAMETER} keeps all of MAM's alternatives."
        ),
        (
            "A ketiv/qere template, with its pointed ketiv in "
            f"{POINTED_KETIV_PARAMETER} where it has one, is not a choice that must "
            "be resolved: an edition may show its ketiv and its qere together, "
            "separated by a space and kept distinguishable, or only one of them."
        ),
        (
            "A special-letter template's interrupted spelling and uninterrupted "
            "word-form are two representations of one word-form; select one text "
            "representation rather than collecting both."
        ),
        (
            "Reassemble text fragments before identifying words or maqaf compounds; "
            "array, template, and element boundaries are not segmentation "
            "boundaries."
        ),
        (
            "A whitespace template can be the only separator between adjacent "
            "Scripture strings: for example, מ:ששש and ססס can have no literal "
            "whitespace at that boundary. Do not drop the template or collect a "
            "descriptive parameter as Scripture. A plain-text projection that does "
            "not preserve layout must supply a separator; a layout-preserving "
            "renderer must implement the documented space or break."
        ),
        (
            "Outside note bodies, flag values, and the copies of MAM's target, which "
            "quote MAM, near-Aleppo writes U+05C0 HEBREW PUNCTUATION PASEQ for both "
            "narrow-sense paseq and legarmeh, erasing the distinction present in MAM. "
            "Near-Aleppo writes U+05C0 directly after its word and followed by a "
            "space or a whitespace template. U+05C0 forms no compound: only maqaf "
            "joins words into a chanted word. This describes the JSON; the example "
            "HTML edition adds a thin space before U+05C0 for display."
        ),
        (
            "Outside note bodies, flag values, and the copies of MAM's target, which "
            "quote MAM, near-Aleppo has no HEBREW POINT QAMATS QATAN, the codex "
            "having no separate sign for the qamats qatan, so its HEBREW POINT "
            "QAMATS is an ambiguous qamats, not a qamats gadol."
        ),
        (
            "For literal search, byte comparison, or MAM-compatible output, "
            "preserve MAM mark order or transform both sides deliberately; "
            "Unicode-normalized text can look identical while comparing "
            "differently. Near-Aleppo runs no normalization over MAM's strings, and "
            "keeps MAM's mark order and its COMBINING GRAPHEME JOINERs outside "
            "the added inferred-pointing parameters, which preserve their frozen "
            "source-owned output order."
        ),
    ],
    "documentation": "https://bdenckla.github.io/MAM-basics/near-aleppo/reading-json.html#consumer-notice",
}


def set_in_header(header, label):
    """Replace MAM-parsed-plus's notice in ``header`` by NOTICE, in place.

    ``label`` names the book file in the error raised when MAM's notice is not
    _MAM_NOTICE, the one NOTICE was adapted from.
    """
    if header["consumer_notice"] != _MAM_NOTICE:
        raise AssertionError(
            f"{label}: MAM-parsed-plus's consumer notice differs from _MAM_NOTICE in "
            "consumer_notice.py; carry the change into NOTICE, then update the copy"
        )
    header["consumer_notice"] = copy.deepcopy(NOTICE)
