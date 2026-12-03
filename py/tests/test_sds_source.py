"""Check source-shaped SDS against MAM's schema and the projected edition."""

import json

from mb_cmn import bib_locales, template_names as names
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
