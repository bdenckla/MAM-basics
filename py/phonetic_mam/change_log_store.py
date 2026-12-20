"""The stored boundaries of Phonetic MAM's change log, in in/phonetic-mam-historical/.

Ben's decisions of 2026-12-20, 312-4 A and 312-6 A: Phonetic MAM's releases are MAM's
releases, by the same names; pinning a MAM release also closes a Phonetic MAM release and
stores a snapshot of its boundary, so that every release's log can be regenerated and
checked; and the log reaches back to 7d6a9482 (2026-12-12), when the Phonetic MAM
exporter began taking its marks from the distributed sidecar. That boundary is not a MAM release, so
Phonetic MAM's first release runs from it to the next pin.

A snapshot is ``<full hash>.zip``: the display, ``data/<file>`` for each file of
``Phonetic-MAM/data/`` at the commit, and the marks layer, ``layer.jsonl``, one record of
``change_log_layer`` per verse. ``manifest.json`` lists the boundaries in order, each with
its commit, the commit's New York date, the name of the release it ends (none for the
first) and a row of path, Git blob id and size for each member. The archives are
deterministic, as MAM-parsed/historical/'s are, except that their members are deflated:
the display alone is 55 MB. The reader checks the manifest's member set and each member's
blob id and reads members without extracting them.
"""

from datetime import datetime
import io
import json
import subprocess
import zipfile

from mb_cmn import bib_locales, paths
from mb_cmn.git_process import git_command
from mb_cmn.new_york_time import new_york_date
from phonetic_mam import change_log_layer, release

MANIFEST_SCHEMA = "phonetic-mam-change-log-snapshots-v1"
REPOSITORY = "https://github.com/bdenckla/MAM-basics"
DATA_PREFIX = "data/"
LAYER_MEMBER = "layer.jsonl"
# The inputs of a snapshot taken at HEAD: the code that computes the layer, what it reads,
# and the display. Git must report none of them changed, so the working tree is HEAD's.
_HEAD_INPUTS = ("py", "MAM-parsed/plus", "Sheva-dagesh-sidecar", "Phonetic-MAM/data")
_ZIP_TIMESTAMP = (1980, 1, 1, 0, 0, 0)
_ZIP_CREATE_SYSTEM = 3  # Unix
_ZIP_EXTERNAL_ATTR = 0o100644 << 16
_ZIP_VERSION = 20
_ZIP_LEVEL = 9


class SnapshotError(ValueError):
    """The snapshot store, or a request to add to it, is not as it must be."""


def store_dir():
    return paths.in_dir() / "phonetic-mam-historical"


def manifest_path():
    return store_dir() / "manifest.json"


def archive_path(commit):
    return store_dir() / f"{commit}.zip"


def load_manifest():
    """Read and check the manifest; return it."""
    manifest = json.loads(manifest_path().read_text(encoding="utf-8"))
    expected = {"_header", "schema", "repository", "after_mam_release", "boundaries"}
    if set(manifest) != expected:
        raise SnapshotError(f"{manifest_path()}: fields {sorted(manifest)}")
    if manifest["schema"] != MANIFEST_SCHEMA:
        raise SnapshotError(f"{manifest_path()}: unknown schema {manifest['schema']!r}")
    boundaries = manifest["boundaries"]
    if not boundaries:
        raise SnapshotError(f"{manifest_path()}: no boundary")
    names = set()
    for index, boundary in enumerate(boundaries):
        if set(boundary) != {"commit", "date", "release", "files"}:
            raise SnapshotError(f"boundary {index}: fields {sorted(boundary)}")
        if (boundary["release"] is None) != (index == 0):
            raise SnapshotError(
                f"boundary {index}: only the first boundary ends no release"
            )
        if boundary["release"] in names:
            raise SnapshotError(f"release {boundary['release']!r} ends two boundaries")
        names.add(boundary["release"])
    return manifest


def releases(manifest=None):
    """Return the closed releases, oldest first, as (name, old boundary, new boundary)."""
    boundaries = (manifest or load_manifest())["boundaries"]
    return [(new["release"], old, new) for old, new in zip(boundaries, boundaries[1:])]


def _git_bytes(*args):
    result = subprocess.run(git_command(paths.repo_root(), *args), capture_output=True)
    if result.returncode:
        message = result.stderr.decode("utf-8", errors="replace").strip()
        raise SnapshotError(f"Git failed: {message}")
    return result.stdout


def _blob_id(data):
    from mb_diff_mpu.mpplus_archive import git_blob_id

    return git_blob_id(data)


def archive_bytes(members):
    """Return the deterministic ZIP of ``members``, a mapping of member name to bytes."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for name in sorted(members):
            info = zipfile.ZipInfo(name, date_time=_ZIP_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = _ZIP_CREATE_SYSTEM
            info.create_version = _ZIP_VERSION
            info.extract_version = _ZIP_VERSION
            info.external_attr = _ZIP_EXTERNAL_ATTR
            info.internal_attr = 0
            info.extra = b""
            info.comment = b""
            archive.writestr(info, members[name], compresslevel=_ZIP_LEVEL)
    return buffer.getvalue()


def read_members(boundary):
    """Return {member name: bytes} of a boundary's archive, checked against the manifest."""
    expected = {row["path"]: row for row in boundary["files"]}
    members = {}
    with zipfile.ZipFile(archive_path(boundary["commit"])) as archive:
        for info in archive.infolist():
            if info.filename in members or info.filename not in expected:
                raise SnapshotError(
                    f"{boundary['commit']}: unlisted or repeated member {info.filename}"
                )
            data = archive.read(info)
            row = expected[info.filename]
            if len(data) != row["size"] or _blob_id(data) != row["sha"]:
                raise SnapshotError(
                    f"{boundary['commit']}: {info.filename} is not the listed blob"
                )
            members[info.filename] = data
    if set(members) != set(expected):
        raise SnapshotError(
            f"{boundary['commit']}: missing members {sorted(set(expected) - set(members))}"
        )
    return members


