"""The doc-parts that are behind, which have no English: out/doc-notes-en-behind.json.

A doc-part finds its English by its verse and its exact Hebrew, so one whose Hebrew changes finds
none any more.  One that the data marks as untranslated (data.py) has none either.  Both are BEHIND.
The list has each one's Hebrew now, with the ``why`` of a mark, which says what the English waits for.
Beside it are the entries of its verse that no doc-part uses any more, which are as a rule its old
Hebrew and its English.  The generator of MAM-with-engdoc writes the list, so each refresh's diff
shows which English to revise.

A book that is not finished has only the count of its doc-parts that have no English.
"""

from collections import defaultdict

from doc_notes_en import data
from mb_cmn import file_io, paths

PATH = paths.repo_root() / "out" / "doc-notes-en-behind.json"


def item(book, doc_parts):
    """A book's item in the list, from its item in the data and its doc-parts."""
    entry_of = {(x["cv"], x["he"]): x for x in book["entries"]}
    wanted = {(x.cv, x.he) for x in doc_parts if x.he is not None}
    without = [(x.cv, x.he) for x in without_english(book, doc_parts)]
    unused = defaultdict(list)
    for key, entry in entry_of.items():
        if key not in wanted:
            unused[entry["cv"]].append(entry)
    listed = {"book": book["book"], "finished": book["finished"]}
    if book["finished"] is None:
        listed["without_english"] = len(without)
    else:
        listed["behind"] = [
            _behind(cv, he, entry_of.get((cv, he)), unused.get(cv, []))
            for cv, he in without
        ]
    verses_behind = {cv for cv, _he in without} if book["finished"] else set()
    # An entry whose doc-part is gone altogether, to be taken out of the data.
    listed["unused_elsewhere"] = [
        entry
        for cv, entries in unused.items()
        if cv not in verses_behind
        for entry in entries
    ]
    return listed


def _behind(cv, hebrew, mark, unused):
    why = {} if mark is None else {"why": mark["why"]}
    return {"cv": cv, "he_now": hebrew, **why, "unused": unused}


def write(items, generator_file):
    """Write the list of every book's item."""
    file_io.json_dump_to_file_path({"books": items}, str(PATH), generator_file)


def without_english(book, doc_parts):
    """The doc-parts of a book that have no English, each verse and Hebrew once, in order."""
    english = data.with_english(book["entries"])
    wanted = {(x.cv, x.he): x for x in doc_parts if x.he is not None}
    return [doc_part for key, doc_part in wanted.items() if key not in english]
