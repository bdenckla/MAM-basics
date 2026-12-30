"""Extraction of explicit-xataf words from נוסח template arguments."""

import re
import unicodedata

from mb_cmn import hebrew_points as hpo
from mb_cmn import hebrew_punctuation as hpu
from mb_cmn import kq_special_templates as kqst
from mb_cmn import template_names as tmpln
from mb_cmn import ws_tmpl2 as wtp

XATAF_VOWELS = (hpo.XSEGOL, hpo.XPATAX, hpo.XQAMATS)
XATAF_XIRIQ = hpo.SHEVA + hpo.XIRIQ  # sheva+xiriq sequence (no single Unicode char)

_HEB_WORD_CHARS = (
    rf"[{hpo.RECC_HEBR}\u05be \u05f4]"  # Hebrew + maqaf + space + gershayim
)

# Pattern 1: sigla=word (annotation) — with optional angle brackets and space after =
# ? and ! bind tightly to individual sigla (e.g. ל,ק3?=word means ק3 is uncertain)
_SIGLA_WORD_RE = re.compile(
    r"([^\s=]+)"  # capture 1: sigil(s), may include ? or ! suffixes
    r"="  # equals sign separating sigla from word
    r"\s*"  # optional space after =
    r"<?"  # optional opening angle bracket
    r"(" + _HEB_WORD_CHARS + r"+)"  # capture 2: the word
    r">?"  # optional closing angle bracket
    r"\s*[(<]"  # space then '(' or '<' for annotation/question
)

# Pattern 2: bare word (annotation) — no sigla= prefix, word at start of string
_BARE_WORD_RE = re.compile(
    r"^"
    r"<?"  # optional opening angle bracket
    r"(" + _HEB_WORD_CHARS + r"+)"  # capture group for the word
    r">?"  # optional closing angle bracket
    r"\s*[(<]"  # space then '(' or '<' for annotation/question
)

# Pattern 3: sigla=plus form (packed form) — plus notation writes one letter twice,
# joined by '+', each copy with some of that letter's marks; the packed form after it,
# in parentheses, writes the letter once with all of them, and is the word returned.
_HEB_ATOM_CHARS = rf"[{hpo.RECC_HEBR}]"  # Hebrew, maqaf, CGJ and varika; no space
_SIGLA_PLUS_FORM_RE = re.compile(
    r"([^\s=]+)"  # capture 1: sigil(s), as in pattern 1
    r"="  # equals sign separating sigla from the plus form
    r"(" + _HEB_ATOM_CHARS + r"+\+" + _HEB_ATOM_CHARS + r"+)"  # capture 2: plus form
    r" \("  # space then '(' before the packed form
    r"(" + _HEB_ATOM_CHARS + r"+)"  # capture 3: the packed form
    r"\)"  # and its closing parenthesis
)


def flatten_arg1_strings(arg1):
    """Extract all plain strings from arg[1], which may be a list of
    strings and template dicts (e.g. {"tmpl_name": "ש"} separators).
    Adjacent strings are joined to handle angle brackets split across elements.

    A template is left out of the strings, but it must be one join_arg1_strings
    classifies, so an unknown one raises here; until 2026-10-21 any template,
    known or not, was passed over.
    """
    if isinstance(arg1, str):
        return [arg1]
    if not isinstance(arg1, list):
        raise TypeError(f"unclassified MAM note-body node: {type(arg1).__name__}")
    out = []
    for item in arg1:
        if isinstance(item, str):
            out.append(item)
        else:
            join_arg1_strings(item)
    return out


