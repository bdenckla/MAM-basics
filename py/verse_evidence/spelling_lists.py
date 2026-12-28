"""A check of what two chapters of MAM's Introduction say of the Leningrad Codex's spelling.

Chapters 3 and 4 have lists of words whose spelling in the Leningrad Codex is unusual or in
doubt.  An item gives MAM's spelling, with an asterisk after it, and mostly a second one.  A
siglum such as ל= at one of them says that the codex has that spelling.  For each item that
gives the codex a spelling without doubt, this compares the letters with

1. the UXLC, a transcription of the codex, at the item's verse;
2. MAM's doc-note on the word, if it says without doubt what spelling the codex has;
3. any item on the same word in the chapter's other list.

It reports the items that differ from any of them, and those that it cannot read, such as one
whose link leads to no verse.  It changes nothing.  Where they differ, one of them is wrong,
and only the codex shows which.

It sees only these lists, only what they say of the Leningrad Codex, and only letters: not
points or accents, nor whether two atoms are one.

Ben approved this check on 2026-12-28, after a suggestion to MAM's editor had put ל= beside a
word that the codex does not have.
"""

import dataclasses
import re

from mb_cmn import hebrew_letters
from mb_cmn import hebrew_punctuation as hpu
from verse_evidence import doc_notes, named_verses, uxlc_verse

# The headings of the lists, by the slug of their page in in/mam-ws-intro/.
_LISTS = {
    "ch3": ('האותיות החריגות בתורה בכתי"ל', "סיכום התוצאות"),
    "ch4": (
        'האותיות החריגות בנביאים וכתובים בכתי"ל',
        "ספקות והכרעות קשות בקביעת נוסח האותיות והתיבות",
    ),
}
PAGES = tuple(_LISTS)

_HEADING_RE = re.compile(r"(?P<level>=+)(?P<title>.*?)(?P=level)\s*")
_FOOTNOTE = "{{הערה|"
_BRACES_RE = re.compile(r"\{\{|\}\}")
_BOLD_OR_COLOR_RE = re.compile("'''|</?span[^<>]*>")
_LARGE_LETTER_RE = re.compile(r"\{\{מ:אות-ג\|([^{}|]*)\}\}")
_LINK_RE = re.compile(r"\[\[(?P<target>[^\[\]|]*)(?:\|[^\[\]]*)?\]\]")
_REMARK_RE = re.compile(r"\([^()]*\)")
# A spelling in brackets, of which the first may be missing: with its sigla before it or after
# it, with MAM's asterisk, and with ? for a doubt or ! where the codex's Masorah differs.
_SPELLING_RE = re.compile(
    r"(?:(?P<before>[^\s\[\]/=]+)=)?"
    r"(?:\[(?P<whole>[^\[\]]*)\]|(?<==)(?P<unopened>[^\s\[\]/=]+)\])"
    r"(?P<mams>\*?)(?:=(?P<after>[^\s\[\]/=!?]+))?(?P<signs>[!?]*)"
)
_WORDS = (
    "[\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW LETTER TAV}\N{COMBINING GRAPHEME JOINER} ]+"
)
# What the brackets hold: a word with no ketiv/qere, or either way to give one that has it.
_KETIV_RES = tuple(
    map(
        re.compile,
        (
            f"(?!.*(?:כתיב|קרי))(?P<ketiv>{_WORDS})",
            f"(?P<ketiv>{_WORDS}) כתיב, {_WORDS} קרי",
            f"כתיב[=:](?P<ketiv>{_WORDS}), (?:קרי[=:]{_WORDS}|אין קרי)",
        ),
    )
)
# The codex's siglum among others, but not where it stands for the codex's qere.
_CODEX_RE = re.compile(r"(?:^|,)ל(?:-כתיב)?(?P<signs>[!?]*)(?=,|$)")
# A doc-part that says which sources have MAM's word, or what other word some have.
_SIGLA = r"(?:[^\s=<(\[]|\([^()]*\)|\[[^\[\]]*\])+"
_DOC_PART_RE = re.compile(
    rf"(?:כתיב=)?(?:=(?P<with_mam>{_SIGLA})|(?P<without>{_SIGLA})=<?(?P<words>[^(<>;]*))"
)
_ATOM_BREAK_RE = re.compile(rf"[\s{hpu.MAQ}{hpu.PASOLEG}{hpu.SOPA}]+")


