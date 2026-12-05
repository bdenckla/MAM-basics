"""Check the tracked sidecar against the current MAM Torah."""

from dataclasses import replace
from functools import cache
from itertools import chain
import re

from mb_cmn import paths
from torah_breaks.projection import Gap, read_torah
from torah_breaks.sidecar import (
    MAM_PETUHAH,
    SEPHARDIC_ASHKENAZIC,
    SONG_MAM_ALTERNATE,
    SONG_TIKKUN_IO,
    YEMENITE,
    load_layouts,
)


@cache
def _layouts(song=SONG_TIKKUN_IO):
    return load_layouts(song_of_the_sea=song)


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


def _mirrored_final_song_fragments():
    mirrors = paths.in_dir() / "mam-ws-special"
    alternate = (mirrors / "song-sea-alternates.mediawiki").read_text(encoding="utf-8")
    _, section = alternate.split("<קטע התחלה=ספרי ספרד ואשכנז/>")
    table, _, _ = section.partition("|}")
    _, row = table.rsplit("|-", 1)
    source = (mirrors / "song-sea-layout.mediawiki").read_text(encoding="utf-8")
    fragments = []
    for cell in row.strip().splitlines():
        assert cell.startswith("|align=")
        transclusion = cell.split("|", 2)[2].strip()
        match = re.fullmatch(
            r"\{\{#קטע:שירת הים/צורת השיר\|([^{}|]+)\}\}", transclusion
        )
        assert match, transclusion
        label = re.escape(match[1])
        (text,) = re.findall(rf"<קטע התחלה={label}/>([^<>]+)<קטע סוף={label}/>", source)
        fragments.append(tuple(re.findall("[א-ת]", text)))
    return tuple(fragments)


def test_song_choice_matches_mirrored_final_line():
    expected = _mirrored_final_song_fragments()
    assert expected and all(expected)
    alternate_layouts = _layouts(SONG_MAM_ALTERNATE)
    for name, base in _layouts().items():
        alternate = alternate_layouts[name]
        ((before, after),) = (
            (a, b) for a, b in zip(base, alternate, strict=True) if a != b
        )
        assert before == [line for line in base if line.column == 78 and line.song][-1]
        for reading in ("ketiv", "qere"):
            original = tuple(
                chain.from_iterable(
                    getattr(fragment, reading)
                    for fragment in chain.from_iterable(before.groups)
                )
            )
            revised = tuple(
                getattr(fragment, reading)
                for fragment in chain.from_iterable(after.groups)
            )
            assert original == tuple(chain.from_iterable(revised))
            assert expected == tuple(
                tuple(re.findall("[א-ת]", "".join(token.text for token in fragment)))
                for fragment in revised
            )