def join_arg1_strings(arg1, *, doc_part_break=""):
    """Join the visible note text.  Each doc-part separator, the template ש, becomes
    doc_part_break: by default nothing, which collapses the note across its doc-parts.
    """
    if isinstance(arg1, str):
        return arg1
    if isinstance(arg1, list):
        return "".join(
            join_arg1_strings(item, doc_part_break=doc_part_break) for item in arg1
        )
    if not isinstance(arg1, dict) or not wtp.is_template(arg1):
        raise TypeError(f"unclassified MAM note-body node: {type(arg1).__name__}")

    tmpln.validate_current_plus_template(arg1)
    tmpl_name = wtp.template_name(arg1)
    if tmpl_name == "ש":
        return doc_part_break
    if tmpl_name in {
        "מודגש",
        tmpln.QUOTED_SIGIL,
        tmpln.ATTENTION_LETTER,
        "מ:אות-ג",
        "מ:אות-ק",
        "מ:אות תלויה",
        tmpln.SLH_WORD,
    }:
        return join_arg1_strings(
            wtp.template_param_val(arg1, "1"), doc_part_break=doc_part_break
        )
    if tmpl_name in {"מ:קישור בהערה", "מ:קישור פנימי בהערה"}:
        return join_arg1_strings(
            wtp.template_param_val(arg1, "2"), doc_part_break=doc_part_break
        )
    if tmpl_name == tmpln.FONT_COLOR:
        # Parameter 1 names the color; parameter 2 is the note's colored text.
        return join_arg1_strings(
            wtp.template_param_val(arg1, "2"), doc_part_break=doc_part_break
        )
    if tmpl_name in {"מ:לגרמיה-2", "מ:פסק"}:
        return hpu.PASOLEG
    raise ValueError(f"unclassified MAM note-body template: {tmpl_name!r}")


def _has_xataf(word):
    """Return whether the word contains any ḥataf vowel (including ḥataf ḥiriq)."""
    return any(hv in word for hv in XATAF_VOWELS) or XATAF_XIRIQ in word


_MATCH_KINDS = {
    _SIGLA_WORD_RE: "sigla=word",
    _BARE_WORD_RE: "bare-word",
    _SIGLA_PLUS_FORM_RE: "sigla=plus-form",
}

# The patterns in the order tried, each with the group holding its word.
_PATTERN_WORD_GROUPS = (
    (_SIGLA_WORD_RE, 2),
    (_BARE_WORD_RE, 1),
    (_SIGLA_PLUS_FORM_RE, 3),
)


def _sigla_detail(match):
    """Build sigla_detail dict from a _SIGLA_WORD_RE or _SIGLA_PLUS_FORM_RE match."""
    sigil = match.group(1)
    return {"sigla": sigil}


def _letters(form):
    return "".join(ch for ch in form if unicodedata.category(ch) != "Mn")


def _check_plus_form(match):
    """Raise unless the plus form folds into the packed form: the letters on the two
    sides of '+' are one letter, which the packed form writes once among the same
    letters."""
    plus_form, packed = match.group(2), match.group(3)
    before, after = (_letters(part) for part in plus_form.split("+"))
    if before[-1:] != after[:1] or before + after[1:] != _letters(packed):
        raise ValueError(
            f"plus form {plus_form!r} does not fold into its packed form {packed!r}"
        )


def _xataf_match(s, kind_suffix=""):
    """The first pattern match in s whose word has a ḥataf, as extract_xataf_word
    returns it, or None."""
    for regex, word_group in _PATTERN_WORD_GROUPS:
        for match in regex.finditer(s):
            if regex is _SIGLA_PLUS_FORM_RE:
                _check_plus_form(match)
            word = match.group(word_group).strip()
            if _has_xataf(word):
                detail = _sigla_detail(match) if regex is not _BARE_WORD_RE else None
                return word, _MATCH_KINDS[regex] + kind_suffix, detail
    return None


def extract_xataf_word(arg1):
    """Extract the explicit-xataf word from arg[1] of a נוסח template.

    Returns (word, match_kind, sigla_detail) if found,
    or (None, None, None) if extraction fails.
    sigla_detail is a dict with "sigil" and "operator" for sigla matches, else None.
    """
    # Try each individual string first
    for s in flatten_arg1_strings(arg1):
        if found := _xataf_match(s):
            return found
    # Try the joined string (handles angle brackets split across elements)
    if found := _xataf_match(join_arg1_strings(arg1), "+joined"):
        return found
    return None, None, None


def classify_failure(arg1):
    """Return a short reason why extraction failed."""
    joined = join_arg1_strings(arg1)
    if "חטף" not in joined:
        return "no ḥataf in alternative reading"
    return "non-standard format (inline reference or other)"