@dataclasses.dataclass(frozen=True)
class _Item:
    """An item of a list: the number of its line in the page, its list's heading, its verse,
    and the letters of its spellings: all, MAM's, and those that it gives the codex without
    doubt.  And whether it gives the codex one in doubt."""

    number: int
    heading: str
    bcvt: tuple
    spellings: tuple[str, ...]
    mams: tuple[str, ...]
    of_codex: tuple[str, ...]
    in_doubt: bool


class _Unreadable(ValueError):
    """An item that this check cannot read, and why."""


def report(slug, wikitext):
    """The lines of the report on one of the PAGES: how many items its lists have, and then
    each item that differs or cannot be read."""
    items, troubles = [], []
    for heading in _LISTS[slug]:
        lines = _lines_under(heading, wikitext)
        if not lines:
            troubles.append((0, f"It has no list under the heading {heading}."))
        for number, line in lines:
            try:
                item = _item(number, heading, line)
            except _Unreadable as why:
                troubles.append((number, f"Line {number} cannot be read: {why}."))
            else:
                items += [item] if item else []
    with_codex = [item for item in items if item.of_codex]
    noted = 0
    for item in with_codex:
        by_notes = _by_doc_notes(item)
        noted += bool(by_notes)
        if differences := _differences(item, by_notes, with_codex):
            trouble = (
                f"Line {item.number}, {named_verses.as_english(item.bcvt)}, gives the codex"
                f" {_and(item.of_codex)}, but {'; '.join(differences)}."
            )
            troubles.append((item.number, trouble))
    doubted = sum(item.in_doubt and not item.of_codex for item in items)
    return [
        f"The Leningrad Codex's spelling in the lists of {slug}: {len(items)} items, of"
        f" which {len(with_codex)} give the codex a spelling and {doubted} more give it one"
        f" in doubt.  For {noted}, MAM's doc-notes give it one too."
        f"  To look into: {len(troubles) or 'none'}.",
        *(f"  {trouble}" for _number, trouble in sorted(troubles)),
    ]


def _lines_under(heading, wikitext):
    """The number and the text of each line of a page in the section that has a heading."""
    lines, level = [], 0
    for number, line in enumerate(wikitext.split("\n"), 1):
        match = _HEADING_RE.fullmatch(line)
        if match and match["title"].strip() == heading:
            level = len(match["level"])
        elif match and len(match["level"]) <= level:
            level = 0
        elif level:
            lines.append((number, line))
    return lines


def _item(number, heading, line):
    """An item of a list, or None for a line that is not one."""
    if not line.startswith(("#", "*")):
        return None
    line = _LARGE_LETTER_RE.sub(r"\1", _BOLD_OR_COLOR_RE.sub("", _no_footnotes(line)))
    link = _LINK_RE.search(line)
    start = link.end() if link and "/טעמים" in link["target"] else 0
    rest = _REMARK_RE.sub("", _LINK_RE.sub("", line[start:]))
    found = list(_SPELLING_RE.finditer(rest))
    if not start and not found:
        return None
    if not start:
        raise _Unreadable("it has no link to a verse")
    if not found:
        raise _Unreadable("it has no spelling in brackets")
    if other := _SPELLING_RE.sub("", rest).strip(" :/"):
        raise _Unreadable(f"it has, beside its spellings, {other}")
    spellings, mams, of_codex, in_doubt = [], [], [], False
    for each in found:
        letters = _ketiv_letters(each["whole"] or each["unopened"] or "")
        spellings.append(letters)
        if each["mams"]:
            mams.append(letters)
        sigla = ",".join(filter(None, (each["before"], each["after"])))
        if codex := _CODEX_RE.search(sigla):
            if "?" in codex["signs"] + each["signs"]:
                in_doubt = True
            else:
                of_codex.append(letters)
    return _Item(
        number,
        heading,
        _verse(link["target"]),
        tuple(spellings),
        tuple(mams or spellings),
        tuple(of_codex),
        in_doubt,
    )


