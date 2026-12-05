"""Resolve the scroll layouts against the MAM Torah streams."""

from dataclasses import dataclass, replace
from itertools import chain
import json
from pathlib import Path

from mb_cmn import paths
from torah_breaks.projection import Address, Gap, Token, read_torah

SCHEMA = "mam-torah-breaks-v4"
SEPHARDIC_ASHKENAZIC = "sephardic-ashkenazic"
YEMENITE = "yemenite"
MAM_PETUHAH = "mam-petuhah"
SONG_TIKKUN_IO = "tikkun-io"
SONG_MAM_ALTERNATE = "mam-alternate"
_PETUHAH_22 = (3, 7, 22, 1)
_PETUHAH_28 = (3, 7, 28, 1)
_OMITTED_PETUHAH = {
    SEPHARDIC_ASHKENAZIC: _PETUHAH_22,
    YEMENITE: _PETUHAH_28,
    MAM_PETUHAH: None,
}


@dataclass(frozen=True)
class Fragment:
    """Text bounded by a line edge or a gap in the scroll layout."""

    ketiv: tuple[Token, ...]
    qere: tuple[Token, ...]


@dataclass(frozen=True)
class Line:
    column: int
    number: int
    groups: tuple[tuple[Fragment, ...], ...]
    petuhah: bool
    song: bool
    wide: bool


@dataclass(frozen=True)
class _Row:
    groups: tuple[tuple[tuple[Address, Address] | None, ...], ...]
    petuhah: bool
    song: bool


def _unique_fields(pairs):
    fields = {}
    for name, value in pairs:
        if name in fields:
            raise ValueError(f"Duplicate Torah break sidecar key {name!r}")
        fields[name] = value
    return fields


def _anchor(value):
    if value is None:
        return None
    if (
        not isinstance(value, list)
        or len(value) not in (4, 5)
        or any(type(part) is not int or part < 1 for part in value)
    ):
        raise ValueError(f"Invalid Torah break anchor {value!r}")
    ketiv = tuple(value[:4])
    qere = (*ketiv[:3], value[-1])
    return ketiv, qere


def _rows(value):
    if not isinstance(value, list) or not value:
        raise ValueError("Empty or invalid Torah break column")
    rows = []
    for row in value:
        if not isinstance(row, dict) or not {"groups"} <= row.keys() <= {
            "groups",
            "petuhah",
            "song",
        }:
            raise ValueError(f"Invalid Torah break line {row!r}")
        groups = row["groups"]
        if (
            not isinstance(groups, list)
            or not groups
            or any(not isinstance(group, list) or not group for group in groups)
            or any(row.get(flag, True) is not True for flag in ("petuhah", "song"))
        ):
            raise ValueError(f"Invalid Torah break groups or flags {row!r}")
        rows.append(
            _Row(
                tuple(tuple(_anchor(anchor) for anchor in group) for group in groups),
                row.get("petuhah", False),
                row.get("song", False),
            )
        )
    return tuple(rows)


def _read_columns(file):
    data = json.loads(
        file.read_text(encoding="utf-8"), object_pairs_hook=_unique_fields
    )
    if (
        not isinstance(data, dict)
        or data.keys()
        != {"schema", "columns", "variants", "song_of_the_sea", "wide_columns"}
        or data["schema"] != SCHEMA
        or not isinstance(data["columns"], list)
        or len(data["columns"]) != 245
    ):
        raise ValueError("Invalid Torah break sidecar header")
    columns = tuple(map(_rows, data["columns"]))
    if any(len(column) != 42 for column in columns):
        raise ValueError("Every Torah break column must have 42 lines")
    variants = data["variants"]
    if not isinstance(variants, dict) or variants.keys() != _OMITTED_PETUHAH.keys():
        raise ValueError("Incorrect Leviticus variants")
    song = data["song_of_the_sea"]
    if (
        not isinstance(song, dict)
        or song.keys() != {SONG_TIKKUN_IO, SONG_MAM_ALTERNATE}
        or song[SONG_TIKKUN_IO] != []
    ):
        raise ValueError("Incorrect Song of the Sea choices")
    wide_columns = data["wide_columns"]
    if (
        not isinstance(wide_columns, list)
        or any(
            type(col) is not int or not 1 <= col <= len(columns) for col in wide_columns
        )
        or wide_columns != sorted(set(wide_columns))
    ):
        raise ValueError("Invalid wide Torah break columns")
    return columns, variants, song, frozenset(wide_columns)


def _variant_columns(columns, data, omitted, variant):
    if (
        not isinstance(data, dict)
        or data.keys() != {"omit_petuhah_before", "replacements"}
        or data["omit_petuhah_before"] != (None if omitted is None else list(omitted))
        or _anchor(data["omit_petuhah_before"])
        != (None if omitted is None else (omitted, omitted))
    ):
        raise ValueError(f"Invalid Leviticus variant {variant}")
    return _replace_rows(columns, data["replacements"], variant)


