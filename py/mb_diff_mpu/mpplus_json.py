"""
Serialize classified MAM-parsed-plus diffs to JSON (pre-expansion form): the body
diffs, the division-label entries of ``mpplus_labels`` and the break entries of
``mpplus_breaks``.

Exports:
    write_json  — write the JSON diff file
"""

import difflib
import json
import os

from mb_cmn import provenance
from mb_diff_mpu import mpplus_credits
from mb_diff_mpu.mpplus_expand import split_structural_diff
from mb_diff_mpu.mpplus_structure import template_name_multiset_delta


def _narrow_to_changed_words(old_text, new_text):
    """Return list of {"old": ..., "new": ...} dicts for changed word spans."""
    old_words = old_text.split(" ")
    new_words = new_text.split(" ")
    sm = difflib.SequenceMatcher(None, old_words, new_words, autojunk=False)
    pairs = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        if op == "replace" and (i2 - i1) == (j2 - j1):
            for k in range(i2 - i1):
                ow = old_words[i1 + k]
                nw = new_words[j1 + k]
                if ow != nw:
                    pairs.append({"old": ow, "new": nw})
        else:
            pairs.append(
                {
                    "old": " ".join(old_words[i1:i2]),
                    "new": " ".join(new_words[j1:j2]),
                }
            )
    if not pairs:
        pairs.append({"old": old_text, "new": new_text})
    return pairs


def _serialize_label_entry(d):
    """Build the JSON-serializable dict for one division-label entry."""
    out = {
        "book": d["book"],
        "chapter": d["chapter"],
        "verse": d["verse"],
        "category": d["category"],
        "label_change": d["label_change"],
    }
    credited = mpplus_credits.entry_records(d.get("credit_records", ()), out)
    if credited:
        out["credits"] = [mpplus_credits.serialize(credit) for credit in credited]
    return out


def _serialize_break_entry(d):
    """Build the JSON-serializable dict for one break entry."""
    out = {
        "book": d["book"],
        "chapter": d["chapter"],
        "verse": d["verse"],
        "category": d["category"],
        "break_change": d["break_change"],
    }
    credited = mpplus_credits.entry_records(d.get("credit_records", ()), out)
    if credited:
        out["credits"] = [mpplus_credits.serialize(credit) for credit in credited]
    return out


def _serialize_diff(d):
    """Build the JSON-serializable dict for one diff."""
    if "label_change" in d:
        return _serialize_label_entry(d)
    if "break_change" in d:
        return _serialize_break_entry(d)
    out = {
        "book": d["book"],
        "chapter": d["chapter"],
        "verse": d["verse"],
        "category": d["category"],
    }
    if d["text_changed"]:
        out["changes"] = _narrow_to_changed_words(d["old_text"], d["new_text"])
        added, removed = template_name_multiset_delta(d["old_ep"], d["new_ep"])
        if added:
            out["templates_added"] = added
        if removed:
            out["templates_removed"] = removed
    else:
        added = d.get("templates_added")
        removed = d.get("templates_removed")
        if added is None or removed is None:
            calc_added, calc_removed = template_name_multiset_delta(
                d["old_ep"], d["new_ep"]
            )
            if added is None:
                added = calc_added
            if removed is None:
                removed = calc_removed
        if added:
            out["templates_added"] = added
        if removed:
            out["templates_removed"] = removed
        if not added and not removed:
            out["template_structure_changed"] = True
    if d["docnote_notes"]:
        out["docnote_notes"] = d["docnote_notes"]
    if d.get("alternative_changes"):
        out["alternative_changes"] = d["alternative_changes"]
    credited = mpplus_credits.entry_records(d.get("credit_records", ()), out)
    if credited:
        out["credits"] = [mpplus_credits.serialize(credit) for credit in credited]
    return out


def write_json(diffs, old_label, new_label, out_path):
    """Write the abstract diff data to a JSON file.

    ``old_label`` and ``new_label`` are ``mpplus_revisions.Revision.label`` pairs, and
    each side's key is named for its kind: ``old_rev`` or ``new_rev`` holds the commit
    hash of a stored release or legacy:<ref>, and ``old_tree`` or ``new_tree`` holds the
    git tree id of MAM-parsed/plus by which any other MAM-basics ref has been recorded
    since 2026-09-14. That is the day unpinned-latest.json's ``new_rev`` became
    ``new_tree``. On 2026-09-28 cb95915, the boundary between release 2026-09-17 and
    unpinned-latest, became a stored release, so 2026-09-17.json's ``new_tree`` became
    ``new_rev`` and unpinned-latest.json's ``old_tree`` became ``old_rev``.

    For text-changed diffs, includes narrowed word-level change pairs
    rather than full verse text. For structural diffs, includes the
    template names added/removed, preserving multiplicity; same-count
    structural diffs get template_structure_changed=true. Structural
    diffs that render as separate cards are serialized as separate JSON
    entries as well. Excludes the bulky old_ep / new_ep raw MAM-parsed-plus
    structures. An optional ``alternative_changes`` array records the recognized
    trivial-template qere and deḥi stress-helper alternatives independently of the
    selected text. Each entry has the current template family, one-based occurrence
    in that family within the verse, role, kind, and the actual old/new Scripture
    values. A qere pointing migration uses kind ``pointing-migration``; other
    changes to these alternatives use ``content``. An optional ``credits`` array
    lists the records of ``in/mam-change-log-credits.json`` that credit the entry,
    each as ``mpplus_credits.serialize`` writes it.

    A division-label entry, one per change to a verse's aliyah label or seder label,
    has the category ``division-label`` and, in place of the body fields, a
    ``label_change`` object: ``label``, ``aliyah`` or ``seder``; ``kind``,
    ``added``, ``removed``, ``changed`` or ``moved``; ``from``, the chapter and
    verse that a moved label left, for a moved label only; and ``old`` and
    ``new``, the label before and after, each null where the kind has none. A
    label is an aliyah label's ``מ:עלייה`` fields, as an object in the order
    ``mpplus_labels.ALIYAH_FIELD_KEYS`` gives, or a seder label's string. ``old``
    is null for an added label and ``new`` for a removed one, and a moved label's
    two are equal. It can have ``credits`` too.

    A break entry, one per verse whose section break, its column 0 without notes,
    changed, has the category ``section-break`` and, in place of the body fields, a
    ``break_change`` object: ``old`` and ``new``, the break before and after, each a
    list written as the current format of MAM-parsed/plus writes column 0, of
    ``"__"``, a plain space, and of templates, each with its ``tmpl_name`` and,
    for a template whose parameter 1 is a title, ``tmpl_params``; or null for a
    verse absent at that revision. ``mpplus_breaks`` says which templates a break
    holds. It can have ``credits`` too.
    """
    expanded = []
    for diff in diffs:
        if "label_change" in diff or "break_change" in diff:
            expanded.append(diff)
            continue
        if diff["text_changed"]:
            expanded.append(diff)
            continue
        split = split_structural_diff(diff)
        if split is not None:
            expanded.extend(split)
            continue
        expanded.append(diff)

    serialized = [_serialize_diff(d) for d in expanded]
    old_kind, old_id = old_label
    new_kind, new_id = new_label
    data = {
        f"old_{old_kind}": old_id,
        f"new_{new_kind}": new_id,
        "diff_count": len(serialized),
        "diffs": serialized,
    }
    data = provenance.with_json_provenance(data, __file__)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
