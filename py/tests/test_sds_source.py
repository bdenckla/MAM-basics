"""Check source-shaped SDS against MAM's schema and the projected edition.

The sidecar's files are checked against MAM-parsed plus's, name by name and book
by book.

The JavaScript client's copy of the template table is read from js/sds.mjs as
text, so that the suite needs no JavaScript runtime.
"""

import json
import re

from mb_cmn import bib_locales, mam_bknas_and_std_bknas, paths
from mb_cmn import template_names as names
from mb_cmn.minirow import MinirowExt
from mpplus import mpplus_slh_words
from phonetic_mam import mam_projection, sds, sheva_dagesh_sidecar, source_sidecar


def test_portable_source_schema_tracks_mam_parsed_plus():
    schema = {
        name: (
            frozenset(keys),
            frozenset(keys) | set(sds._SOURCE_OPTIONAL_PARAMS.get(name, ())),
        )
        for name, keys in sds._SOURCE_REQUIRED_PARAMS.items()
    }
    assert schema == names.CURRENT_PLUS_PARAM_POLICY
    assert schema.keys() == (
        sds._SOURCE_TEXT_FIELDS.keys()
        | sds._SOURCE_BOUNDARIES
        | set(sds._SOURCE_COPIES)
        | {"קרי ולא כתיב", names.SLH_WORD}
    )
    assert sds._SOURCE_BOOKS == frozenset(bib_locales.ALL_BK39_IDS)


_JS_TOKEN = re.compile(
    r'(?P<space>\s+)|(?P<string>"(?:[^"\\\n]|\\.)*")|(?P<spread>\.\.\.)'
    r"|(?P<name>[A-Za-z_][A-Za-z0-9_]*)|(?P<punct>[\[\]{}:,])"
)
_JS_CONSTANT = re.compile(
    r'^const ([A-Z_]+) = ("(?:[^"\\\n]|\\.)*"|\[[^\]\n]*\]);(?:\s*//.*)?$', re.M
)


def _js_tokens(text):
    tokens, position = [], 0
    while position < len(text):
        match = _JS_TOKEN.match(text, position)
        assert match, f"js/sds.mjs: unreadable text {text[position:position + 40]!r}"
        position = match.end()
        if match.lastgroup != "space":
            tokens.append((match.lastgroup, match.group()))
    return tokens


def _js_value(tokens, constants):
    """Read one string, constant, array or object literal from the tokens."""
    kind, text = tokens.pop(0)
    if kind == "string":
        return json.loads(text)
    if kind == "name":
        assert text in constants, f"js/sds.mjs: unread constant {text}"
        return constants[text]
    closing = {"[": "]", "{": "}"}.get(text)
    assert closing, f"js/sds.mjs: unexpected {text!r}"
    items, record = [], {}
    while tokens[0][1] != closing:
        if closing == "}":
            key_kind, key = tokens.pop(0)
            assert key_kind == "name" and tokens.pop(0)[1] == ":", "bad object key"
            record[key] = _js_value(tokens, constants)
        elif tokens[0][0] == "spread":
            tokens.pop(0)
            items.extend(_js_value(tokens, constants))
        else:
            items.append(_js_value(tokens, constants))
        if tokens[0][1] == ",":
            tokens.pop(0)
    tokens.pop(0)
    return record if closing == "}" else items


def _js_arguments(text, constants):
    tokens, values = _js_tokens(text), []
    while tokens:
        values.append(_js_value(tokens, constants))
        if tokens:
            assert tokens.pop(0)[1] == ",", "js/sds.mjs: unreadable argument list"
    return values


def _js_template_table():
    """Each template's required and allowed parameters, role and Scripture fields."""
    source = (paths.repo_root() / "js/sds.mjs").read_text(encoding="utf-8")
    constants = {
        name: _js_arguments(value, {})[0]
        for name, value in _JS_CONSTANT.findall(source)
    }
    books = re.search(r"^const BOOKS = new Set\((\[.*?\])\);$", source, re.M | re.S)
    assert books, "js/sds.mjs: no book set"
    table = {}
    for call in re.findall(r"^defineTemplates\((.*?)\);$", source, re.M | re.S):
        template_names, required, role, *options = _js_arguments(call, constants)
        assert len(options) <= 1, "js/sds.mjs: unexpected template argument"
        option = options[0] if options else {}
        assert set(option) <= {"optional", "fields"}, "js/sds.mjs: unknown option"
        for name in template_names:
            assert name not in table, f"js/sds.mjs: {name} defined twice"
            table[name] = (
                frozenset(required),
                frozenset(required) | frozenset(option.get("optional", ())),
                role,
                tuple(option.get("fields", ())),
            )
    return table, frozenset(_js_arguments(books.group(1), constants)[0])


