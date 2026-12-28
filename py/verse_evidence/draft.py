"""What MAM and the UXLC have at each verse that a draft names: the report that
py/main_suggestion_lookup.py prints.

The report goes through the draft line by line.  Under each line that names a verse, it has
the verse's doc-notes, the lines of the Introduction that name the verse, and the verse in the
UXLC.  It judges nothing.
"""

import re
import urllib.parse

from mb_cmn import bib_locales as tbn
from verse_evidence import doc_notes, introduction, named_verses, uxlc_verse

# A line of Markdown that gives an address its id, a link that has the id, any link, and an
# HTML tag, which an address in angle brackets is not.
_DEFINITION_RE = re.compile(r"\s*\[(?P<id>[^\]]+)\]:\s*(?P<address>\S+)")
_LINK_BY_ID_RE = re.compile(r"\[(?P<label>[^\[\]]*)\]\[(?P<id>[^\[\]]*)\]")
_LINK_RE = re.compile(
    r"\[(?P<label>[^\[\]]*)\](?:\((?:[^()]|\([^()]*\))*\)|\[[^\[\]]*\])"
)
_TAG_RE = re.compile(r"</?[a-z][a-z0-9]*(?:\s[^<>]*)?/?>")
# The rule under the first row of a table, and the start of a list's item or a table's row.
_TABLE_RULE_RE = re.compile(r"\s*\|?[\s:|-]*-[\s:|-]*$")
_ITEM_RE = re.compile(r"\s*(?:[-*+]\s|[0-9]+[.)]\s|\|)")


def report(draft):
    """The lines of the report on a draft, which is Markdown."""
    lines = draft.split("\n")
    addresses = {
        match["id"].lower(): match["address"]
        for match in map(_DEFINITION_RE.match, lines)
        if match
    }
    out, all_verses, silent = [], set(), []
    for number, line in enumerate(lines, 1):
        if _DEFINITION_RE.match(line):
            continue
        verses = _verses(_with_addresses(line, addresses))
        if verses:
            out += [f"Line {number}: {_readable(line)}", ""]
            for verse in verses:
                out += [*_evidence(*verse), ""]
            all_verses.update(verses)
        elif _ITEM_RE.match(line) and not _is_top_of_table(lines, number):
            silent.append(str(number))
    out.append(f"Verses that the draft names: {len(all_verses)}.")
    if silent:
        out.append(f"List items and table rows without one: lines {', '.join(silent)}.")
    return out


def _verses(text):
    """The verses that a text names, each once, as book, chapter and verse.  Where one address
    names two verses, only those that MAM has are given, if it has either."""
    by_place = {}
    for named in named_verses.in_line(text):
        verse = named.book, named.chapter, named.verse
        by_place.setdefault(named.start, []).append(verse)
    verses = {}
    for here in by_place.values():
        in_mam = [verse for verse in here if _is_in_mam(*verse)]
        verses |= dict.fromkeys(in_mam or here)
    return list(verses)


def _is_in_mam(book, chapter, verse):
    return book is not None and doc_notes.has_verse(
        tbn.mk_bcvtmam(book, chapter, verse)
    )


def _evidence(book, chapter, verse):
    if book is None:
        return [f"  {chapter}:{verse}: the line names no book."]
    bcvt = tbn.mk_bcvtmam(book, chapter, verse)
    if not _is_in_mam(book, chapter, verse):
        return [f"  {named_verses.as_english(bcvt)}: MAM has no such verse."]
    notes = [
        f"    Doc-note {note.place}: {note.wikitext}"
        for note in doc_notes.at_verse(bcvt)
    ]
    lines = [
        f"    Introduction, {line.slug} line {line.number}: {line.shown}"
        for line in introduction.lines_on(bcvt)
    ]
    return [
        f"  {named_verses.as_english(bcvt)}, {named_verses.as_hebrew(bcvt)}",
        *(notes or ["    No doc-note."]),
        *(lines or ["    No line of the Introduction."]),
        f"    UXLC{_other_numbers(bcvt)}: {uxlc_verse.as_text(bcvt)}",
    ]


def _other_numbers(bcvt):
    """The UXLC's own numbers for a verse of MAM, where they differ from MAM's."""
    numbers = uxlc_verse.verse_numbers(bcvt)
    if numbers == [tbn.bcvt_get_chnu_vrnu(bcvt)]:
        return ""
    return " " + " and ".join(f"{chapter}:{verse}" for chapter, verse in numbers)


def _with_addresses(line, addresses):
    """A line of the draft with each link's address in it, decoded, and with no HTML tags."""

    def address(match):
        found = addresses.get((match["id"] or match["label"]).lower(), "")
        return f"[{match['label']}]({found})"

    line = _TAG_RE.sub("", _LINK_BY_ID_RE.sub(address, line))
    return urllib.parse.unquote(line)


def _readable(line):
    """A line of the draft with only the label of each link, and with no HTML tags."""
    return _TAG_RE.sub("", _LINK_RE.sub(r"\g<label>", line)).strip()


def _is_top_of_table(lines, number):
    """Whether the line of this number is a table's first row or the rule under it."""
    return any(_TABLE_RULE_RE.match(each) for each in lines[number - 1 : number + 1])
