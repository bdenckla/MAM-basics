"""The English of MAM's doc-notes as data: the files of MAM-doc-notes-en/.

MAM-doc-notes-en/README.md describes the format.  There is one file for each file of
MAM-parsed/plus/, under the same name, and a missing one raises.

An entry whose English is None MARKS its doc-part as untranslated, and its ``why`` says what the
English waits for.  Such a doc-part has no English, for with_english and for all that use it.
"""

import json

from mb_cmn import bib_locales as tbn
from mb_cmn import file_io, paths

SCHEMA = "mam-doc-notes-en-v1"
_KEYS = ("cv", "he", "en", "why")
DIR = paths.repo_root() / "MAM-doc-notes-en"


def path_for(bk24id):
    """The path of the file that has a book, by its name among the 24."""
    name = f"{tbn.ordered_short_dash_full_24(bk24id)}.json"
    return DIR / name


def read_file(bk24id):
    """A file's contents: its schema and its books, each with its finished date and entries."""
    contents = json.loads(path_for(bk24id).read_text(encoding="utf-8"))
    if contents["schema"] != SCHEMA:
        raise ValueError(f"{path_for(bk24id)}: the schema {contents['schema']!r}")
    return contents


def read_book(bk39id):
    """A book's item: its name, the date on which it was finished or None, and its entries."""
    books = read_file(tbn.bk24id(bk39id))["book39s"]
    (book,) = (x for x in books if x["book"] == bk39id)
    return book


def write_book(book):
    """Write a book's item in place of the one that its file has."""
    bk24id = tbn.bk24id(book["book"])
    contents = read_file(bk24id)
    contents["book39s"] = [
        book if x["book"] == book["book"] else x for x in contents["book39s"]
    ]
    write_file(bk24id, contents)


def write_file(bk24id, contents):
    """Write a file in its canonical form."""
    text = canonical_text(contents)
    file_io.with_tmp_openw(str(path_for(bk24id)), {}, lambda fp: fp.write(text))


def empty_contents(bk24id):
    """The contents of a file with no English yet."""
    books = [
        {"book": bk39id, "finished": None, "entries": []}
        for bk39id in tbn.bk39ids_of_bk24(bk24id)
    ]
    return {"schema": SCHEMA, "book39s": books}


def canonical_text(contents):
    """The one text that a file with these contents may have: an entry on each line."""
    lines = ["{", f'  "schema": {_json(contents["schema"])},', '  "book39s": [']
    for book in contents["book39s"]:
        lines.append("    {")
        lines.append(f'      "book": {_json(book["book"])},')
        lines.append(f'      "finished": {_json(book["finished"])},')
        entries = [
            f"        {_json({k: entry[k] for k in _KEYS if k in entry})}"
            for entry in book["entries"]
        ]
        if entries:
            lines.append('      "entries": [')
            lines.append(",\n".join(entries))
            lines.append("      ]")
        else:
            lines.append('      "entries": []')
        lines.append("    }" if book is contents["book39s"][-1] else "    },")
    return "\n".join([*lines, "  ]", "}", ""])


def with_english(entries):
    """The entries that have English, by verse and Hebrew: all but the marks."""
    return {(x["cv"], x["he"]): x for x in entries if x["en"] is not None}


def with_entries(book, doc_parts, added):
    """A book's item with entries added or replaced, in the order of its doc-parts.

    added has each new entry by its verse and Hebrew.  An entry that no doc-part uses stays only
    while a doc-part of its verse has no English, since it is as a rule that one's old English.
    """
    entries = {(x["cv"], x["he"]): x for x in book["entries"]} | added
    translated = with_english(entries.values())
    order = {}
    for doc_part in doc_parts:
        if doc_part.he is not None:
            order.setdefault((doc_part.cv, doc_part.he), len(order))
    lacking = {cv for cv, hebrew in order if (cv, hebrew) not in translated}
    keys = sorted(
        (key for key in entries if key in order or key[0] in lacking),
        key=lambda key: (verse_order(key[0]), order.get(key, len(order))),
    )
    return {**book, "entries": [entries[key] for key in keys]}


def verse_order(cv):
    """A verse such as 1:2 as a pair of numbers, which sorts as the verses do."""
    chapter, verse = cv.split(":")
    return int(chapter), int(verse)


def _json(value):
    return json.dumps(value, ensure_ascii=False)
