"""Compare renumbering with the verse contents in the three MAM-simple editions."""

import json

import pytest

from mb_cmn import bib_locales as tbn, mam_simple_json, paths
from mb_cmn.mam_simple_book_group import resolve_book_group_path
from mb_misc import osis_book_abbrevs
from py_misc import vtrad

_BOOK_GROUPS = [
    group["bkg-name"] for group in osis_book_abbrevs.bk24_bkgs(tbn.ALL_BK39_IDS)
]


def _contents_by_label(book_group, tradition):
    path = resolve_book_group_path(
        paths.repo_root() / "MAM-simple",
        fmt="json",
        vtrad=tradition.removeprefix("vt"),
        stems=(book_group,),
    )
    root = mam_simple_json.read_book_group(path)
    assert tradition in root["versification-tradition"].split(","), path
    contents = {}
    for verse in mam_simple_json.verses(root):
        label = verse["osisID"]
        assert label not in contents, (path, label)
        if verse.get("contents-corresponds-to") == "no verse in MAM":
            contents[label] = None
        else:
            # The source label keeps repeated text in different verses distinct.
            contents[label] = (
                verse.get("osisID-of-MAM-src", label),
                verse.get("text"),
                json.dumps(verse.get("contents"), sort_keys=True),
            )
    assert contents, path
    return contents


def _bcvt(label, tradition):
    return tbn.mk_bcvtxxx(*osis_book_abbrevs.get_bcv_from_osis_id(label), tradition)


def _renumbered_or_none(bcvt, target):
    try:
        return vtrad.renumbered(bcvt, target)
    except ValueError:
        return None


@pytest.mark.parametrize("book_group", _BOOK_GROUPS)
def test_renumbering_matches_mam_simple_contents(book_group):
    editions = {vt: _contents_by_label(book_group, vt) for vt in tbn.ALL_VTRADS}
    for target, target_contents in editions.items():
        equivalent = {
            content: _bcvt(label, target)
            for label, content in target_contents.items()
            if content is not None
        }
        assert len(equivalent) == sum(c is not None for c in target_contents.values())
        for source, source_contents in editions.items():
            # Include labels that MAM uses and the source edition leaves unused.
            for label in sorted(source_contents.keys() | editions[tbn.VT_MAM].keys()):
                expected = equivalent.get(source_contents.get(label))
                actual = _renumbered_or_none(_bcvt(label, source), target)
                assert actual == expected, (label, source, target)