def test_javascript_source_schema_tracks_mam_parsed_plus():
    table, books = _js_template_table()
    assert table, "js/sds.mjs: missing or empty template table"
    assert {
        name: (required, allowed) for name, (required, allowed, _, _) in table.items()
    } == names.CURRENT_PLUS_PARAM_POLICY
    roles = {
        **{
            name: ("text" if len(fields) == 1 else "choice", fields)
            for name, fields in sds._SOURCE_TEXT_FIELDS.items()
        },
        **dict.fromkeys(sds._SOURCE_BOUNDARIES, ("boundary", ())),
        **dict.fromkeys(sds._SOURCE_COPIES, ("copy", ())),
        sds._QERE_ONLY: ("qere-only", ()),
        sds._SPECIAL_LETTER: ("special-letter", ()),
    }
    assert {name: (role, fields) for name, (_, _, role, fields) in table.items()} == (
        roles
    )
    assert books == frozenset(bib_locales.ALL_BK39_IDS)


def _unchanged(left, right):
    assert left == right


def _text_inverse(generic, marked):
    assert len(generic) == len(marked)
    assert all(a == b or a == sds.fold(b) for a, b in zip(generic, marked, strict=True))


def _copy_text(value):
    if isinstance(value, str):
        return value
    (value,) = value
    return value


def _verify_inverse(generic, marked):
    assert type(generic) is type(marked)
    if isinstance(generic, str):
        _text_inverse(generic, marked)
        return
    if isinstance(generic, list):
        for a, b in zip(generic, marked, strict=True):
            _verify_inverse(a, b)
        return
    assert generic.keys() == marked.keys()
    assert generic["tmpl_name"] == marked["tmpl_name"]
    fields = names.validate_current_plus_template(generic)
    supplied = names.validate_current_plus_template(marked)
    assert fields.keys() == supplied.keys()
    name = generic["tmpl_name"]
    if name == names.DUAL_CANTILLATION:
        active = {"א", "ב"}
    elif name == names.QAMATS_VARIANT:
        active = {"ד", "ס"}
    elif name in names.STRESS_HELPER_TMPL_NAMES | {"קרי ולא כתיב"}:
        active = {"1", "2"}
    elif name in names.STD_KQ_TMPL_NAMES:
        active = {"2"}
    elif name == names.TRIVIAL_QERE:
        active = {"1", "3"}
    elif name == names.SLH_WORD:
        active = {"1", "2"}
    elif name in names.IN_WORD_TMPL_NAMES | {
        names.SILLUQ_BEFORE_METEG,
        names.SCRDFF_TAR,
        "נוסח",
        "מודגש",
        "מ:סיום בטוב",
    }:
        active = {"1"}
    else:
        active = set()
    for key, value in fields.items():
        compare = _verify_inverse if key in active else _unchanged
        compare(value, supplied[key])
    if name == "קרי ולא כתיב":
        assert _copy_text(supplied["1"]) == "[" + _copy_text(supplied["2"]) + "]"
    if name == names.SLH_WORD:
        interrupted = supplied["1"]
        if not isinstance(interrupted, list):
            interrupted = [interrupted]
        assert mpplus_slh_words._flatten_targ(interrupted) == _copy_text(supplied["2"])


def test_source_sidecar_files_pair_with_mam_parsed_plus():
    """Each sidecar file has a MAM-parsed-plus file's name and its books, in order."""
    plus = paths.mam_parsed_plus_dir()
    sidecar = source_sidecar.source_directory()
    file_names = sorted(path.name for path in plus.glob("*.json"))
    assert len(file_names) == len(bib_locales.ALL_BK24_IDS)
    assert sorted(path.name for path in sidecar.glob("*.json")) == file_names
    for name in file_names:
        plus_books = [
            mam_bknas_and_std_bknas.MAM_HBNP_TO_BK39ID[
                group["book24_name"], group["sub_book_name"]
            ]
            for group in json.loads((plus / name).read_text(encoding="utf-8"))[
                "book39s"
            ]
        ]
        sidecar_books = [
            group["book"]
            for group in json.loads((sidecar / name).read_text(encoding="utf-8"))[
                "book39s"
            ]
        ]
        assert sidecar_books == plus_books, name


def _projected_verses():
    for _, _, marked in sheva_dagesh_sidecar.iter_checked_books(apply_marks=True):
        yield from marked


def test_source_decoder_preserves_raw_verses_and_matches_projected_edition():
    checked = 0
    for (raw, bundle), (bcvt, generic, expected, _) in zip(
        source_sidecar.iter_verses(), _projected_verses(), strict=True
    ):
        book, chapter, verse = bib_locales.bcvt_get_bcv_triple(bcvt)
        assert (raw["book"], raw["chapter"], raw["verse"]) == (book, chapter, verse)
        before = json.dumps(raw, ensure_ascii=False)
        result = sds.apply_sds(raw, bundle)
        assert json.dumps(raw, ensure_ascii=False) == before
        assert {k: v for k, v in raw.items() if k != "row"} == {
            k: v for k, v in result.items() if k != "row"
        }
        assert raw["row"][:2] == result["row"][:2]
        _verify_inverse(raw["row"][2], result["row"][2])
        if not bib_locales.has_dualcant(bcvt):
            row = MinirowExt(*(tuple(c) for c in result["row"]), ())
            reprojected, _ = mam_projection.project_verse(bcvt, row)
            assert reprojected == expected, (bcvt, generic, reprojected, expected)
            checked += 1
    assert checked
