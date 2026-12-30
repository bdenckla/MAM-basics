"""The tables of MAM-doc-notes-en/tables/: what the constructs of the English stand for, as JSON.

With them and the README's account of the constructs, a program in any language can show the data's
English with its hovers.  They have each term that the data uses, each siglum as the data writes it,
the two signs, and the phrases that have a hover.  Each comes from the function or the table that
the site's pages use, so the tables and the pages cannot disagree.

They are in a folder of their own because each JSON file beside the README has the name of a file of
MAM-parsed/plus/.
"""

import json

from doc_notes_en import data
from mam_intro import terms
from mb_cmn import bib_locales as tbn
from mb_cmn import file_io, paths, provenance
from mb_misc import doc_note_english, printed_tradition

DIR = data.DIR / "tables"
_GENERATOR = paths.repo_root() / "py" / "main_doc_notes_en.py"
_COMMAND = "py/main_doc_notes_en.py tables"
_PHRASE = "the printed tradition"


def write():
    """Write the tables, and return the names of those that this changed."""
    changed = [
        (DIR / name, text)
        for name, text in _texts().items()
        if not _has_text(DIR / name, text)
    ]
    for path, text in changed:
        _write(path, text)
    return [path.name for path, _text in changed]


def problems():
    """A line for each table that is not what write() makes, and for each other file there."""
    try:
        texts = _texts()
    except (KeyError, ValueError) as error:
        return [f"the tables cannot be made: {error}"]
    stale = [name for name, text in texts.items() if not _has_text(DIR / name, text)]
    others = sorted(x.name for x in DIR.glob("*") if x.name not in texts)
    return [
        *(f"tables/{x} is not what `{_COMMAND}` writes" for x in stale),
        *(f"tables/{x} is not a table" for x in others),
    ]


def _texts():
    """The text of each table, by the name of its file."""
    used_terms, used_sigla = set(), set()
    for bk24id in tbn.ALL_BK24_IDS:
        for book in data.read_file(bk24id)["book39s"]:
            for entry in data.with_english(book["entries"]).values():
                its_terms, its_sigla = doc_note_english.terms_and_sigla(entry["en"])
                used_terms |= its_terms
                used_sigla |= its_sigla
    items = {
        "terms": {x: _term(x) for x in used_terms},
        "sigla": {x: _siglum(x) for x in used_sigla},
        "signs": _hovers(doc_note_english.SIGNS),
        "phrases": {
            _PHRASE: _phrase(_PHRASE),
            **_hovers(doc_note_english.TRANSCRIPTIONS),
        },
    }
    return {f"{name}.json": _text(name, items[name]) for name in items}


def _term(key):
    names = {"he": terms.HEBREW[key], "transliteration": terms.romanized(key)}
    if key in terms.EXPLANATIONS:
        return {**names, "en": terms.EXPLANATIONS[key]}
    return names


def _siglum(siglum):
    hebrew, english = doc_note_english.hovers(siglum)
    return {"he": hebrew, "en": english}


def _phrase(phrase):
    (explained,) = printed_tradition.explain(phrase)
    return {"en": explained["attr"]["title"]}


def _hovers(table):
    return {x: {"en": hover} for x, hover in table.items()}


def _text(name, items):
    rows = [f"    {_json(key)}: {_json(items[key])}" for key in sorted(items)]
    lines = [
        "{",
        f'  "provenance": {_json(provenance.generated_by_text(str(_GENERATOR)))},',
        f'  "schema": {_json(f"mam-doc-notes-en-{name}-v1")},',
        f"  {_json(name)}: {{",
        ",\n".join(rows),
        "  }",
        "}",
        "",
    ]
    return "\n".join(lines)


def _json(value):
    return json.dumps(value, ensure_ascii=False)


def _has_text(path, text):
    return path.is_file() and path.read_bytes() == text.encode("utf-8")


def _write(path, text):
    file_io.with_tmp_openw(str(path), {}, lambda out_fp: out_fp.write(text))
