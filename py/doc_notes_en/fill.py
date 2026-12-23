"""English for doc-parts from English that is already written: patterns with slots.

A PATTERN is a doc-part's text with a slot, such as @1, in place of each of the Hebrew's pointed
quotations.  Thousands of MAM's doc-parts differ only in those quotations, so one that has English
gives English to every other of its pattern.

A drafter writes slots too, in place of pointed words: typed by hand, their marks tend to come in
another order than MAM's.  take puts the quotations of the doc-part itself in a draft's slots.
"""

import re
from collections import defaultdict

from doc_notes_en import hebrew_side
from mam_intro import markup

_SLOT_RE = re.compile(r"@(\d+)")


def quotations(hebrew):
    """The pointed quotations of a doc-part, each once, in order.  The first fills the slot @1."""
    return list(dict.fromkeys(hebrew_side.pointed_phrases(hebrew)))


def with_slots(text, quoted):
    """A text with a slot in place of each of the quotations, the longest replaced first."""
    for phrase in sorted(quoted, key=len, reverse=True):
        text = text.replace(phrase, f"@{quoted.index(phrase) + 1}")
    return text


def without_slots(text, quoted):
    """A text with the quotations in place of its slots."""

    def quotation(match):
        number = int(match[1])
        if not 1 <= number <= len(quoted):
            raise ValueError(f"no quotation for the slot {match[0]} of {text!r}")
        return quoted[number - 1]

    return _SLOT_RE.sub(quotation, text)


def patterns(entries):
    """The one English pattern of each Hebrew pattern that the entries have, and the Hebrew
    patterns that they give more than one."""
    found = defaultdict(set)
    for entry in entries:
        # An entry with a why is an exception, and may be one of its verse alone.
        if "why" in entry:
            continue
        quoted = quotations(entry["he"])
        english = with_slots(entry["en"], quoted)
        if not markup.is_pointed(english):
            found[with_slots(entry["he"], quoted)].add(english)
    alone = {he: next(iter(ens)) for he, ens in found.items() if len(ens) == 1}
    return alone, {he: ens for he, ens in found.items() if len(ens) > 1}


def english_from(patterns_found, hebrew):
    """The English that the patterns give a doc-part's Hebrew, or None."""
    quoted = quotations(hebrew)
    english = patterns_found.get(with_slots(hebrew, quoted))
    return None if english is None else without_slots(english, quoted)
