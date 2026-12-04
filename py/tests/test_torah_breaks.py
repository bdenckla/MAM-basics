"""Check the tracked sidecar against the current MAM Torah."""

from itertools import chain

from torah_breaks.projection import read_torah
from torah_breaks.sidecar import load_layouts


def test_layouts_reconstruct_mam_in_order():
    mam = read_torah()
    for name, lines in load_layouts().items():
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
            assert list(chain.from_iterable(rows)) == expected, (name, reading)
            for line, tokens in zip(lines, rows, strict=True):
                if tokens:
                    assert tokens[0].address[0] == tokens[-1].address[0], (
                        name,
                        reading,
                        line.column,
                        line.number,
                    )
