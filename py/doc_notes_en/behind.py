"""The doc-parts whose Hebrew has changed since they were translated: out/doc-notes-en-behind.json.

A doc-part finds its English by its verse and its exact Hebrew, so one whose Hebrew changes finds
none any more, and is BEHIND.  The list has each one's Hebrew now, and beside it the entries of its
verse that no doc-part uses any more, which are as a rule its old Hebrew and its English.  The
generator of MAM-with-engdoc writes the list, so each refresh's diff shows which English to revise.

A book that is not finished has only the count of its doc-parts that have no English.
"""

from collections import defaultdict

from mb_cmn import file_io, paths

PATH = paths.repo_root() / "out" / "doc-notes-en-behind.json"


def item(book, doc_parts):
    """A book's item in the list, from its item in the data and its doc-parts."""
    english = {(x["cv"], x["he"]): x for x in book["entries"]}
    wanted = dict.fromkeys((x.cv, x.he) for x in doc_parts if x.he is not None)
    without = [key for key in wanted if key not in english]
    unused = defaultdict(list)
    for key, entry in english.items():
        if key not in wanted:
            unused[entry["cv"]].append(entry)
    listed = {"book": book["book"], "finished": book["finished"]}
    if book["finished"] is None:
        listed["without_english"] = len(without)
    else:
        listed["behind"] = [
            {"cv": cv, "he_now": he, "unused": unused.get(cv, [])} for cv, he in without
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


def write(items, generator_file):
    """Write the list of every book's item."""
    file_io.json_dump_to_file_path({"books": items}, str(PATH), generator_file)


def without_english(book, doc_parts):
    """The doc-parts of a book that have no English, each verse and Hebrew once, in order."""
    english = {(x["cv"], x["he"]) for x in book["entries"]}
    wanted = {(x.cv, x.he): x for x in doc_parts if x.he is not None}
    return [doc_part for key, doc_part in wanted.items() if key not in english]