_STRESS_VARIANT_TMPL_NAMES = ("מ:דחי", "מ:צינור")
_SLH_TMPL_NAMES = (tmpln.SLH_WORD, "מ:אות-ג", "מ:אות-ק", "מ:אות תלויה")
# Templates where arg 1 is the target/primary text (return it, ignore annotation args)
_RETURN_ARG1_TMPL_NAMES = _SLH_TMPL_NAMES + (
    tmpln.SILLUQ_BEFORE_METEG,
    tmpln.SCRDFF_TAR,
    "מ:נו״ן הפוכה",
    "מ:קו״כ-אם-2",
)
# Templates where arg 2 is the primary word
_RETURN_ARG2_TMPL_NAMES = ("קרי ולא כתיב",)
# The template כתיב ולא קרי holds a ketiv that is not read: parameter 1 has it in
# parentheses, parameter 2 without them, and parameter 3, where present, is the mark
# that MAM has after that ketiv.  This projection gives parameter 2 followed by
# parameter 3, so that the unread ketiv keeps the maqaf after it and stays apart from
# the next atom.  Ben chose this on 2026-11-12, fixing the defect recorded under C1 in
# that day's entry of doc/blind-dive-into-template-params-update.md; until then
# parameter 3 was left out, and 2 Kings 5:18's note target ran its unread ketiv into
# the next atom.  That day MAM-parsed-plus had a parameter 3 at two calls, 2 Samuel
# 13:33 and 2 Kings 5:18, each a maqaf alone; any other value raises until it is
# classified here.
_KETIV_WITHOUT_QERE = {short: name for name, short in tmpln.LATIN_SHORTS.items()}[
    "kq-k-velo-q"
]
_KETIV_WITHOUT_QERE_PARAM3_VALUES = ([hpu.MAQ],)
# Templates that contribute no Hebrew text (structural marks).  MAM has whitespace after
# every legarmeh, and the three chapter tags never stand between two atoms.
_ZERO_CONTENT_TMPL_NAMES = (
    "מ:לגרמיה-2",
    tmpln.NO_PAR_AT_STA_OF_CHAP21,
    tmpln.NO_PAR_AT_STA_OF_CHAP03,
    tmpln.NO_PAR_AT_STA_OF_WEEKLY,
)
# Templates that stand between two atoms with no whitespace on either side, so each
# contributes a space, as the whitespace templates do: nothing would run the two atoms
# together, as it did until 2026-10-21 (Psalms 106:1's הַ֥לְﬞלוּ and יָ֨הּ came out as one
# atom).  MAM's gray maqaf is read here as a space, as near-Aleppo reads it; the
# narrow-sense paseq's glyph is left out, as before, but not the boundary it marks.
_SEPARATOR_TMPL_NAMES = ("מ:מקף אפור", "מ:פסק", "ר4")


