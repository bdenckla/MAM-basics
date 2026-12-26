"""A book's facing sheet: each doc-note's verse and lemma, and each doc-part's Hebrew and English.

A person or a sub-agent drafts from the sheet and proofreads from it.  Each doc-part that needs an
entry has a number, the same for two that share a verse and a Hebrew, and the sheet lists the
pointed quotations of its Hebrew by their slots (fill.py).

A DRAFT is a JSON object with the English of some doc-parts by their numbers in the sheet, or, for
an entry with a ``why``, an object with ``en`` and ``why``.  With a null ``en``, the entry marks its
doc-part as untranslated (data.py).
"""

import json

from doc_notes_en import data, fill
from mb_cmn import paths


def path_for(bk39id):
    """Where a book's sheet goes, which Git ignores."""
    return paths.repo_root() / ".novc" / "doc-notes-en" / f"{bk39id}-sheet.txt"


def numbers(doc_parts):
    """The number of each verse and Hebrew that needs an entry."""
    keys = dict.fromkeys((x.cv, x.he) for x in doc_parts if x.he is not None)
    return {key: number for number, key in enumerate(keys, 1)}


def text(book, doc_parts):
    """The sheet of a book, from its item in the data and its doc-parts."""
    number_of = numbers(doc_parts)
    entries = {(x["cv"], x["he"]): x for x in book["entries"]}
    lines = [f"{book['book']}: {len(number_of)} doc-parts to translate"]
    for doc_part in doc_parts:
        if doc_part.index == 0:
            lines += ["", f"== {doc_part.cv}, on {doc_part.lemma}"]
        if doc_part.he is None:
            lines.append(f"  (the edition's own) {doc_part.own_english}")
            continue
        key = doc_part.cv, doc_part.he
        lines.append(f"[{number_of[key]}] {doc_part.he}")
        for slot, quoted in enumerate(fill.quotations(doc_part.he), 1):
            lines.append(f"      @{slot} is {quoted}")
        entry = entries.get(key)
        english = entry["en"] if entry else None
        lines.append(f"      EN: {'(none)' if english is None else english}")
        if entry and "why" in entry:
            lines.append(f"      WHY: {entry['why']}")
    return "\n".join([*lines, ""])


def entries_from_draft(path, doc_parts):
    """The entries of a draft, by verse and Hebrew, with the quotations in their slots."""
    key_of = {number: key for key, number in numbers(doc_parts).items()}
    added = {}
    for number, given in json.loads(path.read_text(encoding="utf-8")).items():
        cv, hebrew = key_of[int(number)]
        given = given if isinstance(given, dict) else {"en": given}
        entry = {"cv": cv, "he": hebrew, **given}
        if entry["en"] is not None:
            entry["en"] = fill.without_slots(entry["en"], fill.quotations(hebrew))
        added[cv, hebrew] = entry
    return added


def write(bk39id, doc_parts):
    """Write a book's sheet, and return its path."""
    path = path_for(bk39id)
    path.parent.mkdir(parents=True, exist_ok=True)
    contents = text(data.read_book(bk39id), doc_parts)
    path.write_text(contents, encoding="utf-8", newline="\n")
    return path
