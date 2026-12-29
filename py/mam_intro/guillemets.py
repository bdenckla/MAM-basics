"""The guillemets around the quotations in MAM's introduction and documentation notes.

MAM's Hebrew, and our English after it, type the signs < and > around a quotation, such as the words
that a manuscript has.  Those are easier to type than the single guillemets ‹ and ›, which MAM too has
at ten places, for the same work.  By Ben's decision 90-2 of 2026-12-29, in
doc/english-translation-decisions.md, the typed signs are a shorthand, so our pages show the guillemets.
The texts themselves, and our data, keep the typed signs.  doc/angle-brackets-in-doc-notes.md says what
the signs enclose.

Only a pair of signs is a quotation's.  Three things in the introduction are none, and stay:

* a pair around a web address, as in <https://example.org/>, since that is how addresses are written;
* a sign > by itself, which in the appendices stands between a ketiv and its qere;
* the tags in an example of wikitext, which shows as it is typed (typed_marks.py).
"""

import re

OPENING = "\N{SINGLE LEFT-POINTING ANGLE QUOTATION MARK}"
CLOSING = "\N{SINGLE RIGHT-POINTING ANGLE QUOTATION MARK}"
_QUOTATION_RE = re.compile("<(?!https?://)([^<>]*)>")


def true_in(text):
    """text with guillemets for the typed signs around each quotation."""
    return _QUOTATION_RE.sub(rf"{OPENING}\1{CLOSING}", text)