def flatten_text(wtel):
    """Flatten a wikitext element to a plain string, for arg[0] extraction.

    For כו״ק (kethiv-qere) templates, returns only the qere (last arg),
    since the kethiv is unpointed and irrelevant to the varika word.

    For מ:דחי and מ:צינור (stress-variant) templates, returns only the
    first arg, since the second arg is the same word with different stress.

    For כתיב ולא קרי, returns the ketiv that is not read, without its parentheses,
    from parameter 2, followed by parameter 3 where the template has one: the maqaf
    that MAM has after that ketiv.  _ketiv_without_qere_text validates the call.

    A whitespace template or one of _SEPARATOR_TMPL_NAMES returns a space.
    """
    if isinstance(wtel, str):
        return wtel
    if isinstance(wtel, list):
        return "".join(flatten_text(x) for x in wtel)
    if isinstance(wtel, dict) and wtp.is_template(wtel):
        tmpln.validate_current_plus_template(wtel)
        tmpl_name = wtp.template_name(wtel)
        if kqst.is_special_kq_template_name(tmpl_name):
            assert kqst.is_unified_special_kq_template_name(tmpl_name), tmpl_name
            _validate_special_kq_if_needed(wtel)
            return flatten_text(wtp.template_element(wtel, 2))
        if wtp.is_template_with_name_in(wtel, tmpln.STD_KQ_TMPL_NAMES):
            return flatten_text(wtp.template_element(wtel, 2))
        if wtp.is_template_with_name_in(wtel, _STRESS_VARIANT_TMPL_NAMES):
            return flatten_text(wtp.template_element(wtel, 1))
        if wtp.is_template_with_name_in(wtel, _RETURN_ARG1_TMPL_NAMES):
            return flatten_text(wtp.template_element(wtel, 1))
        if wtp.is_template_with_name_in(wtel, _RETURN_ARG2_TMPL_NAMES):
            return flatten_text(wtp.template_element(wtel, 2))
        if wtp.is_template_with_name(wtel, _KETIV_WITHOUT_QERE):
            return _ketiv_without_qere_text(wtel)
        if wtp.is_template_with_name(wtel, "מ:קמץ"):
            return flatten_text(wtp.template_param_val(wtel, "ד"))
        if wtp.is_template_with_name_in(wtel, tmpln.WHITESPACE_TMPL_NAMES):
            return " "
        if wtp.is_template_with_name_in(wtel, _SEPARATOR_TMPL_NAMES):
            return " "
        if wtp.is_template_with_name_in(wtel, _ZERO_CONTENT_TMPL_NAMES):
            return ""
        raise ValueError(f"Unexpected template in flatten_text: {wtel}")
    raise TypeError(f"Unexpected node in flatten_text: {type(wtel).__name__}")


def _ketiv_without_qere_text(tmpl):
    """Return a כתיב ולא קרי's parameter 2, followed by its parameter 3 if it has one.

    Raises unless the call has parameters 1 and 2 and no other but 3, and unless its
    parameter 3 is one of _KETIV_WITHOUT_QERE_PARAM3_VALUES.  Parameter 1, which
    has the same ketiv in parentheses, is not read.
    """
    keys = set(wtp.template_param_keys(tmpl))
    if not {"1", "2"} <= keys <= {"1", "2", "3"}:
        raise ValueError(f"unexpected {_KETIV_WITHOUT_QERE} parameters: {tmpl!r}")
    ketiv = flatten_text(wtp.template_param_val(tmpl, "2"))
    if "3" not in keys:
        return ketiv
    after = wtp.template_param_val(tmpl, "3")
    if after not in _KETIV_WITHOUT_QERE_PARAM3_VALUES:
        raise ValueError(f"unexpected {_KETIV_WITHOUT_QERE} parameter 3: {tmpl!r}")
    return ketiv + flatten_text(after)


def _validate_special_kq_if_needed(tmpl):
    tmpl_name = wtp.template_name(tmpl)
    if not kqst.is_special_kq_template_name(tmpl_name):
        return
    sug_text = None
    if "סוג" in wtp.template_param_keys(tmpl):
        sug_val = wtp.template_param_val(tmpl, "סוג")
        assert len(sug_val) == 1 and isinstance(sug_val[0], str), sug_val
        sug_text = sug_val[0]
    kqst.canonical_special_kq_type_from_name_and_sug(tmpl_name, sug_text)


def has_varika(wtel):
    """Return whether the wikitext element contains varika."""
    return hpo.VARIKA in flatten_text(wtel)


def find_docnote_tmpls(wt_seq):
    """Find every topmost נוסח call in all recognized dataset branches.

    Documentation-note discovery is a whole-dataset inventory, so every
    parameter of every recognized non-note template is deliberately searched.
    Every encountered template is validated before discovery or recursion.
    A new template raises until its fields have been classified.
    """
    results = []
    for wtel in wt_seq:
        if isinstance(wtel, dict):
            params = tmpln.validate_current_plus_template(wtel)
            if wtp.is_doc_template(wtel):
                results.append(wtel)
            else:
                for _param_name, arg in params.items():
                    results.extend(find_docnote_tmpls([arg]))
        elif isinstance(wtel, list):
            results.extend(find_docnote_tmpls(wtel))
        elif not isinstance(wtel, str):
            raise TypeError(
                f"Unexpected node in plus documentation-note inventory: {type(wtel).__name__}"
            )
    return results