def _replace_rows(columns, replacements, variant):
    if not isinstance(replacements, list):
        raise ValueError(f"Invalid line replacements in {variant}")
    revised = list(columns)
    previous_column = 0
    for patch in replacements:
        if not isinstance(patch, dict) or patch.keys() != {
            "column",
            "from_line",
            "through_line",
            "lines",
        }:
            raise ValueError(f"Invalid line replacement in {variant}")
        column, first, last = patch["column"], patch["from_line"], patch["through_line"]
        if (
            type(column) is not int
            or not previous_column < column <= len(columns)
            or type(first) is not int
            or type(last) is not int
            or not 1 <= first <= last <= len(columns[column - 1])
        ):
            raise ValueError(f"Invalid line replacement range in {variant}: {patch!r}")
        replacement = _rows(patch["lines"])
        if len(replacement) != last - first + 1:
            raise ValueError(f"Line replacement changes column length in {variant}")
        rows = columns[column - 1]
        revised[column - 1] = rows[: first - 1] + replacement + rows[last:]
        previous_column = column
    return revised


def _ranges(columns, stream, side):
    positions = {token.address: index for index, token in enumerate(stream)}
    if len(positions) != len(stream) or not stream:
        raise ValueError("Missing or duplicate MAM Torah token addresses")
    addresses = (
        anchor[side]
        for column in columns
        for row in column
        for group in row.groups
        for anchor in group
        if anchor is not None
    )
    starts = []
    for address in addresses:
        try:
            starts.append(positions[address])
        except KeyError as error:
            raise ValueError(
                f"Torah break anchor absent from MAM: {address}"
            ) from error
    if (
        not starts
        or starts[0] != 0
        or any(first >= second for first, second in zip(starts, starts[1:]))
    ):
        raise ValueError(
            "Torah break anchors must cover MAM in strict order from its start"
        )
    return iter(zip(starts, (*starts[1:], len(stream)), strict=True))


def _resolve(columns, streams, wide_columns):
    ketiv, qere = streams["ketiv"], streams["qere"]
    ketiv_ranges = _ranges(columns, ketiv, 0)
    qere_ranges = _ranges(columns, qere, 1)

    def fragment(anchor):
        if anchor is None:
            return Fragment((), ())
        kstart, kstop = next(ketiv_ranges)
        qstart, qstop = next(qere_ranges)
        return Fragment(tuple(ketiv[kstart:kstop]), tuple(qere[qstart:qstop]))

    return tuple(
        Line(
            column,
            number,
            tuple(tuple(fragment(anchor) for anchor in group) for group in row.groups),
            row.petuhah,
            row.song,
            column in wide_columns,
        )
        for column, rows in enumerate(columns, 1)
        for number, row in enumerate(rows, 1)
    )


def _layout_streams(streams, omitted):
    adjusted = {}
    for reading, stream in streams.items():
        for address in (_PETUHAH_22, _PETUHAH_28):
            (token,) = (token for token in stream if token.address == address)
            if token.before.count(Gap.PETUHAH) != 1:
                raise ValueError(f"MAM petuḥah missing at {address} in {reading}")
        adjusted[reading] = (
            stream
            if omitted is None
            else [
                (
                    replace(
                        token,
                        before=tuple(p for p in token.before if p is not Gap.PETUHAH),
                    )
                    if token.address == omitted
                    else token
                )
                for token in stream
            ]
        )
    return adjusted


def _check_leviticus(lines, omitted, variant):
    def sites(reading):
        for index, line in enumerate(lines):
            if line.column not in (118, 119):
                continue
            for frag_index, fragment in enumerate(chain.from_iterable(line.groups)):
                for token_index, token in enumerate(getattr(fragment, reading)):
                    if token.address in (_PETUHAH_22, _PETUHAH_28):
                        begins_line = (frag_index, token_index) == (0, 0)
                        yield token.address, (
                            token_index > 0,
                            begins_line and lines[index - 1].petuhah,
                            Gap.PETUHAH in token.before,
                        )

    expected = {
        address: (True, False, False) if address == omitted else (False, True, True)
        for address in (_PETUHAH_22, _PETUHAH_28)
    }
    for reading in ("ketiv", "qere"):
        if dict(sites(reading)) != expected:
            raise ValueError(
                f"Leviticus 7 breaks in {variant} do not match its {reading}"
            )


def load_layouts(
    mam_parsed_dir=None, sidecar_file=None, *, song_of_the_sea=SONG_TIKKUN_IO
):
    """Return the checked layouts from the sidecar and MAM."""
    file = (
        paths.repo_root() / "Torah-breaks" / "breaks.json"
        if sidecar_file is None
        else Path(sidecar_file)
    )
    columns, variants, song, wide_columns = _read_columns(file)
    if not isinstance(song_of_the_sea, str) or song_of_the_sea not in song:
        raise ValueError(f"Unknown Song of the Sea choice {song_of_the_sea!r}")
    columns = _replace_rows(columns, song[song_of_the_sea], song_of_the_sea)
    streams = read_torah(mam_parsed_dir)
    layouts = {}
    for name, omitted in _OMITTED_PETUHAH.items():
        rows = _variant_columns(columns, variants[name], omitted, name)
        lines = _resolve(rows, _layout_streams(streams, omitted), wide_columns)
        _check_leviticus(lines, omitted, name)
        layouts[name] = lines
    return layouts
