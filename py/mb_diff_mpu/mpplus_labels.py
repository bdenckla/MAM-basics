"""
Division labels of MAM-parsed-plus verses, and how they changed between two revisions.

A verse of ``MAM-parsed/plus/*.json`` is ``[column 0, column 1, column 2]``. Column 2 is
the body, which ``mpplus_extract._diff_ep`` compares. Column 1, the location column, is
``[]`` or one template: ``מ:פסוק``, or a ``נוסח`` whose parameter 1 is one ``מ:פסוק`` and
whose parameter 2 is a note. ``מ:פסוק``'s parameters ``1``, ``2`` and ``3`` are the
verse's own reference, recognized and not compared. Its optional ``עלייה`` and ``סדר``
are the verse's division labels, which this module compares:

- the **aliyah label**, ``עלייה``, which also names the parashah the aliyah belongs to;
  and
- the **seder label**, ``סדר``, the Masoretic seder, such as ``ג``, ``יט*``, ``[יט]`` or
  ``(יט)``.

A label's note, the ``נוסח`` wrapper's parameter 2, is not compared: the change log
reports no notes. Anything else in column 1 raises: another template, more than one item,
a ``נוסח`` whose parameter 1 is not exactly one ``מ:פסוק``, an unknown parameter of
``מ:פסוק`` or field of ``מ:עלייה``, a label or field that is not a nonempty string. Until
2026-12-06 the change log compared column 2 alone, so a change confined to column 1, such
as the refresh of that day that moved Bechukotai's maftir label from Leviticus 27:31 to
27:32, left no entry.

THE TWO REPRESENTATIONS OF AN ALIYAH LABEL. From MAM-parsed 3d5ecfd, the end of release
2025-03-19a, ``עלייה`` holds a ``מ:עלייה`` template, the current representation. Its
fields, all strings, are some of ``א``, the displayed label; ``ב0``, the single parashah,
with ``ב1``, ``ב2`` and ``ב3``, its numbered aliyah, its teaser and its maftir; and
``ג0``, the dual parashah, with ``ג1``, ``ג2`` and ``ג3``, the same three for it.
``mb_cmn/template_names.py``'s ``CURRENT_PLUS_PARAM_POLICY`` declares the closed key sets
of ``מ:פסוק`` and ``מ:עלייה``. In b5e8f94, the start of release 2025-03-19a, ``עלייה``
held only the displayed label, as a plain string, and ``עלייה ראשונה=כן`` marked a label
that opens a parashah: the old representation. Measured on 2026-12-06, each of b5e8f94's
532 old-representation labels equals 3d5ecfd's ``א`` at the same verse, and
``עלייה ראשונה=כן`` stands exactly where 3d5ecfd's ``ב1`` is ``ראשון``, at 54 verses; the
other 478 have neither. So when either side of a book39's comparison holds an
old-representation label, the two sides' aliyah labels are compared only on what the old
representation records, the displayed label and whether it opens a parashah, and any
difference raises: no display is defined for a change across the two representations, and
none occurs in the pinned history. Release 2025-03-19a therefore has no label entries,
though it changed the representation of every aliyah label.

THE COMPARISON, per book39 and per label. Where a verse's old and new labels differ, the
old one, if any, is a removal at that verse, and the new one, if any, an addition there. A
removal and an addition with equal content, each the only one with that content among the
book39's removals and additions of that label, are a ``moved`` entry at the addition's
verse, whose ``from`` names the removal's chapter and verse. A remaining removal and
addition at one verse are a ``changed`` entry there; any other remaining removal is a
``removed`` entry, and any other remaining addition an ``added`` one. ``label_entries``
then applies the entries to the old labels and raises unless that gives the new labels
exactly: that check is to a label entry what ``mpplus_verify``'s round trip is to a body
diff.

A label entry is ``{"book", "chapter", "verse", "label_change"}``, and its
``label_change`` is ``{"label", "kind", "from" (moved only), "old", "new"}``. ``old`` and
``new`` are the label's content, or None where the kind has no such side: an aliyah
label's fields as a dict in ``ALIYAH_FIELD_KEYS`` order, present fields only, or a seder
label's string.

Exports:
    ALIYAH_FIELD_KEYS — an aliyah label's fields, in the order the change log writes them
    LABELS            — the two labels, in the order a verse's entries list them
    KINDS             — the kinds of label change
    Labels            — a verse's aliyah and seder labels
    verse_labels      — a verse's labels, read from its location column
    label_entries     — one book39's label entries between two revisions, checked
    describe          — a label change in words, as its card says it
"""

