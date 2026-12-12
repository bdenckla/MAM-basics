# Pip-installable MAM reader and SDS

State: live

Ben Denckla requested this plan on 2026-12-03. The requested package combines reading
MAM-parsed plus with the shared Python sheva-and-dagesh-supplying (SDS) implementation.
Ben suggested reader options for dalet and samekh qamats, poetic stress helpers, and
combined, `cant-a`, or `cant-b` text in dual-cantillation passages. The API names, defaults,
and distribution choices below are proposals for approval. Implement the package after Ben
authorizes execution. A package upload is a separate release decision.

The implementation follows [MAM-basics #122](https://github.com/bdenckla/MAM-basics/issues/122),
the broader exploration of pip-installable MAM-parsed plus and MAM-simple. The first package
in this plan reads MAM-parsed plus. MAM-simple is a comparison product where its documented
projection agrees with the proposed reader.

## Baseline and executor

Use [MAM-basics at `a84f76af`](https://github.com/bdenckla/MAM-basics/tree/a84f76afa9e886501dcbcdd4facc24921ed4186c)
for the reader evidence and [MAM-basics at `a79584be`](https://github.com/bdenckla/MAM-basics/tree/a79584beb181a530865d566475097f7604522401)
for the pushed sidecar bootstrap. The second commit is a descendant of the first. The
executor uses a current `main` that contains both the sidecar baseline and the approved
plan. Record the exact plan and portable SDS commits in the execution snapshot. Recheck
the source locators and scope at that revision before editing.

The fresh executor owns implementation, the resulting `main` push and the ready-to-release
artifacts. At assignment, record the absolute source, development and integration paths and
the verified starting HEAD in the snapshot. In an assigned full clone, the development and
integration paths are the same. A linked worktree, if assigned, uses the home clone for
integration and its interpreter by absolute path. The only checkout inputs are tracked public
sources. One writer can perform the work in either arrangement.

Read the user instructions, `AGENTS.md`, `doc/review-trial.md` under “Focused work and
nightly checks,” and `py/product_scopes.py` under “The three tiers.” Load
`iterative-document-editing`, `hebrew-prose` with its MAM-basics reference, and
`linked-worktrees` if using a linked worktree. Load `github-issues` before touching the
tracking issue. Commands for repository checks below run from the verified checkout root.
Use the checkout's own Python in a full clone, shown as `./.venv/Scripts/python.exe` on
Windows. Use the home clone's absolute interpreter in a worktree.

## Source contract and reader API

`MAM-parsed/README.md`, “Consumer cautions,” and `py/author_misc/mpplus_body.py`,
`s_chapter_verse`, describe the concrete inputs. The 24 UTF-8 JSON files have `header`
and `book39s` keys. The 39-book division gives unambiguous book identifiers for references.
A verse has C, D and E cells. Column E supplies the verse proper. The raw view retains
all three cells, numeric source keys, template objects, headers and `good_ending_plus`.
Keep raw book-group records distinct from the repository reader's derived `MinirowExt`,
whose next-C and `good_ending_with_bcvt` fields are conveniences.

The proposed Python API uses the import name `mam_reader`.

- `Mam.open(data_dir=None)` opens the packaged snapshot by default. An explicit `data_dir`
  is the directory containing the plus JSON files. Use `importlib.resources.files` for
  packaged resources and UTF-8 file reads for the directory override. Read one book group
  on demand using the canonical mapping in `py/mb_cmn/bib_locales.py` and
  `py/mb_cmn/mam_bknas_and_std_bknas.py`. `read_parsed_plus_bk24` in
  `py/mb_cmn/read_books_from_mam_parsed_plus.py` is the existing lookup and loader precedent.
  Keep its existing callers' API and order. A public book filter must honor exactly the
  requested 39-book ID even when its source file contains several books.
- `book_ids()`, `raw_book_group(book24_id)`, `raw_verse(ref)`, `read_verse(ref, options=...)`,
  and `iter_verses(book_id, chapter=None, *, options=...)` cover discovery, verse and chapter
  reads, and full-fidelity access. A `VerseRef` is an immutable 39-book ID with positive
  integer chapter and verse in MAM versification. Yield projected results in canonical
  chapter and verse order. A projected record carries its reference, text, applied options
  and corpus identity. Raw calls return fresh JSON values so caller mutation cannot affect
  later reads. `source_info` supplies the package version, corpus revision, schema identity,
  and links to sources and data terms. An external input with no declared revision reports
  an unknown revision. Report absent books or verses separately from malformed data,
  incompatible snapshots and unsupported option combinations.
- Use an immutable `ReaderOptions` with closed choices, as specified below. Document a
  single-verse lookup and ordered chapter iteration. Leave versification conversion,
  rendered HTML, search and other data products to later requests.

## Projection and defaults

| Option | Proposed default | Behavior |
|---|---|---|
| `qamats` | `dalet` | `dalet` selects parameter ד of `מ:קמץ`, the theoretical form. `samekh` selects ס, the Sephardic form. Text outside the template is shared. |
| `poetic_stress_helpers` | `False` | `False` selects parameter 1 of `מ:דחי` and `מ:צינור`. `True` selects their existing parameter 2 with a stress helper. |
| `cantillation` | `combined` | `combined`, `cant-a` and `cant-b` select כפול, א and ב of `מ:כפול`, respectively. Ordinary text is shared. MAM-simple calls the singly accented strands `cant-alef` and `cant-bet`. |
| `sds` | `False` | `True` requests the two distinctions from the portable SDS module for a verified, supported projection. |

Read `py/render_wt/render_wikitext_handlers_for_qamats.py`, `_dal_qamats_variation`, and
`py/render_wt/render_wikitext_handlers.py`, `_STRESS_HELPER_FORMS` and
`_DUALCANT_ARG_HELPER_DIC`. The defaults select the theoretical qamats form and combined
cantillation, with MAM-simple's stress-helper policy. Parameter 2 as written is also the
Phonetic MAM choice. MAM-with-doc has a separate font-dependent form that keeps a meteg
from parameter 1 where the derived form calls for it. A library would need a further
option to expose that derived form. The samekh option selects branches across the requested
span. The strand option selects explicitly encoded content in the two Decalogues and in
Genesis 35:22. Preserve MAM verse references throughout, including where a strand's own
verse divisions differ. Select the qamats and stress-helper branches within the already
selected strand when those templates occur there. Keep shared text exactly once.

Use a single documented qere reading for the projected API. Extract the qere from explicit
ketiv/qere families and qere-only cases, and omit unread ketiv from the reading. Use the
template's designated qere for perpetual qere. For `מ:קו״כ-אם-2`, the qere projection
selects parameter 3. See `py/render_wt/render_wikitext_kq.py`, `handle_kq_trivial_ruby`.
The qere-word-list survey's choice of parameter 1, the pointed ketiv, is recorded in
`doc/PLAN-deferred-template-projection-decisions.md`, “Decisions already fixed.” Confirm
the mapping of the remaining exceptional forms against the dedicated MAM-parsed plus
docs and the accepted SDS projection. Expose the literal alternatives through the raw
records. In the plain-text projection, use an ordinary space for layout between adjacent
atoms, gray maqaf as maqaf, and preserve the declared narrow-sense paseq and legarmeh
punctuation. Collapse consecutive layout separators and document spacing around both
punctuation roles. Preserve MAM-normal mark order. Use `MAM-parsed/README.md`, “Whitespace
templates,” “Narpas and text spacing” and “Gray maqaf,” and `py/mb_cmn/uni_denorm.py`,
`give_std_mark_order` and `has_std_mark_order`.

Validate the plus schema before projection. Reuse its current template names and shape
validation from `py/mb_cmn/template_names.py`, `validate_current_plus_template`, and its
template-value decoder from `py/mb_cmn/ws_tmpl2.py`. Check `mpplus_schema_guard` for the
current scroll-difference form. Reuse the smallest suitable dependency closure. If
necessary, move shared primitives into the package namespace with repository-compatible
imports in their current modules and verify existing callers. The first-stage qere reader
`py/py_misc/wt_qere.py`, `HANDLERS`, and the closed projection in
`py/near_aleppo/census/edition_projection.py`, `edition_parameter_keys`, are policy
precedents for their own consumers. Give the package its own explicit mapping of each
recognized template and child role. Dispatch independently for Scripture, formatting,
edition alternatives, apparatus and documentation. Validate discarded branches where their
declared shape includes children. Unknown keys, templates, parameter shapes, and placements
have a contextual error naming the book, verse or JSON path and offending template. Fail
on unsupported older editions or schemas. Preserve Hebrew code points without Unicode
normalization of the projected output.

## SDS interface and coverage

At `a79584be`, `in/sheva-dagesh-sidecar/README.md`, “Format and position,” records
`mam-sheva-dagesh-sidecar-v1`. `py/phonetic_mam/sheva_dagesh_rules.py` already contains
the atom rule kernel. `py/phonetic_mam/sheva_dagesh_sidecar.py`, `projected_readings`,
`check_verse` and `apply_to_verse`, implement checked application against a particular
generic projection and import repository-specific modules. At that revision the exporter
still uses its existing source adapter. The portable module and on-demand cross-language
golden-case command are dependencies to verify on `origin/main` before integrating SDS.
On 2026-12-12, at Ben's request, MAM-basics removed `in/sheva-dagesh-sidecar/` and
`py/phonetic_mam/sheva_dagesh_sidecar.py`; the Phonetic MAM exporter now has SDS mark each
verse from the source-shaped sidecar, `Sheva-dagesh-sidecar/`, before its projection.

Consume the accepted portable Python module and its documented input/output contract from
one maintained source. Prefer a standard-library-only module with explicit generic verse
elements and sidecar records as inputs. Package the upstream module as an exact build-time
copy if it lives outside the package directory, recording its source path and digest. If
the module is maintained in the package directory, both callers can use that module
directly. Invoke the same module as the Phonetic MAM exporter after SDS cutover. Keep file
lookup, data validation at the package boundary, and template projection outside the
kernel. Carry the SDS reading ID, atom positions and source element/parameter identities
through the adapter.

The current sidecar names `edition` (qere, theoretical qamats, stress helpers present),
`cant-combined` for that projection in dual-cantillation verses, and `qamats-sam` for samekh
parameters in the whole verse. `qamats-sam` entries apply inside a samekh parameter. Its
positions count letter-bearing atoms in the full reading, and the checks compare the
dependency-bearing form as well as the position. Keep the shared base marks outside those
parameters. A sidecar without an entry for a supported atom delegates to the portable
rules. A projection without sidecar coverage gets an unsupported-combination error.

Recommend shipping SDS initially with `combined` and `poetic_stress_helpers=True` for both
qamats choices, once the accepted module and independent corpus check prove both paths.
The generic reader supports all twelve option combinations of qamats, poetic stress helpers
and cantillation. Extend SDS to helpers absent or individual strands when a proven adapter
identifies the corresponding atoms and validates the dependency-bearing forms, or when
the sidecar gains those reading identities. Do not infer equivalence from a matching verse
reference, matching plain letters, or an unchanged atom count. This matters because the
current sidecar matches vowels and meteg as well as letters, and atom boundaries can differ
between strands. Never guess a revised position or silently supply only rule-based marks.

## Package contents, versioning and distribution

Recommend one pure-Python distribution built from MAM-basics with the full 24-file snapshot
and, after redistribution approval, its matching 39-file sidecar. A normal installation
should read every book and run the verified SDS projections offline with no third-party
runtime dependencies. Keep the explicit external directory option for compatible newer or
otherwise pinned corpus snapshots. Keep repository tools and imports, historical archives,
raw Wikisource captures, generated sites, Phonetic MAM release data, fonts and golden files
outside the package. Build from an explicit allowlist. There is no runtime network fetch.

At `a84f76af`, the 24 JSON blobs total 13,048,516 bytes. `git archive --format=zip` of
`MAM-parsed/plus/` at that commit, including `provenance.md`, produced 2,030,498 bytes.
At `a79584be`, the 39 sidecar JSON blobs total 904,018 bytes. To repeat the input
measurements, sum the JSON blob sizes from `git ls-tree -rl <revision> -- <input-directory>`
and measure the Git ZIP in scratch.
Remeasure wheel and sdist sizes, installation time and first-book load for the actual
candidate. A code-only default would require a separate data acquisition step for every
user. A separate data wheel allows independent refreshes at the cost of a second release
and a compatibility contract for data and marks. Start with the bundled snapshot if actual
artifact measurements and terms support it. If approval of the sidecar distribution is
pending, finish the reader and local SDS verification with explicit public input paths.

Use PEP 440 package versions, starting with a provisional `0.1.0`. Treat behavioral default
changes and public schema/API changes as compatibility decisions recorded in release notes.
Write a snapshot manifest containing the exact source commit, a plus schema version for
the package's supported input, and per-book filenames and SHA-256 hashes. Record the
sidecar schema, revision and file hashes, and the portable SDS source revision and digest.
One build declares a compatible set. Refuse mismatched schemas or corpus/sidecar pairs
before applying any marks, then still validate entries against the selected verse. For
externally supplied data, allow validated generic reads without a manifest. Enable SDS only
with a verified compatible manifest and matching files. Record each new data snapshot
under a new distribution version. Keep labels and versions independent of Git checkout
layout and timestamps.

Include the repository's GPL-3.0 code license and the complete MAM statement from
`MAM-parsed/LICENSE.md`. MAM data retains CC-BY-SA 4.0 and the direct Hebrew Wikisource
attribution specified there. Include the sidecar credit and terms from the
`Sheva-dagesh-sidecar/` row of `DATA-LICENSES.md` and from the sidecar README. That row
credits Al-Hatorah Mikraot Gedolot and, by Ben's decision of 2026-12-10, ends with this
sentence:

> With AlHatorah.org's written agreement, a work that uses the distinctions may give its
> license notice as "[...] is an adaptation of Miqra according to the Masorah and is
> licensed under CC BY-SA 4.0 (with sheva and dagesh distinctions as a derivative work by
> AlHatorah.org)", with the work's name in place of the [...].

Under that agreement the package may redistribute the sidecar under CC BY-SA 4.0, with
that notice in its installed notices. Whether a release includes the sidecar remains Ben's
release decision, as the "Release decision" row of "Decisions to record before the
relevant phase" says. Keep code and data terms distinct in installed notices, sdist and
wheel metadata. Follow the size and tooling documentation at release.
[Package build frontend](https://pypi.org/project/build/) · [Package resources](https://docs.python.org/3/library/importlib.resources.html)

Recommend CPython 3.13 as the first minimum, matching the current `ruff.toml` target,
subject to the portable module and the release test matrix. Test the minimum and each
newer stable CPython version supported by the release on Windows and Linux. Set
`requires-python` and the build backend's constraints to match the verified floor. A
lower floor is possible if the same shared code passes its installed checks there.
`mam` is already used on PyPI. Check availability and ownership of the prospective
`mam-reader` distribution name before recording it for publication. PyPI upload,
credentials, release ownership and future update cadence remain release decisions.
[Existing `mam` project](https://pypi.org/project/mam/)

## Implementation and verification sequence

1. **Freeze decisions and placement.** Ben approves the reader policies, first SDS coverage,
   and data layout below before their implementation. The executor records the assigned
   checkout paths and exact HEAD. Run `git rev-parse --show-toplevel`, `git rev-parse HEAD`,
   `git branch --show-current`, `git status --porcelain=v1 -z` and
   `git merge-base --is-ancestor a79584beb181a530865d566475097f7604522401 HEAD` from that
   checkout. Check ancestry of the approved plan and accepted SDS commit as each becomes
   required. Follow the applicable per-command Windows `safe.directory` rule. Stop on a
   mismatched checkout, unowned edits, or missing required inputs.
2. **Implement generic access and projection.** Add `py/mam_reader/__init__.py`,
   `py/mam_reader/corpus.py` and `py/mam_reader/projection.py`. Keep shared helper changes
   limited to the proved dependency closure. Add a differential test in
   `py/tests/test_mam_reader_projection.py` against independent source branch extraction
   across the corpus and existing renderer output where policies match. Assert that the
   corpus and every choice family used by the check are populated. Check raw retention,
   both book numberings and exact filtering, verse numbering, branch alternatives,
   layout boundaries, nested notes, and exact code-point order. A mechanical lint checks
   dispatch coverage against the current template roster and checks rejection of unknown
   shapes. Compare the full projection matrix, with matching option choices made explicit
   in the independent oracle. Existing `test_mpplus_alternative_oracle.py` demonstrates
   independent source extraction for another consumer.
3. **Integrate SDS.** Add `py/mam_reader/sds.py` as the package adapter once the upstream
   portable module is pushed. Obtain the on-demand golden command from its own published
   format documentation. Generate its scratch output twice for the same public inputs and
   compare bytes. In `py/tests/test_mam_reader_sds.py`, compare the full supported installed
   output, including the combined verses, both qamats choices and exception-bearing atoms,
   against those generated expected texts by reference and exact code points. Because
   the golden producer uses the accepted portable SDS implementation, this differential
   checks the package's integration and projection. Independent validation of the SDS
   rules belongs to acceptance of the upstream module and its cutover. Inspect that
   evidence before taking the dependency. Require missing golden data, an empty comparison,
   invalid forms, mismatched revisions and unsupported combinations to fail explicitly.
4. **Build from one source revision.** Add `packaging/mam-reader/pyproject.toml` and
   `packaging/mam-reader/README.md` for metadata and usage. Add `py/main_mam_package.py`
   with proposed command `stage --out $mamStage`. Stage the allowlisted package code,
   portable SDS source, manifest, data and notices into an empty scratch source directory
   outside the checkout. Record a build dependency lock or the exact tested build-tool
   versions with the build instructions. Use a standard backend with explicit package
   data and license files. The staged source and sdist must build independently of the
   repository. The end-user installation targets the wheel or sdist. Staging and build
   products stay outside the tracked data trees.
5. **Check the actual archives and their installs.** With `$mamStage` and `$mamDist`
   absolute scratch paths, run `./.venv/Scripts/python.exe py/main_mam_package.py stage --out $mamStage`
   then `& $mamBuildPython -m build --outdir $mamDist $mamStage`, where `$mamBuildPython`
   is an absolute interpreter of a separate build venv. Inspect both archives against
   the allowlist and their manifests, licenses, metadata and file hashes. From an empty
   directory outside the checkout, install the wheel and the sdist into separate fresh
   venvs. Use `& $mamWheelPython -m pip install --no-index --no-deps $mamWheel` and
   `& $mamSdistPython -m pip install --no-index --no-deps --find-links $mamBuildWheelhouse $mamSdist`.
   Supply the verified build requirements in `$mamBuildWheelhouse`. All command variables
   are absolute paths for the named interpreters, artifacts and directories. Run the same
   installed consumer smoke script with both interpreters using `-I`, with the repository
   and any sibling repos unavailable. Use the public API to enumerate books, read a raw
   record and project the full supported set, including SDS. Check import origin, archive
   contents, data access and absence of undeclared runtime dependencies. Add the
   archive allowlist check as a mechanical lint and run the supported Python/OS matrix.
6. **Integrate and leave release ready.** Before each commit run `git diff --check` and
   `./.venv/Scripts/python.exe -m black` on the changed Python paths. Run
   `./.venv/Scripts/python.exe py/main_test.py py/tests/test_mam_reader_projection.py py/tests/test_mam_reader_sds.py py/tests/test_product_scopes.py`
   once both new tests exist, and the applicable subset at earlier steps. If shared code
   changes reach MAM-parsed, regenerate with `./.venv/Scripts/python.exe py/main_parse.py ws`.
   If shared code reaches the sidecar use or Phonetic MAM, run
   `./.venv/Scripts/python.exe py/main_phonetic_mam.py check` and the owning step's focused
   regeneration in the authorized environment. No ordinary package check may read nonpublic
   inputs. Use `py/product_scopes.py` to record actual reach and check any other consumers
   affected by shared changes. Existing output bytes under `MAM-parsed/`, `MAM-simple/`,
   `Phonetic-MAM/`, `Sheva-dagesh-sidecar/` and `gh-pages/` are expected to be unchanged.
   Investigate every tracked generated diff before integration. Commit coherent changes on
   `main` in the full clone, fetch origin, merge moved `origin/main`, rerun owed checks and
   push normally. A linked worktree follows its documented integration sequence. The last
   commit of the push records any broad checks left to the nightly trial and the reason.
   The executor records compatibility, measured artifact sizes and release evidence in the
   maintained plan and reads the thin issue back before any authorized issue update. Ben
   decides when to publish. Existing Pages and Wikisource remain outside the release path.

## Decisions to record before the relevant phase

| Status | Decision and responsible phase |
|---|---|
| Requested 2026-12-03 | Ben requested the standalone plan and thin issue for a package with MAM-parsed plus reader conveniences and shared SDS. |
| Proposed for implementation | Ben approves the `Projection and defaults` options, including qere, and the first SDS coverage under `SDS interface and coverage`. The executor freezes the approved behavior in this plan before implementing it. |
| Proposed for implementation | Ben approves the bundled full corpus and compatible external-directory override under `Package contents, versioning and distribution`. The executor confirms actual artifact measurements and the tested Python floor. |
| Dependent on upstream acceptance | The SDS owner supplies the portable module, its stable contract and independently validated cutover evidence, and the on-demand golden command. The package executor records the accepted revisions before integrating SDS. |
| Release decision | Ben confirms sidecar distribution terms, the distribution name, the verified support matrix and who publishes. The release owner records those decisions and obtains authorization for the upload. |
