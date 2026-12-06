"""
Section breaks of MAM-parsed-plus verses, and how they changed between two revisions.

A verse of ``MAM-parsed/plus/*.json`` is ``[column 0, column 1, column 2]``. Column 0, the
verse separator, says how the verse is separated from the verse before it; this module
reads it as the verse's **section break** and compares it. ``mpplus_extract._diff_ep``
compares column 2, the body, and ``mpplus_labels`` column 1, the division labels. Until
2026-12-06 the change log compared no column 0, so a change confined to it, such as the
change in release 2026-03-16 of the break before Proverbs 24:19 from ``ר4`` to ``פפ``, left
no entry.

WHAT COLUMN 0 HOLDS. Column 0 is a nonempty list, and each of its items is one of these:

- ``__``, a plain space;
- a marker that takes no parameters: ``פפ``, an open section, and ``פפפ``, one with no
  blank line; ``סס``, a closed section, and ``ססס``, one in mid-line; ``ר4`` and ``ר1``,
  poetic spacing; ``מ:ששש``, a song space; and the chapter tags that mark no section,
  ``mb_cmn/template_names.py``'s ``NO_PAR_AT_STA_OF_CHAP21``, ``NO_PAR_AT_STA_OF_CHAP03``
  and ``NO_PAR_AT_STA_OF_WEEKLY``;
- a marker whose parameter 1 is a title: ``מ:ספר חדש``, the start of a book, and
  ``מ:רווח בתרי עשר בפסוק הראשון`` and ``מ:רווח לספר בתהלים בפסוק הראשון``, the start of
  a book of the Twelve and of a book of Psalms;
- a ``נוסח``, whose parameter 2 is its note and whose parameter 1, its target, is a
  marker, ``__``, or a ``מ:הערה-2`` whose parameter 1 is a marker or ``__``, whose
  parameter 2 is its note and whose parameter 3 its mark-position code; or
- a ``מ:הערה``, a note with no target, whose parameter 1 is its note and whose optional
  ``שם`` names it.

``BARE_MARKERS`` and ``TITLED_MARKERS`` list the markers, each with the words a card names
it by, which render the template's description in MAM's introduction or in MAM-parsed's
documentation. A verse's section break is its column 0 with the notes taken away: each
``נוסח`` and ``מ:הערה-2`` gives way to its target, and each ``מ:הערה`` is dropped. The
change log reports no notes, so a change confined to a note leaves no entry, such as the
``מ:הערה-2`` on a doubtful open section that release 2026-09-17 put on Exodus 26:7's plain
space. Anything else raises: another string or template, a template where it has not been
met, such as a ``מ:הערה-2`` outside a ``נוסח``, a parameter that a template does not take,
a title or a note's part that is not a string, and a column 0 that leaves no marker.

THE HISTORICAL FORMATS. ``mpplus_param_access.param_items`` reads each template's
parameters in every format the change log meets. Measured on 2026-12-06, the change log's
eight states, its seven release boundaries and HEAD, hold only the shapes listed above, and
one more: in b5e8f94, the start of release 2025-03-19a, Leviticus 26:18's column 0 is ``__``
followed by a ``נוסח`` whose target is the empty string, and from 3d5ecfd on it is one
``נוסח`` whose target is ``__``. That ``נוסח``, the one ``נוסח`` with an empty target, is
dropped as a note, so the verse's break is a plain space in every state. ``מ:הערה`` gained
its ``שם`` in release 2026-03-16 and was gone from every column 0 by the end of release
2026-09-17.

THE COMPARISON, per book39 and per verse. Where a verse's old and new section breaks
differ, the verse has a break entry. A verse present at one revision only, which no
comparison of the change log has yet met, has a break at that revision only, and its
entry's other side is None. Unlike a label, which ``mpplus_labels`` can report as moved, a
break never moves: column 0 belongs to the boundary between a verse and the one before it,
so a changed boundary is reported where it is. Pairing a removal with an addition elsewhere
would also mislead: a label names its parashah, aliyah or seder, but one open section is
like every other, and would be paired with the one removed anywhere else in its book39.
``break_entries`` then applies the entries to the old breaks and raises unless that gives
the new breaks exactly, as ``mpplus_labels.label_entries`` checks its own.

A break is held as a tuple of markers, each ``PLAIN_SPACE``, ``(name,)`` or
``(name, title)``. A break entry is ``{"book", "chapter", "verse", "break_change"}``, and
its ``break_change`` is ``{"old", "new"}``: the verse's section break before and after, each
as ``break_json`` writes it, which is as the current format of MAM-parsed/plus writes
column 0, or None for a verse absent at that revision.

Exports:
    PLAIN_SPACE    — the item of column 0 that is a plain space
    BARE_MARKERS   — each marker that takes no parameters, with the words a card names it by
    TITLED_MARKERS — each marker whose parameter 1 is a title, with the words likewise
    verse_break    — a verse's section break, read from its column 0
    break_json     — a held break as a break entry writes it
    break_from_json — a break as a break entry writes it, checked and held
    break_entries  — one book39's break entries between two revisions, checked
    marker_words   — the words a card names a held marker by
    describe       — a break change in words, as its card says it
"""

