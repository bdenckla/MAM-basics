"""The lines of MAM's Introduction that name a verse, from the mirror of all its pages.

in/mam-ws-intro/ has the wikitext of the Introduction's pages as the last download left them.
named_verses.py says in which ways a line names a verse.  A line that gives a chapter and a
verse but names no book, as a few items of chapter 3 do, is not found.
"""

import collections
import dataclasses
import functools
import json

from mb_cmn import paths
from verse_evidence import named_verses

# A longer line is shown only as far as this from each place where it names the verse.
_WHOLE = 400
_BEFORE, _AFTER = 160, 260


@dataclasses.dataclass(frozen=True)
class Line:
    """A line that names a verse: its page's slug in the mirror, its number there, its
    wikitext, and the places in the wikitext where it names the verse."""

    slug: str
    number: int
    wikitext: str
    places: tuple[int, ...]

    @property
    def shown(self):
        """The wikitext or, if it is long, the parts of it around the places."""
        if len(self.wikitext) <= _WHOLE:
            return self.wikitext
        parts = []
        for place in self.places:
            start = max(0, place - _BEFORE)
            end = min(len(self.wikitext), place + _AFTER)
            if parts and start <= parts[-1][1]:
                parts[-1][1] = end
            else:
                parts.append([start, end])
        shown = "…".join(self.wikitext[start:end] for start, end in parts)
        before = "…" if parts[0][0] > 0 else ""
        after = "…" if parts[-1][1] < len(self.wikitext) else ""
        return f"{before}{shown}{after}"


def lines_on(bcvt):
    """The lines that name a verse of MAM, in the order of the mirror's manifest."""
    return _lines_by_verse().get(bcvt, [])


@functools.cache
def _lines_by_verse():
    mirror = paths.in_dir() / "mam-ws-intro"
    manifest = json.loads((mirror / "manifest.json").read_text(encoding="utf-8"))
    by_verse = collections.defaultdict(list)
    for slug in manifest["pages"]:
        page = (mirror / f"{slug}.mediawiki").read_text(encoding="utf-8")
        for number, wikitext in enumerate(page.split("\n"), 1):
            places = collections.defaultdict(list)
            for named in named_verses.in_line(wikitext):
                if named.book is not None:
                    places[named.bcvt].append(named.start)
            for bcvt, starts in places.items():
                by_verse[bcvt].append(Line(slug, number, wikitext, tuple(starts)))
    return dict(by_verse)
