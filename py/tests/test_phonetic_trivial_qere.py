"""Compare both pointed parameters of each trivial ketiv/qere in Phonetic MAM."""

from mb_cmn import bib_locales, hebrew_letters, template_names, ws_tmpl2
from mb_cmn.minirow import MinirowExt
from phonetic_mam import display_input, display_schema, mam_projection, sds
from phonetic_mam import source_sidecar

_TRIVIAL = template_names.TRIVIAL_QERE
_DUAL = template_names.DUAL_CANTILLATION
_HELPERS = template_names.STRESS_HELPER_TMPL_NAMES
_POINTED = ("1", "3")

# Follow Phonetic MAM's Scripture projection, also visiting both pointed
# ketiv/qere and stress-helper parameters and each qamats and cantillation.
_SCRIPTURE_PARAMS = {
    **{name: (key,) for name, key in mam_projection._KEPT_PARAMS.items()},
    **dict.fromkeys(_HELPERS, ("1", "2")),
    _TRIVIAL: _POINTED,
    _DUAL: (mam_projection.COMBINED, *mam_projection.CANTILLATIONS),
    template_names.QAMATS_VARIANT: ("ד", "ס"),
    template_names.SILLUQ_BEFORE_METEG: ("1",),
    "קרי ולא כתיב": ("1",),
}
_NO_SCRIPTURE_PARAMS = (
    mam_projection._LAYOUT.keys()
    | mam_projection._DROP
    | mam_projection._SPACE_IF_NONFINAL
    | {
        "כתיב ולא קרי",
        "מ:לגרמיה-2",
        "מ:מקף אפור",
        "מ:סיום בטוב",
        "מ:עלייה",
        "מ:פסוק",
        "מ:פסק",
        "מ:קישור בהערה",
        "מ:קישור פנימי בהערה",
        "מודגש",
        "צבע גופן",
        "ר0",
        "ר2",
        "ר3",
        "ש",
    }
)

# Issue 382 follows these three pairs whose transliterations distinguish ḥiriq
# qatan and ḥiriq gadol. Each allowance requires the exact pointed pair and difference.
_PENDING = {
    ("Jeremiah", 51, 9): (("רִפִּ֤אֿנוּ", "רִפִּ֤ינוּ"), ("rip.!pi.nu", "rip.!pI.nu")),
    ("Ezekiel", 27, 6): (
        ("כִּתִּיִּֽם", "כִּתִּיִּֽים"),
        ("kit.tiy.!yim", "kit.tiy.!yIm"),
    ),
    ("Psalms", 18, 51): (("מַגְדִּל֮", "מַגְדִּיל֮"), ("mag.!dil", "mag.!dIl")),
}


def _trivial_pairs(value, path, strand=None):
    if isinstance(value, str):
        return
    if isinstance(value, list):
        for index, child in enumerate(value):
            yield from _trivial_pairs(child, (*path, index), strand)
        return

    params = template_names.validate_current_plus_template(value)
    name = ws_tmpl2.template_name(value)
    if name == _TRIVIAL:
        yield path, strand
    if name in _NO_SCRIPTURE_PARAMS:
        return
    for key in _SCRIPTURE_PARAMS[name]:
        yield from _trivial_pairs(
            params[key], (*path, key), key if name == _DUAL else strand
        )


def _at_path(row, path):
    node = row
    for part in path:
        node = node[part] if isinstance(part, int) else node["tmpl_params"][part]
    return node


def _select_pointed(value, path, pointed):
    """Select one pointed parameter and keep the ancestors that put it in context."""
    if isinstance(value, list):
        index, *rest = path
        result = value.copy()
        result[index] = _select_pointed(value[index], rest, pointed)
        return result

    name = ws_tmpl2.template_name(value)
    params = value["tmpl_params"].copy()
    if not path:
        assert name == _TRIVIAL
        params["1"] = params[pointed]
    else:
        key, *rest = path
        selected = _select_pointed(params[key], rest, pointed)
        params[key] = selected
        if name in _HELPERS:
            params["2"] = selected
        elif name == _TRIVIAL:
            params["1"] = selected
    return {**value, "tmpl_params": params}


def _cantillations(bcvt, strand):
    if strand == mam_projection.COMBINED:
        # The sidecar marks the two individual strands. An occurrence in the
        # combined text needs a correspondence to its atoms in both strands.
        raise AssertionError("trivial pair in combined text needs strand alignment")
    if bib_locales.has_dualcant(bcvt):
        return (strand,) if strand else mam_projection.CANTILLATIONS
    assert strand is None, "dual template outside a verse with two cantillations"
    return (mam_projection.COMBINED,)


def _project(bcvt, row, cantillation):
    minirow = MinirowExt(*(tuple(cell) for cell in row), ())
    return mam_projection.project_verse(bcvt, minirow, cantillation=cantillation)