from mb_cmn import template_names as tmpln
from mb_diff_mpu.mpplus_param_access import param_items

PLAIN_SPACE = "__"
BARE_MARKERS = {
    "פפ": "open section",
    "פפפ": "open section with no blank line",
    "סס": "closed section",
    "ססס": "mid-line closed section",
    "ר4": "poetic spacing, new verse at line start",
    "ר1": "poetic spacing, one indent",
    "מ:ששש": "song space",
    tmpln.NO_PAR_AT_STA_OF_CHAP21: "no section at a chapter's start",
    tmpln.NO_PAR_AT_STA_OF_CHAP03: (
        "no section at a chapter's start, in Job, Proverbs or Psalms"
    ),
    tmpln.NO_PAR_AT_STA_OF_WEEKLY: "no section space at a parashah's start",
}
TITLED_MARKERS = {
    "מ:ספר חדש": "start of a book",
    "מ:רווח בתרי עשר בפסוק הראשון": "start of a book of the Twelve",
    "מ:רווח לספר בתהלים בפסוק הראשון": "start of a book of Psalms",
}

_NUSAX = "נוסח"
_TARGETED_NOTE = tmpln.SCRDFF_TAR
_UNTARGETED_NOTE = tmpln.SCRDFF_NO_TAR
# Where an item of column 0 stands: in the column itself, or as the target of a note.
_IN_COLUMN = "column 0"
_IN_NUSAX = f"the target of a {_NUSAX}"
_IN_TARGETED_NOTE = f"the target of a {_TARGETED_NOTE}"
# The one target of a נוסח that is the empty string: Leviticus 26:18 in b5e8f94.
_EMPTY_TARGET = ""
_UNTARGETED_NOTE_NAME = "שם"

assert not BARE_MARKERS.keys() & TITLED_MARKERS.keys()
assert BARE_MARKERS.keys() | TITLED_MARKERS.keys() <= tmpln.NO_ATOM_TMPL_NAMES
for _name in TITLED_MARKERS:
    assert tmpln.CURRENT_PLUS_PARAM_POLICY[_name] == ({"1"}, {"1"}), _name
assert tmpln.CURRENT_PLUS_PARAM_POLICY[_NUSAX] == ({"1", "2"}, {"1", "2"})
assert tmpln.CURRENT_PLUS_PARAM_POLICY[_TARGETED_NOTE][1] == {"1", "2", "3"}


def _template_name(node, where):
    if not isinstance(node, dict) or not isinstance(node.get("tmpl_name"), str):
        raise TypeError(f"{where}: not a template in column 0: {node!r}")
    return node["tmpl_name"]


def _params(tmpl, where):
    """A template's parameters as a dict, in every historical format; a repeat raises."""
    params = {}
    for key, value in param_items(tmpl):
        if key in params:
            raise ValueError(
                f"{where}: {tmpl['tmpl_name']} repeats the parameter {key!r}"
            )
        params[key] = value
    return params


def _require_keys(params, keys, name, where):
    if frozenset(params) != frozenset(keys):
        raise ValueError(
            f"{where}: {name} has the parameters {sorted(params)}, not {sorted(keys)}"
        )


def _require_text(value, what):
    if not isinstance(value, str) or not value:
        raise ValueError(f"{what} is not a nonempty string: {value!r}")


def _require_note(value, what):
    """A note's part, which is not compared: a string, or a list for a ``נוסח``'s note."""
    if not isinstance(value, (str, list)):
        raise TypeError(f"{what} is neither a string nor a list: {value!r}")


def _marker(name, params, where):
    """A marker template as a break holds it, its parameters checked."""
    if name in BARE_MARKERS:
        _require_keys(params, (), name, where)
        return (name,)
    if name in TITLED_MARKERS:
        _require_keys(params, ("1",), name, where)
        _require_text(params["1"], f"{where}: {name}'s title")
        return (name, params["1"])
    raise AssertionError(f"{name!r} is no marker")


def _markers(item, place, where):
    """The markers of one item that stands in ``place``, its notes taken away.

    The module docstring says which items stand where; anything else raises.
    """
    if isinstance(item, str):
        if item == PLAIN_SPACE:
            return [PLAIN_SPACE]
        if item == _EMPTY_TARGET and place == _IN_NUSAX:
            return []
        raise ValueError(f"{where}: unclassified string {item!r} in {place}")
    name = _template_name(item, where)
    params = _params(item, where)
    if name in BARE_MARKERS or name in TITLED_MARKERS:
        return [_marker(name, params, where)]
    if name == _NUSAX and place == _IN_COLUMN:
        _require_keys(params, ("1", "2"), name, where)
        _require_note(params["2"], f"{where}: the note of a {name}")
        return _markers(params["1"], _IN_NUSAX, where)
    if name == _TARGETED_NOTE and place == _IN_NUSAX:
        _require_keys(params, ("1", "2", "3"), name, where)
        _require_note(params["2"], f"{where}: the note of a {name}")
        _require_note(params["3"], f"{where}: the mark-position code of a {name}")
        return _markers(params["1"], _IN_TARGETED_NOTE, where)
    if name == _UNTARGETED_NOTE and place == _IN_COLUMN:
        keys = frozenset(params)
        if keys not in ({"1"}, {"1", _UNTARGETED_NOTE_NAME}):
            raise ValueError(
                f"{where}: {name} has the parameters {sorted(keys)}, not 1 and an"
                f" optional {_UNTARGETED_NOTE_NAME}"
            )
        for key, value in params.items():
            _require_note(value, f"{where}: the parameter {key} of a {name}")
        return []
    raise ValueError(f"{where}: unclassified template {name!r} in {place}")


