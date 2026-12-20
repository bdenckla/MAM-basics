# Phonetic MAM's stored release boundaries

These snapshots are permanent, tracked inputs to Phonetic MAM's change log,
which `py/main_phonetic_mam.py change-log` writes to
`gh-pages/phonetic-mam/change-log/`. Each holds Phonetic MAM at one boundary of
its releases, so that every release's log can be regenerated and checked
without reading Git history. By Ben's decisions of 2026-12-20, 312-4 A and
312-6 A, Phonetic MAM's releases are MAM's releases, by the same names, and the
log reaches back to 7d6a9482 (2026-12-12), the commit at which the Phonetic MAM
exporter began taking its marks from the distributed sidecar. That first boundary ends
no release, and MAM's latest release before it, 2026-09-17, ended earlier, so
Phonetic MAM's first release runs from 7d6a9482 to MAM's next pin.

Each snapshot is a ZIP archive named by the full hash of its commit, with two
kinds of member:

1. `data/<file>`, the exact bytes of each file of `Phonetic-MAM/data/` at the
   commit: the display, its Hebrew and both transcriptions.
2. `layer.jsonl`, the marks layer, which the display does not hold: one JSON
   line per verse with MAM-parsed plus's row of that verse, and each atom whose
   form has a shewa or a dot, with the marks SDS gave it and, where the sidecar
   marks the atom, what the rules alone would give it.
   `py/phonetic_mam/change_log_layer.py` defines the layer. The log compares
   these rows to tell a change in MAM's text from a change in the code that
   makes the display.

`manifest.json` lists the boundaries, oldest first, each with its commit, the
commit's date in New York time, the release it ends and each member's path, Git
blob id and size. `py/phonetic_mam/change_log_store.py` writes and reads the
store; the reader checks the manifest's member set and each member's blob id,
and reads members without extracting them.

The archives are deterministic as `MAM-parsed/historical/`'s are, with sorted
member names, timestamps fixed at 1980-01-01 00:00:00, the Unix creating
platform, permissions 0644 and no comments or extra fields, except that their
members are deflated, at level 9, rather than stored: the display alone is
58 MB. The first snapshot is 8.9 MB: its display members are 4.9 MB deflated
and its layer 4.0 MB. Decision 312-4 estimated 6.3 MB for the display and SDS's
marks alone; the layer's verse rows, and each atom as MAM spells it, account for
the rest. Each later boundary adds about that much to every checkout and to Git
history for good.

## How each snapshot was made

`py/main_diff.py mpplus --pin "<name>"` stores each boundary after the first
when it pins MAM's release of that name: it writes HEAD's snapshot and manifest
entry here and regenerates Phonetic MAM's change log, with MAM's, and prints
the paths to stage. Before it writes anything, it refuses a release name that
Phonetic MAM already has, a HEAD already stored, and Git's report of any
uncommitted change under `py/`, `MAM-parsed/plus/`, `Sheva-dagesh-sidecar/` or
`Phonetic-MAM/data/`, because a snapshot records HEAD's display and HEAD's code's
marks.

The first snapshot, 7d6a9482's, was made once, on 2026-12-20, with that
commit's own code: a scratch extraction of 7d6a9482's tree by `git archive`,
with `change_log_layer.py` copied in, computed the layer from that tree's
MAM-parsed plus and sidecar with that tree's SDS, and `change_log_store`
wrote the archive and the manifest entry. Its display members are 7d6a9482's
blobs, as their blob ids in the manifest show. That procedure was never
tracked; it is not needed again, since every later boundary is stored by
`--pin` at HEAD.

The snapshots retain MAM's CC-BY-SA 4.0 terms and the terms that
[Phonetic MAM's README](../../Phonetic-MAM/README.md#attribution-and-terms)
gives for its shewa and dagesh distinctions.