from collections import Counter
from dataclasses import dataclass
from typing import NamedTuple

from mb_cmn import template_names as tmpln
from mb_diff_mpu.mpplus_param_access import param_items

ALIYAH_FIELD_KEYS = ("א", "ב0", "ב1", "ב2", "ב3", "ג0", "ג1", "ג2", "ג3")
LABELS = ("aliyah", "seder")
KINDS = ("added", "removed", "changed", "moved")

_PASUQ = "מ:פסוק"
_NUSAX = "נוסח"
_ALIYAH_TEMPLATE = "מ:עלייה"
_ALIYAH_PARAM = "עלייה"
_SEDER_PARAM = "סדר"
# מ:פסוק's parameters 1 to 3, the verse's own reference: recognized, not compared.
_REFERENCE_PARAMS = ("1", "2", "3")
# The old representation's mark of a label that opens a parashah, and its one value.
_OPENS_PARASHAH_PARAM = "עלייה ראשונה"
_OPENS_PARASHAH_VALUE = "כן"
# The current representation's fields that the old representation's record maps onto.
_SHOWN_FIELD = "א"
_NUMBERED_ALIYAH_FIELD = "ב1"
_FIRST_NUMBERED_ALIYAH = "ראשון"
_DUAL_PARASHAH_FIELD = "ג0"
_DUAL_PARASHAH_PARTS = frozenset({"ג1", "ג2", "ג3"})

_PASUQ_REQUIRED, _PASUQ_ALLOWED = tmpln.CURRENT_PLUS_PARAM_POLICY[_PASUQ]
_ALIYAH_REQUIRED, _ALIYAH_ALLOWED = tmpln.CURRENT_PLUS_PARAM_POLICY[_ALIYAH_TEMPLATE]
assert _PASUQ_REQUIRED == frozenset(_REFERENCE_PARAMS)
assert _PASUQ_ALLOWED == frozenset({*_REFERENCE_PARAMS, _ALIYAH_PARAM, _SEDER_PARAM})
assert _ALIYAH_ALLOWED == frozenset(ALIYAH_FIELD_KEYS)
# The old representation's extra parameter, allowed only beside an old-representation label.
_PASUQ_ALLOWED_EVER = _PASUQ_ALLOWED | {_OPENS_PARASHAH_PARAM}


@dataclass(frozen=True)
class _OldAliyah:
    """An aliyah label in the old representation: the displayed label, and whether it opens
    a parashah."""

    shown: str
    opens_parashah: bool


class Labels(NamedTuple):
    """A verse's division labels, each None where the verse has none.

    ``aliyah`` is, in the current representation, the label's fields as ``(key, value)``
    pairs in ``ALIYAH_FIELD_KEYS`` order, and in the old one an ``_OldAliyah``. ``seder`` is
    the seder label's string.
    """

    aliyah: tuple[tuple[str, str], ...] | _OldAliyah | None
    seder: str | None


_NO_LABELS = Labels(aliyah=None, seder=None)


def _require_text(value, what):
    if not isinstance(value, str) or not value:
        raise ValueError(f"{what} is not a nonempty string: {value!r}")


def _template_name(node, where):
    if not isinstance(node, dict) or not isinstance(node.get("tmpl_name"), str):
        raise TypeError(f"{where}: not a template in the location column: {node!r}")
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


