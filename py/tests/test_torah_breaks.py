"""Check the tracked sidecar against the current MAM Torah."""

from dataclasses import replace
from functools import cache
from itertools import chain

from torah_breaks.projection import Gap, read_torah
from torah_breaks.sidecar import (
    MAM_PETUHAH,
    SEPHARDIC_ASHKENAZIC,
    YEMENITE,
    load_layouts,
)


@cache
def _layouts():
    return load_layouts()


def test_layouts_reconstruct_mam_in_order():
    mam = read_torah()
    exclusions = {
        SEPHARDIC_ASHKENAZIC: (3, 7, 22, 1),
        YEMENITE: (3, 7, 28, 1),
        MAM_PETUHAH: None,
    }
    layouts = _layouts()
    assert layouts.keys() == exclusions.keys()
    for name, lines in layouts.items():
        assert lines, name
        for reading, expected in mam.items():
            rows = [
                tuple(
                    token
                    for group in line.groups
                    for fragment in group
                    for token in getattr(fragment, reading)
                )
                for line in lines
            ]
            adjusted = [
                (
                    replace(
                        token,
                        before=tuple(
                            piece for piece in token.before if piece is not Gap.PETUHAH
                        ),
                    )
                    if token.address == exclusions[name]
                    else token
                )
                for token in expected
            ]
            assert list(chain.from_iterable(rows)) == adjusted, (name, reading)
            for line, tokens in zip(lines, rows, strict=True):
                if tokens:
                    assert tokens[0].address[0] == tokens[-1].address[0], (
                        name,
                        reading,
                        line.column,
                        line.number,
                    )


def test_leviticus_reflow_stays_within_its_line_ranges():
    layouts = _layouts()
    sephardic_ashkenazic = layouts[SEPHARDIC_ASHKENAZIC]
    yemenite = layouts[YEMENITE]
    mam = layouts[MAM_PETUHAH]

    def common_lines(lines):
        return tuple(
            line
            for line in lines
            if not (line.column == 118 and line.number >= 36)
            and not (line.column == 119 and 2 <= line.number <= 5)
        )

    assert (
        common_lines(sephardic_ashkenazic)
        == common_lines(yemenite)
        == common_lines(mam)
    )
    for column, tradition in ((118, yemenite), (119, sephardic_ashkenazic)):
        assert [line for line in mam if line.column == column] == [
            line for line in tradition if line.column == column
        ]
    for reading in ("ketiv", "qere"):
        starts = [
            tuple(
                getattr(line.groups[0][0], reading)[0].address
                for line in layout
                if line.number == 1
            )
            for layout in (sephardic_ashkenazic, yemenite, mam)
        ]
        assert starts[0] == starts[1] == starts[2], reading
