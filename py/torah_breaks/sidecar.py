"""Resolve the two scroll layouts against the MAM Torah streams."""

from dataclasses import dataclass
import json
from pathlib import Path

from mb_cmn import paths
from torah_breaks.projection import Address, Gap, Token, read_torah

SCHEMA = "mam-torah-breaks-v1"
SOURCE_LAYOUT = "tikkun-io"
MAM_PETUHAH_LAYOUT = "mam-petuhah"
_REFLOW_COLUMN = 118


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
        or data.keys() != {"schema", "columns", "lev_7_22"}
        or data["schema"] != SCHEMA
        or not isinstance(data["columns"], list)
        or len(data["columns"]) != 245
    ):
        raise ValueError("Invalid Torah break sidecar header")
    columns = tuple(map(_rows, data["columns"]))
    original = columns[_REFLOW_COLUMN - 1]
    change = data["lev_7_22"]
    if not isinstance(change, dict) or change.keys() != {"from_line", "lines"}:
        raise ValueError("Invalid Leviticus 7:22 replacement")
    first = change["from_line"]
    if type(first) is not int or not 1 <= first <= len(original):
        raise ValueError("Leviticus 7:22 replacement starts outside column 118")
    revised = original[: first - 1] + _rows(change["lines"])
    alternate = columns[: _REFLOW_COLUMN - 1] + (revised,) + columns[_REFLOW_COLUMN:]
    return columns, alternate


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


def _resolve(columns, streams):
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
        )
        for column, rows in enumerate(columns, 1)
        for number, row in enumerate(rows, 1)
    )


def _check_leviticus(baseline, alternate):
    def rows(lines, column):
        return tuple(line for line in lines if line.column == column)

    def qere(line):
        return tuple(
            token for group in line.groups for frag in group for token in frag.qere
        )

    source = rows(baseline, _REFLOW_COLUMN)
    reflow = rows(alternate, _REFLOW_COLUMN)
    address = (3, 7, 22, 1)
    # The MAM marker sits inside source line 36 and starts the reflow's line 37.
    if (
        len(source) != 42
        or len(reflow) != 43
        or source[:35] != reflow[:35]
        or not any(token.address == address for token in qere(source[35])[1:])
        or not reflow[35].petuhah
        or not qere(reflow[36])
        or qere(reflow[36])[0].address != address
        or Gap.PETUHAH not in qere(reflow[36])[0].before
        or rows(baseline, 119) != rows(alternate, 119)
    ):
        raise ValueError(
            "Leviticus 7:22 layouts do not satisfy the column 118–119 reflow"
        )


def load_layouts(mam_parsed_dir=None, sidecar_file=None):
    """Return both checked layouts. The only inputs are MAM and the sidecar."""
    file = (
        paths.repo_root() / "Torah-breaks" / "breaks.json"
        if sidecar_file is None
        else Path(sidecar_file)
    )
    original, alternate = _read_columns(file)
    streams = read_torah(mam_parsed_dir)
    baseline = _resolve(original, streams)
    reflow = _resolve(alternate, streams)
    _check_leviticus(baseline, reflow)
    return {SOURCE_LAYOUT: baseline, MAM_PETUHAH_LAYOUT: reflow}