def _pasuq(item, where):
    """The location column's מ:פסוק, bare or in a נוסח whose note is not compared."""
    name = _template_name(item, where)
    if name == _PASUQ:
        return item
    if name == _NUSAX:
        params = _params(item, where)
        if frozenset(params) != {"1", "2"}:
            raise ValueError(
                f"{where}: the location column's {_NUSAX} has the parameters"
                f" {sorted(params)}, not 1 and 2"
            )
        inner = params["1"]
        if isinstance(inner, list):
            if len(inner) != 1:
                raise ValueError(
                    f"{where}: the location column's {_NUSAX} wraps {len(inner)} items,"
                    f" not one {_PASUQ}"
                )
            inner = inner[0]
        if _template_name(inner, where) != _PASUQ:
            raise ValueError(
                f"{where}: the location column's {_NUSAX} wraps"
                f" {inner['tmpl_name']!r}, not {_PASUQ}"
            )
        if not isinstance(params["2"], (str, list)):
            raise TypeError(
                f"{where}: the location column's {_NUSAX} has a note that is neither"
                f" a string nor a list: {params['2']!r}"
            )
        return inner
    raise ValueError(f"{where}: unclassified template {name!r} in the location column")


def _aliyah(value, params, where):
    """An aliyah label, in the old representation or the current one."""
    if isinstance(value, str):
        _require_text(value, f"{where}: the old-representation aliyah label")
        opens_parashah = _OPENS_PARASHAH_PARAM in params
        if opens_parashah and params[_OPENS_PARASHAH_PARAM] != _OPENS_PARASHAH_VALUE:
            raise ValueError(
                f"{where}: {_OPENS_PARASHAH_PARAM} is"
                f" {params[_OPENS_PARASHAH_PARAM]!r}, not {_OPENS_PARASHAH_VALUE!r}"
            )
        return _OldAliyah(shown=value, opens_parashah=opens_parashah)
    if _OPENS_PARASHAH_PARAM in params:
        raise ValueError(
            f"{where}: {_OPENS_PARASHAH_PARAM} stands beside an aliyah label in the"
            " current representation, where it has no meaning"
        )
    name = _template_name(value, where)
    if name != _ALIYAH_TEMPLATE:
        raise ValueError(
            f"{where}: the aliyah label is the template {name!r}, not {_ALIYAH_TEMPLATE}"
        )
    fields = _params(value, where)
    keys = frozenset(fields)
    if not _ALIYAH_REQUIRED <= keys or not keys <= _ALIYAH_ALLOWED:
        raise ValueError(
            f"{where}: {_ALIYAH_TEMPLATE} has the fields {sorted(keys)}; required"
            f" {sorted(_ALIYAH_REQUIRED)}, allowed {sorted(_ALIYAH_ALLOWED)}"
        )
    for key, field in fields.items():
        _require_text(field, f"{where}: {_ALIYAH_TEMPLATE}'s field {key}")
    if keys & _DUAL_PARASHAH_PARTS and _DUAL_PARASHAH_FIELD not in keys:
        raise ValueError(
            f"{where}: {_ALIYAH_TEMPLATE} has {sorted(keys & _DUAL_PARASHAH_PARTS)}"
            f" without {_DUAL_PARASHAH_FIELD}, the dual parashah they belong to"
        )
    return tuple((key, fields[key]) for key in ALIYAH_FIELD_KEYS if key in fields)