def parse_layer(data):
    """Return {(book, chapter, verse): layer record} from a layer's JSON lines."""
    layer = {}
    for line in data.decode("utf-8").splitlines():
        record = json.loads(line)
        key = (record["book"], record["chapter"], record["verse"])
        if key in layer:
            raise SnapshotError(f"layer repeats {key}")
        layer[key] = record
    return layer


def layer_bytes(records):
    """Return the JSON lines of layer records, in the order given."""
    lines = [
        json.dumps(record, ensure_ascii=False, separators=(",", ":"))
        for record in records
    ]
    return ("\n".join(lines) + "\n").encode("utf-8")


def read_snapshot(boundary):
    """Return (books, layer) of a stored boundary.

    ``books`` maps each book id to its display book; ``layer`` is ``parse_layer``'s.
    """
    members = read_members(boundary)
    books = {}
    for name, data in members.items():
        if name == LAYER_MEMBER:
            continue
        if not name.startswith(DATA_PREFIX):
            raise SnapshotError(f"{boundary['commit']}: unknown member {name}")
        book = json.loads(data.decode("utf-8"))
        books[book["book"]] = book
    if set(books) != set(bib_locales.ALL_BK39_IDS):
        raise SnapshotError(f"{boundary['commit']}: not the complete set of books")
    return books, parse_layer(members[LAYER_MEMBER])


def head_commit():
    return _git_bytes("rev-parse", "--verify", "HEAD^{commit}").decode().strip()


def uncommitted_inputs():
    """Git's status records for the inputs of a snapshot taken at HEAD."""
    status = _git_bytes("status", "--porcelain", "-z", "--", *_HEAD_INPUTS)
    return [record.decode("utf-8") for record in status.split(b"\0") if record]


def _commit_date(commit):
    committed = datetime.fromisoformat(
        _git_bytes("show", "-s", "--format=%cI", commit).decode().strip()
    )
    return new_york_date(committed).isoformat()


def current_members():
    """Return the members of a snapshot of the working tree: its display and its layer."""
    data_dir = paths.phonetic_mam_dir() / "data"
    members = {
        DATA_PREFIX + release.data_path(book).name: release.data_path(book).read_bytes()
        for book in bib_locales.ALL_BK39_IDS
    }
    if {path.name for path in data_dir.iterdir()} != {
        name.removeprefix(DATA_PREFIX) for name in members
    }:
        raise SnapshotError(f"{data_dir} does not hold exactly the canonical books")
    members[LAYER_MEMBER] = layer_bytes(change_log_layer.iter_layer())
    return members


def write_manifest(manifest):
    with open(manifest_path(), "w", encoding="utf-8", newline="\n") as out_fp:
        out_fp.write(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")


def add_boundary(commit, release_name, members, date=None):
    """Write a boundary's archive and append it to the manifest; return the archive."""
    manifest = load_manifest()
    if any(b["commit"] == commit for b in manifest["boundaries"]):
        raise SnapshotError(f"{commit} is already a stored boundary")
    if any(b["release"] == release_name for b in manifest["boundaries"]):
        raise SnapshotError(f"a stored boundary already ends release {release_name!r}")
    archive = archive_path(commit)
    archive.write_bytes(archive_bytes(members))
    manifest["boundaries"].append(
        {
            "commit": commit,
            "date": date or _commit_date(commit),
            "release": release_name,
            "files": [
                {
                    "path": name,
                    "sha": _blob_id(members[name]),
                    "size": len(members[name]),
                }
                for name in sorted(members)
            ],
        }
    )
    write_manifest(manifest)
    return archive


def refuse_unready_head(release_name):
    """Raise unless HEAD can be stored now as the end of release ``release_name``."""
    manifest = load_manifest()
    if any(b["release"] == release_name for b in manifest["boundaries"]):
        raise SnapshotError(f"Phonetic MAM already has a release {release_name!r}")
    head = head_commit()
    if any(b["commit"] == head for b in manifest["boundaries"]):
        raise SnapshotError(f"HEAD, {head}, is already a stored Phonetic MAM boundary")
    uncommitted = uncommitted_inputs()
    if uncommitted:
        raise SnapshotError(
            "A Phonetic MAM snapshot records HEAD's display and its marks as HEAD's code"
            " computes them, and Git reports uncommitted changes to them: "
            + "; ".join(uncommitted)
        )
    return head


def store_head(release_name):
    """Store HEAD as the boundary that ends release ``release_name``; return its paths."""
    head = refuse_unready_head(release_name)
    archive = add_boundary(head, release_name, current_members())
    return [archive, manifest_path()]