def _require_pointed_text(bcvt, node, pointed, cantillation):
    candidate = ws_tmpl2.template_param_val(node, pointed)
    projected, _ = _project(bcvt, ((), (), candidate), cantillation)
    texts = []
    for element in projected["elements"]:
        kind = element["kind"]
        if kind == "text":
            texts.append(element["text"])
        else:
            assert kind == "qamats", f"unexpected pointed parameter element {kind!r}"
            texts.extend((element["first"], element["second"]))
    assert texts and all(
        map(hebrew_letters.letters, texts)
    ), f"pointed parameter {pointed} requires Hebrew text in every alternative"


def _transcriptions(elements, prefix=()):
    for index, element in enumerate(elements):
        path = (*prefix, index + 1)
        kind = element["kind"]
        if kind == "word":
            transcriptions = element["transcriptions"]
            assert transcriptions.keys() == set(display_schema.PRONUNCIATIONS), path
            yield path, tuple(
                transcriptions[key] for key in display_schema.PRONUNCIATIONS
            )
        elif kind == "qamats":
            for key, label in (("first", "qamats-dal"), ("second", "qamats-sam")):
                yield from _transcriptions(element[key], (*path, label))
        else:
            assert kind == "layout", (path, kind)


def _calculate(bcvt, row, path, node, pointed, cantillation):
    _require_pointed_text(bcvt, node, pointed, cantillation)
    verse, annotations = _project(
        bcvt, _select_pointed(row, path, pointed), cantillation
    )
    notes = [{**note, "text": sds.fold(note["text"])} for note in annotations]
    # A single strand already has its own marks and chanted word boundaries.
    display = display_input.build_book(bcvt[1], [(bcvt, verse, notes)], {})
    return dict(_transcriptions(display["verses"][0]["elements"]))


def _differences(bcvt, row, path, node, cantillation):
    ketiv, qere = (
        _calculate(bcvt, row, path, node, key, cantillation) for key in _POINTED
    )
    assert ketiv and ketiv.keys() == qere.keys(), (
        f"different chanted word positions for pointed ketiv {tuple(ketiv)} "
        f"and pointed qere {tuple(qere)}"
    )
    return {
        position: (text, qere[position])
        for position, text in ketiv.items()
        if text != qere[position]
    }


def _pending_difference(bcv, raw_node, differences):
    if bcv not in _PENDING or len(differences) != 1:
        return False
    expected_params, (ketiv, qere) = _PENDING[bcv]
    position, values = next(iter(differences.items()))
    if len(position) != 1 or values != ((ketiv, ketiv), (qere, qere)):
        return False
    return tuple(
        ws_tmpl2.template_param_val(raw_node, key) for key in _POINTED
    ) == tuple([text] for text in expected_params)


def _compare_pair(bcv, raw_row, row, path, strand):
    bcvt = bib_locales.mk_bcvtmam(*bcv)
    location = f"{bcv[0]} {bcv[1]}:{bcv[2]} template path {path!r}"
    label = strand
    try:
        node = _at_path(row, path)
        for cantillation in _cantillations(bcvt, strand):
            label = {"א": "cant-alef", "ב": "cant-bet"}.get(
                cantillation, "single cantillation"
            )
            differences = _differences(bcvt, row, path, node, cantillation)
            if not differences:
                continue
            if not bib_locales.has_dualcant(bcvt) and _pending_difference(
                bcv, _at_path(raw_row, path), differences
            ):
                continue
            yield (
                f"{location} ({label}): pointed ketiv and qere "
                f"(Sephardic, Ashkenazic) differ at {differences!r}"
            )
    except Exception as exc:
        exc.add_note(f"{location} ({label})" if label else location)
        raise


def _verse_pairs(bcv, row):
    for column, label in ((0, "C"), (2, "E")):
        try:
            yield from _trivial_pairs(row[column], (column,))
        except Exception as exc:
            exc.add_note(f"{bcv[0]} {bcv[1]}:{bcv[2]} column {label}")
            raise


def test_phonetic_trivial_qere_invariance():
    assert (
        set(_SCRIPTURE_PARAMS) | _NO_SCRIPTURE_PARAMS
        == template_names.CURRENT_PLUS_TMPL_NAMES
    )
    assert not set(_SCRIPTURE_PARAMS) & _NO_SCRIPTURE_PARAMS
    failures = []
    found_pair = False
    for raw, bundle in source_sidecar.iter_verses():
        bcv = raw["book"], raw["chapter"], raw["verse"]
        if pairs := tuple(_verse_pairs(bcv, raw["row"])):
            found_pair = True
            row = sds.apply_sds(raw, bundle)["row"]
            for path, strand in pairs:
                failures.extend(_compare_pair(bcv, raw["row"], row, path, strand))
    assert found_pair, "MAM-parsed plus supplied no trivial ketiv/qere pairs"
    assert not failures, "\n".join(failures)