def verse_labels(column1, where):
    """Return a verse's ``Labels``, read from its location column, column 1.

    ``where`` names the verse in an error message. The module docstring says which shapes
    are recognized; anything else raises.
    """
    if not isinstance(column1, list):
        raise TypeError(f"{where}: the location column is not a list: {column1!r}")
    if not column1:
        return _NO_LABELS
    if len(column1) != 1:
        raise ValueError(
            f"{where}: the location column holds {len(column1)} items, not one"
        )
    params = _params(_pasuq(column1[0], where), where)
    keys = frozenset(params)
    if not _PASUQ_REQUIRED <= keys or not keys <= _PASUQ_ALLOWED_EVER:
        raise ValueError(
            f"{where}: {_PASUQ} has the parameters {sorted(keys)}; required"
            f" {sorted(_PASUQ_REQUIRED)}, allowed {sorted(_PASUQ_ALLOWED_EVER)}"
        )
    for key in _REFERENCE_PARAMS:
        _require_text(params[key], f"{where}: {_PASUQ}'s parameter {key}")
    seder = None
    if _SEDER_PARAM in params:
        seder = params[_SEDER_PARAM]
        _require_text(seder, f"{where}: the seder label")
    aliyah = None
    if _ALIYAH_PARAM in params:
        aliyah = _aliyah(params[_ALIYAH_PARAM], params, where)
    elif _OPENS_PARASHAH_PARAM in params:
        raise ValueError(f"{where}: {_OPENS_PARASHAH_PARAM} without {_ALIYAH_PARAM}")
    return Labels(aliyah=aliyah, seder=seder)


def _labels_of(labels_by_place, label):
    """Each place's label of one kind, for the places that have one."""
    present = {}
    for place, labels in labels_by_place.items():
        if label == "aliyah":
            content = labels.aliyah
        elif label == "seder":
            content = labels.seder
        else:
            raise ValueError(f"unknown division label {label!r}")
        if content is not None:
            present[place] = content
    return present


def _holds_old_representation(old, new):
    return any(
        isinstance(content, _OldAliyah) for content in (*old.values(), *new.values())
    )


def _old_record(content):
    """What the old representation records of an aliyah label, or None for no label."""
    if content is None:
        return None
    if isinstance(content, _OldAliyah):
        return content.shown, content.opens_parashah
    fields = dict(content)
    return (
        fields[_SHOWN_FIELD],
        fields.get(_NUMBERED_ALIYAH_FIELD) == _FIRST_NUMBERED_ALIYAH,
    )


def _require_same_old_records(book39id, old, new):
    """Raise unless the two sides' aliyah labels agree on what the old representation
    records; the module docstring says why."""
    for chapter, verse in sorted(old.keys() | new.keys()):
        before = _old_record(old.get((chapter, verse)))
        after = _old_record(new.get((chapter, verse)))
        if before != after:
            raise ValueError(
                f"{book39id} {chapter}:{verse}: the aliyah label changed from {before!r}"
                f" to {after!r} in a comparison that involves the old representation"
                " (a plain-string עלייה), for which no display is defined"
            )


def _json_content(label, content):
    """A label's content as a label entry holds it."""
    if content is None:
        return None
    if label == "aliyah":
        return dict(content)
    if label == "seder":
        return content
    raise ValueError(f"unknown division label {label!r}")


def _entry(book39id, place, label, kind, old, new, source=None):
    change = {"label": label, "kind": kind}
    if kind == "moved":
        change["from"] = {"chapter": source[0], "verse": source[1]}
    change["old"] = _json_content(label, old)
    change["new"] = _json_content(label, new)
    return {
        "book": book39id,
        "chapter": place[0],
        "verse": place[1],
        "label_change": change,
    }


