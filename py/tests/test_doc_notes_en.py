"""The English of MAM's doc-notes, MAM-doc-notes-en/, against its Hebrew.

The checks are those of py/doc_notes_en/checks.py, which its docstring lists.  A doc-part whose
Hebrew has changed since it was translated is no failure: out/doc-notes-en-behind.json lists it.
"""

from doc_notes_en import checks, data
from mb_cmn import bib_locales as tbn


def test_the_english_agrees_with_its_hebrew():
    problems = checks.problems()
    assert not problems, "\n".join(problems)


def test_the_files_are_those_of_the_books():
    expected = {data.path_for(x).name for x in tbn.ALL_BK24_IDS}
    found = {x.name for x in data.path_for(tbn.ALL_BK24_IDS[0]).parent.glob("*.json")}
    assert found == expected