def _verse(target):
    """The verse that a link's target leads to, if its page and its anchor agree on one."""
    verses = {named.bcvt for named in named_verses.in_line(target) if named.book}
    if len(verses) != 1:
        raise _Unreadable(f"its link leads to no one verse: {target}")
    (bcvt,) = verses
    if not doc_notes.has_verse(bcvt):
        raise _Unreadable(f"MAM has no verse where its link leads: {target}")
    return bcvt


def _ketiv_letters(spelling):
    for shape in _KETIV_RES:
        if match := shape.fullmatch(spelling):
            if letters := hebrew_letters.letters(match["ketiv"]):
                return letters
    raise _Unreadable(f"it has in brackets {spelling}")


def _no_footnotes(line):
    while (start := line.find(_FOOTNOTE)) >= 0:
        depth = 0
        for braces in _BRACES_RE.finditer(line, start):
            depth += 1 if braces[0] == "{{" else -1
            if not depth:
                line = line[:start] + line[braces.end() :]
                break
        else:
            raise _Unreadable("it has a footnote with no end")
    return line


def _differences(item, by_notes, items):
    """What differs from the spellings that an item gives the codex."""
    differences = []
    uxlc = _uxlc_atoms(item.bcvt)
    if not all(_has(uxlc, spelling) for spelling in item.of_codex):
        there = [spelling for spelling in item.spellings if _has(uxlc, spelling)]
        differences.append(f"the UXLC has {_and(there) or 'none of its spellings'}")
    if by_notes and not all(
        any(_has(atoms, spelling) for atoms in by_notes) for spelling in item.of_codex
    ):
        given = _and(" ".join(atoms) for atoms in by_notes)
        differences.append(f"MAM's doc-note gives it {given}")
    for other in items:
        if (
            other.bcvt == item.bcvt
            and other.heading != item.heading
            and set(other.spellings) & set(item.spellings)
            and not set(item.of_codex) <= set(other.of_codex)
        ):
            differences.append(f"line {other.number} gives it {_and(other.of_codex)}")
    return differences


def _by_doc_notes(item):
    """What MAM's doc-notes on an item's word give the codex there, each as its atoms."""
    given = []
    for note in doc_notes.at_verse(item.bcvt):
        word = _atoms(note.word())
        if not any(_has(word, spelling) for spelling in item.mams):
            continue
        for part in note.doc_parts():
            match = _DOC_PART_RE.match(part)
            codex = match and _CODEX_RE.search(match["with_mam"] or match["without"])
            if codex and "?" not in codex["signs"]:
                given.append(word if match["with_mam"] else _atoms(match["words"]))
    return list(filter(None, given))


def _uxlc_atoms(bcvt):
    """The letters of each atom of a verse in the UXLC, with its ketivs and not its qeres."""
    return _atoms(
        " ".join(
            text
            for kind, text in uxlc_verse.elements(bcvt)
            if kind in (uxlc_verse.WORD, uxlc_verse.KETIV)
        )
    )


def _atoms(text):
    """The letters of each atom of a text."""
    return list(filter(None, map(hebrew_letters.letters, _ATOM_BREAK_RE.split(text))))


def _has(atoms, letters):
    """Whether one atom, or several that follow each other, have just these letters."""
    return any(
        "".join(atoms[start:end]) == letters
        for start in range(len(atoms))
        for end in range(start + 1, len(atoms) + 1)
    )


def _and(texts):
    return " and ".join(dict.fromkeys(texts))