def _require_entries_give_new(book39id, label, old, new, entries):
    """Apply the entries to the old labels, removals first, and raise unless that gives
    the new labels exactly."""
    state = {place: _json_content(label, content) for place, content in old.items()}
    expected = {place: _json_content(label, content) for place, content in new.items()}

    def fail(entry, problem):
        raise ValueError(
            f"{book39id} {entry['chapter']}:{entry['verse']}: the {label} label entry"
            f" {entry['label_change']!r} {problem}"
        )

    for entry in entries:
        change = entry["label_change"]
        kind = change["kind"]
        if kind == "added":
            continue
        if kind == "moved":
            source = (change["from"]["chapter"], change["from"]["verse"])
        elif kind in ("removed", "changed"):
            source = (entry["chapter"], entry["verse"])
        else:
            raise ValueError(f"unknown kind of label change {kind!r}")
        if source not in state or state[source] != change["old"]:
            fail(entry, "removes a label that the old labels do not hold")
        del state[source]
    for entry in entries:
        change = entry["label_change"]
        kind = change["kind"]
        if kind == "removed":
            continue
        if kind not in ("added", "changed", "moved"):
            raise ValueError(f"unknown kind of label change {kind!r}")
        place = (entry["chapter"], entry["verse"])
        if place in state:
            fail(entry, "adds a label where one remains")
        state[place] = change["new"]
    if state != expected:
        raise ValueError(
            f"{book39id}: applying the {label} label entries to the old labels does not"
            " give the new labels"
        )


def _entries_of_label(book39id, label, old, new):
    """One label's entries for one book39, checked; the module docstring says how."""
    places = old.keys() | new.keys()
    changed_places = {place for place in places if old.get(place) != new.get(place)}
    removals = {place: old[place] for place in changed_places if place in old}
    additions = {place: new[place] for place in changed_places if place in new}
    removal_counts = Counter(removals.values())
    addition_counts = Counter(additions.values())
    source_of = {
        content: place
        for place, content in removals.items()
        if removal_counts[content] == 1
    }
    moves = {
        place: source_of[content]
        for place, content in additions.items()
        if addition_counts[content] == 1 and removal_counts[content] == 1
    }
    moved_sources = set(moves.values())
    removals = {p: c for p, c in removals.items() if p not in moved_sources}
    additions = {p: c for p, c in additions.items() if p not in moves}
    entries = [
        _entry(book39id, place, label, "moved", new[place], new[place], source)
        for place, source in moves.items()
    ]
    for place in removals.keys() & additions.keys():
        entries.append(
            _entry(book39id, place, label, "changed", removals[place], additions[place])
        )
    for place in removals.keys() - additions.keys():
        entries.append(_entry(book39id, place, label, "removed", removals[place], None))
    for place in additions.keys() - removals.keys():
        entries.append(_entry(book39id, place, label, "added", None, additions[place]))
    _require_entries_give_new(book39id, label, old, new, entries)
    return entries


def label_entries(book39id, old_labels, new_labels):
    """Return one book39's label entries between two revisions, checked, in reading order.

    ``old_labels`` and ``new_labels`` map each ``(chapter, verse)`` that the book39 has at
    that revision to its ``Labels``. Within a verse the aliyah entries come before the seder
    entries, and a ``removed`` entry before the ``moved`` entry that can share its verse.
    """
    keyed = []
    for label_rank, label in enumerate(LABELS):
        old = _labels_of(old_labels, label)
        new = _labels_of(new_labels, label)
        if label == "aliyah" and _holds_old_representation(old, new):
            _require_same_old_records(book39id, old, new)
            continue
        for entry in _entries_of_label(book39id, label, old, new):
            side = 0 if entry["label_change"]["kind"] == "removed" else 1
            keyed.append(((entry["chapter"], entry["verse"], label_rank, side), entry))
    keyed.sort(key=lambda item: item[0])
    return [entry for _, entry in keyed]


def describe(label_change):
    """A label change in words, as its card and the contributors page say it."""
    label = label_change["label"]
    if label == "aliyah":
        name = "Aliyah label"
    elif label == "seder":
        name = "Seder label"
    else:
        raise ValueError(f"unknown division label {label!r}")
    kind = label_change["kind"]
    if kind == "added":
        return f"{name} added"
    if kind == "removed":
        return f"{name} removed"
    if kind == "changed":
        return f"{name} changed"
    if kind == "moved":
        source = label_change["from"]
        return f"{name} moved here from {source['chapter']}:{source['verse']}"
    raise ValueError(f"unknown kind of label change {kind!r}")