def verse_break(column0, where):
    """Return a verse's section break, read from its column 0.

    ``where`` names the verse in an error message. The module docstring says which shapes
    are recognized; anything else raises.
    """
    if not isinstance(column0, list) or not column0:
        raise TypeError(f"{where}: column 0 is not a nonempty list: {column0!r}")
    markers = []
    for item in column0:
        markers.extend(_markers(item, _IN_COLUMN, where))
    if not markers:
        raise ValueError(f"{where}: column 0 holds notes and no marker: {column0!r}")
    return tuple(markers)


def _marker_json(marker):
    if marker == PLAIN_SPACE:
        return PLAIN_SPACE
    if len(marker) == 1:
        return {"tmpl_name": marker[0]}
    name, title = marker
    return {"tmpl_name": name, "tmpl_params": {"1": title}}


def break_json(held):
    """A held break as a break entry writes it, or None for None."""
    if held is None:
        return None
    return [_marker_json(marker) for marker in held]


def _marker_from_json(item, where):
    if item == PLAIN_SPACE:
        return PLAIN_SPACE
    name = item.get("tmpl_name") if isinstance(item, dict) else None
    if not isinstance(name, str):
        raise ValueError(f"{where}: {item!r} is neither {PLAIN_SPACE!r} nor a template")
    if name in BARE_MARKERS and set(item) == {"tmpl_name"}:
        return (name,)
    if (
        name in TITLED_MARKERS
        and set(item) == {"tmpl_name", "tmpl_params"}
        and isinstance(item["tmpl_params"], dict)
    ):
        return _marker(name, item["tmpl_params"], where)
    raise ValueError(f"{where}: {item!r} is no marker as a break entry writes one")


def break_from_json(value, where):
    """A break as a break entry writes it, checked and held; None for None."""
    if value is None:
        return None
    if not isinstance(value, list) or not value:
        raise ValueError(f"{where} is not a nonempty list of markers: {value!r}")
    return tuple(_marker_from_json(item, where) for item in value)


def _entry(book39id, place, old, new):
    return {
        "book": book39id,
        "chapter": place[0],
        "verse": place[1],
        "break_change": {"old": break_json(old), "new": break_json(new)},
    }


def _require_entries_give_new(book39id, old_breaks, new_breaks, entries):
    """Read each entry back from its JSON, apply the entries to the old breaks, and raise
    unless that gives the new breaks exactly."""
    state = dict(old_breaks)
    for entry in entries:
        place = (entry["chapter"], entry["verse"])
        where = f"{book39id} {place[0]}:{place[1]}: the break entry"
        change = entry["break_change"]
        old = break_from_json(change["old"], f"{where}'s old")
        new = break_from_json(change["new"], f"{where}'s new")
        if state.get(place) != old:
            raise ValueError(f"{where} {change!r} changes a break the old breaks lack")
        if new is None:
            del state[place]
        else:
            state[place] = new
    if state != new_breaks:
        raise ValueError(
            f"{book39id}: applying the break entries to the old breaks does not give"
            " the new breaks"
        )


def break_entries(book39id, old_breaks, new_breaks):
    """Return one book39's break entries between two revisions, checked, in reading order.

    ``old_breaks`` and ``new_breaks`` map each ``(chapter, verse)`` that the book39 has at
    that revision to its section break, as ``verse_break`` returns it.
    """
    entries = [
        _entry(book39id, place, old_breaks.get(place), new_breaks.get(place))
        for place in sorted(old_breaks.keys() | new_breaks.keys())
        if old_breaks.get(place) != new_breaks.get(place)
    ]
    _require_entries_give_new(book39id, old_breaks, new_breaks, entries)
    return entries


def marker_words(marker):
    """The words a card names a held marker by."""
    if marker == PLAIN_SPACE:
        return "plain space"
    if len(marker) == 1:
        return BARE_MARKERS[marker[0]]
    return TITLED_MARKERS[marker[0]]


def describe(break_change):
    """A break change in words, as its card says it."""
    if break_change["old"] is None:
        return "Section break of an added verse"
    if break_change["new"] is None:
        return "Section break of a removed verse"
    return "Section break changed"
