# SDS ports to five cloud-available language targets

State: live; research complete, implementation awaiting Ben's explicit authorization

Ben requested research and a plan on 2026-12-08, excluding Python and JavaScript and
requiring cloud work without installations on his local machine. Codex owns this plan's
focused checks, commit and normal push. Writing and pushing this document authorizes no
port implementation, package release, deployment, issue filing or corpus change. The
five targets selected below are **TypeScript, Shell (Bash), Java, C++ and C**.
Shell is a publisher language family; Bash is the selected implementation profile,
not a separately measured language ranking.

## Checkout, ownership and inputs

The actual source, development and integration checkout for this planning session is the
cloud full clone `/workspace/MAM-basics`, origin `https://github.com/bdenckla/MAM-basics.git`.
It started clean on branch `work` at `cb878aef91e692d5561435f00021f73b75868e45`.
Fetching `origin/main` and fast-forwarding the clean branch brought HEAD to
`0641e88deba4a04447fe392d2f63dc7b60d07336`, also the commander-supplied source commit.
`git merge-base --is-ancestor 0641e88deba4a04447fe392d2f63dc7b60d07336 HEAD` passed;
HEAD equalled that commit and status was clean immediately before this plan was written.
The Windows path supplied as commander context was never accessed.

One fresh cloud executor owns implementation and integration after authorization. Use an
agent-owned full clone at `/workspace/MAM-basics`, or record its actual replacement path
before work. A linked development worktree is supported: record its absolute path and its
home clone's absolute integration path and interpreter, and follow the canonical
`dot-claude/skills/linked-worktrees/` skill and `references/integration.md`. Never infer
that this session's `/tmp` files, installed binaries, environment or checkout survive a
handoff. Re-probe them. No task in this plan requires Ben's personal computer.

Before editing, read `AGENTS.md`, `doc/review-trial.md` ("Focused work and nightly checks"),
`doc/agent-planning-principles.md` ("Generated Outputs Are the Tests"), and the canonical
`dot-claude/skills/iterative-document-editing/SKILL.md` and
`dot-claude/skills/hebrew-prose/SKILL.md`, including its `references/mam-basics.md`,
`references/core-rules.md` and `references/verifying.md`. These were read for this plan.
Read `doc/phonetic-mam-sds.md`, `Sheva-dagesh-sidecar/README.md`,
`in/sheva-dagesh-sidecar/README.md` ("Rules"), `DATA-LICENSES.md`, and `LICENSE`.
The existing `doc/PLAN-pip-installable-mam.md` concerns a Python reader/package; it is
related context, not a suitable home for this distinct five-port undertaking.

The required code/data baseline is `0641e88deba4a04447fe392d2f63dc7b60d07336` plus the
commit introducing this plan (find it with `git log --diff-filter=A --format=%H --
doc/PLAN-sds-language-ports.md`). Verify both are ancestors before implementing.
If newer main changes the contract or data, inspect those changes and record the actual
implementation baseline. Revision arguments to the golden generator are provenance
labels supplied by the caller, not automatic verification of checkout contents.

| Input | Provenance and use | Disposition |
| --- | --- | --- |
| Python `py/phonetic_mam/sds.py`, `apply_sds` | Source-shaped SDS reference, including local closed schema tables | Inspected at required baseline |
| JavaScript `js/sds.mjs`, `applySds` | Second executable reference, its own traversal and schema tables | Inspected and executed |
| `doc/phonetic-mam-sds.md` | Public source-v2 API, sidecar addresses and golden formats | Contract for all five ports |
| `MAM-parsed/plus/*.json` | Tracked public generic source, all 39 books in 24 files | Read only |
| `Sheva-dagesh-sidecar/*.json` | Tracked source-v2 exception forms and addresses | Read only, same recorded revision |
| `py/phonetic_mam/sds_golden.py`, `source_sidecar.py`; `js/check-sds-golden.mjs` | Maintained whole-corpus differential tooling | Reuse; scratch outputs only |
| GitHub Innovation Graph and Linguist, pinned below | Popularity measurements and category definitions | Primary research sources |

No private input or online Bible fetch is needed. Keep `py/phonetic_mam/sds.py`,
`js/sds.mjs`, all corpus/sidecar files, `Phonetic-MAM/`, `gh-pages/` and other generated
products unchanged. An unexpected tracked diff is a finding, not an output to accept.

## Popularity decision and reproducible evidence

Codex's selection decision, 2026-12-08: use the newest quarter present in the primary
[GitHub Innovation Graph CSV](https://github.com/github/innovationgraph/blob/8d31adc0dd85e8580c2e4659a3c5ddc888abdc44/data/languages.csv)
at repository commit `8d31adc0dd85e8580c2e4659a3c5ddc888abdc44`
(commit date `2026-11-23T21:28:34-08:00`). The newest period is **2026 Q2,
April 1 through June 30**. This is a current available publication, with reporting lag;
it is not a claim about live December usage. The
[publisher's datasheet](https://github.com/github/innovationgraph/blob/8d31adc0dd85e8580c2e4659a3c5ddc888abdc44/docs/datasheet.md),
"Programming languages" and "Representativeness", defines `num_pushers` as unique
developers in each economy making at least one push to a public repository containing
the language during the quarter. A push to a multilingual repository can count for
several languages; this does not measure authorship of a particular language's code.

Rank by **the sum of published `num_pushers` across non-EU economy rows** for that
quarter, filtering to `language_type == "programming"`. Exclude the EU regional row
to avoid combining it with constituent economies. There are 186 reporting non-EU
economies across the selected quarter's language data. The result is an aggregate of
published counts, subject to the publisher's 100-developer reporting threshold, mode
IP-location assignment, and exclusion of inauthentic/automated activity. It is not an
unsuppressed global census, a survey of all programmers, a count of jobs, or market share.
It favors public GitHub activity, including repositories with incidental support files.
No percentages are inferred from these overlapping language populations.

The Stack Overflow 2025/2026 technology endpoints and GitHub Blog Octoverse 2025 endpoint
returned cloud proxy CONNECT 403 during research. No claim below relies on their unread
contents. Innovation Graph's publisher-owned repository was accessible instead.

Category policy: count TypeScript separately because the publisher does and Ben excluded
JavaScript by name. Its shared JavaScript runtime is disclosed below. HTML and CSS are
`markup`, and plain SQL is `data` in the
[primary Linguist definitions](https://github.com/github-linguist/linguist/blob/a222cb962aa0ee107021a2a5f612e37b2dca8383/lib/linguist/languages.yml),
so they are outside this metric. PLpgSQL is a separate procedural language, shown below.
Keep the publisher's Shell programming family eligible and implement Bash.
This does not assert Bash-only popularity. Assembly is also a programming family,
but ranks below the five selected available targets.
PowerShell and Batchfile remain separate categories. Exclude build/configuration and
template DSLs as port host targets: Dockerfile, Makefile, CMake, Procfile, HCL, Nix and
Mako. They can invoke general-purpose programs but are not the intended host-language
population for this reusable tree-processing algorithm. This is an explicit scope
decision on top of the publisher's broader `programming` label.

Every programming-category row down to the fifth eligible, available target is shown;
the rank retains Python, JavaScript and all exclusions rather than renumbering them away.

| Rank | Category | Aggregate pushers | Selection or exclusion |
| --- | --- | ---: | --- |
| 1 | JavaScript | 6,162,445 | Excluded by Ben; existing reference |
| 2 | Python | 4,509,915 | Excluded by Ben; existing reference |
| 3 | TypeScript | 3,025,534 | Selected; Node executes erasable TypeScript |
| 4 | Shell | 2,353,843 | Selected; Bash profile with jq for JSON transport |
| 5 | Dockerfile | 1,819,686 | Build/configuration DSL |
| 6 | Java | 1,062,585 | Selected; the installed `jdk.compiler` module compiles through `java -m` despite absent `javac` launcher |
| 7 | C++ | 930,908 | Selected; compiled and ran with G++ |
| 8 | C | 874,642 | Selected; compiled and ran with GCC |

Later rows do not affect this cutoff. C# is rank 13 (525,956) and PHP rank 12
(547,998); neither has an interpreter/compiler found in this image. No `dotnet`,
`csc`, `mcs`, `mono` or `php` command was found. Go is rank 19 (369,814), but the installed
`/usr/bin/go` is the GNU Go board game, not a Go compiler. GNU Assembly compiled and
executed, but its family ranks 26 (153,572), below C. Those availability observations
do not justify substituting lower-ranked languages. For context,
HTML's aggregate is 7,364,648 and CSS's is 5,815,667 before the programming-type filter.
These are dated observations at the pinned research revision, not maintained corpus gates.
A different popularity metric, exclusion of families, or another cloud image can change
the answer; this plan does not claim a universal top five.

To reproduce in cloud scratch space, fetch the pinned CSV and save the following small
research program as `.novc/sds-rank.py` (a real file, not an inline interpreter command).
Use the latest published quarter only when deliberately revisiting the dated selection.

```sh
mkdir -p .novc/sds-research
curl -fsSL https://raw.githubusercontent.com/github/innovationgraph/8d31adc0dd85e8580c2e4659a3c5ddc888abdc44/data/languages.csv -o .novc/sds-research/languages.csv
.venv/bin/python .novc/sds-rank.py
```

```python
import collections
import csv
from pathlib import Path

with Path(".novc/sds-research/languages.csv").open(encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream))
quarter = max((int(r["year"]), int(r["quarter"])) for r in rows)
counts = collections.Counter()
for row in rows:
    if ((int(row["year"]), int(row["quarter"])) == quarter
            and row["iso2_code"] != "EU"
            and row["language_type"] == "programming"):
        counts[row["language"]] += int(row["num_pushers"])
print("Quarter:", quarter)
for rank, (name, count) in enumerate(counts.most_common(), 1):
    if rank <= 29:
        print(rank, name, count)
```

## Actual cloud toolchain probes

On this cloud instance, `command -v`, version commands, directory inspection and scratch
program execution established the following. No package manager installation was run.
The scratch probes contain no SDS logic. A version string alone was not used as execution
proof for the five targets.

| Purpose | Executable and observed version | Execution evidence |
| --- | --- | --- |
| Python reference/checks | `/workspace/MAM-basics/.venv/bin/python`, Python 3.13.15 | Golden generation and existing focused tests ran |
| JavaScript reference and TypeScript runtime | `/opt/codex/runtimes/codex-primary-runtime/dependencies/node/bin/node`, v24.19.0 | JS corpus check; a `.ts` file with a typed binding executed |
| Shell | `/usr/bin/bash`, 5.2.37(1)-release | Scratch script ran under `LC_ALL=C.utf8` |
| JSON transport | `/usr/bin/jq`, jq-1.7 | Round-tripped JSON types and supplementary Unicode; `explode`/`length` counted code points |
| Java | `/usr/bin/java`, OpenJDK 21.0.12.1; `java -m jdk.compiler/com.sun.tools.javac.Main -version`: javac 21.0.12.1 | Compiled a `.java` file to a class, ran the class, and ran the source-file launcher |
| C | `/usr/bin/gcc`, Debian 14.2.0-19, GCC 14.2.0 | C17 program compiled with warnings as errors and ran |
| C++ | `/usr/bin/g++`, Debian 14.2.0-19, GCC 14.2.0 | C++20 program compiled with warnings as errors and ran |

`tsc` is absent. Node's type stripping supplies TypeScript execution, **not static type
checking**; use erasable annotations/interfaces and avoid features requiring transpilation.
No `npx` download is a hidden prerequisite. The Java executable directory lacks a
`javac` launcher, but `java --list-modules` exposed `jdk.compiler`; direct module
invocation proved the compiler works. A PATH-only search would have wrongly excluded
Java. Perl 5.40.1 with JSON::PP 4.16 and Tcl 8.6.16 also executed, but
rank below the selected targets. The installed `/usr/bin/go` rejected `go version` with
"Go: Unknown option: version"; a command named `go` is not availability evidence.

`json-c` development headers/pkg-config metadata and `nlohmann/json` headers were absent.
For native JSON, propose vendoring only `yyjson.c`, `yyjson.h` and its MIT license from
[yyjson 0.12.0](https://github.com/ibireme/yyjson/tree/8b4a38dc994a110abaec8a400615567bd996105f),
peeled commit `8b4a38dc994a110abaec8a400615567bd996105f`. Its license and length-aware
string/deep-copy APIs were inspected; it was neither installed nor compiled here.
Vendoring this source is a future implementation dependency, not an already-present
library claim. GCC/G++ are already usable without adding a toolchain.
If this dependency cannot be obtained in a future cloud session, report that blocker;
do not fall back to Ben's machine or silently change the JSON representation.

For Java JSON, propose Gson 2.13.1 from Maven Central, with source release
[gson-parent-2.13.1](https://github.com/google/gson/tree/257bee9eff81889893ca02a6925aa1b620378e9e),
peeled commit `257bee9eff81889893ca02a6925aa1b620378e9e`. Its Apache-2.0 license and
`JsonElement.deepCopy` API were inspected. The jar is a future cloud scratch dependency,
not an installed-library claim; no Maven/Gradle installation is needed. Preserve the
upstream license/notices with any distributed dependency. Obtain it and compile the
Java client during authorized implementation, or report its absence.

## Existing SDS: inspection versus runtime evidence

Source inspection confirms an implemented Python `apply_sds` in
`py/phonetic_mam/sds.py` and an exported JavaScript `applySds` in `js/sds.mjs`.
They validate source verse/sidecar shapes, collect eligible atom fragments through
templates and alternatives, apply rule/exception distinctions, reconcile shared-site
votes and duplicate aliases, then modify a deep copy (`deepcopy`/`structuredClone`).
The interface document agrees with those entrypoints. Python also exposes the legacy
`apply_projected_sds`; the proposed ports cover the current **source-v2** interface,
not a new projected-v1 public API.

Runtime validation, separately performed at `0641e88deba4a04447fe392d2f63dc7b60d07336`
from `/workspace/MAM-basics` using the repository's existing environment:

```sh
.venv/bin/python py/main_phonetic_mam.py sds-golden --all-books --format source-v2 --source-revision 0641e88deba4a04447fe392d2f63dc7b60d07336 --sidecar-revision 0641e88deba4a04447fe392d2f63dc7b60d07336 --output-dir .novc/sds-plan-baseline
node js/check-sds-golden.mjs .novc/sds-plan-baseline/sds-golden-v2.ndjson Sheva-dagesh-sidecar
.venv/bin/python py/main_test.py py/tests/test_sds_source.py -q
```

Python generated the scratch file successfully; Node reported **23,202 matching verses
across 39 books, including every source field and code point**; the focused suite
reported **3 passed**. A separate direct count of raw plus chapter/verse keys, excluding
pseudo-verses `0` and `תתת`, also counted 23,202 real verses and 39 book groups; golden
identities were unique. That additional check compared counts and uniqueness, not a
separate book-name identity mapping. No invalid-input campaign was run in this session.
These observations verify present execution and agreement, not independent linguistic
correctness: goldens derive `expected` from Python and JavaScript follows the same policy.

## Shared semantic contract: preserve the current policy

All five implementations accept the same JSON-shaped source-v2 data and return a fresh
complete verse envelope. Require exactly `book`, `chapter`, `verse`, `row`; `row` is three
arrays in C/D/E order. Require exactly `schema`, `book`, `chapter`, `verse`, `entries` for
the sidecar bundle, with schema `mam-sheva-dagesh-sidecar-v2` and matching identity.
Use the closed 39-book set. Entries contain exactly `path`, `offset`, `form`.
Keep scalar types distinct: booleans are not integer positions; reject fractions,
negative offsets/indices, zero chapter/verse, missing and unknown fields. Match the two
references on their common JSON domain. Python's unbounded integers and JavaScript's
safe-integer limit differ outside it: do not invent large-index semantics. Record any
observed cross-reference disagreement before choosing behavior; that decision belongs
to Ben if it changes policy. Error prose need not be byte-identical.

Offsets count Unicode code points, never UTF-8 bytes, UTF-16 units or grapheme clusters.
A typed path distinguishes array index `2` from object key `"2"`; it starts at `row`,
has initial integer `2`, and includes literal `tmpl_params` and parameter keys as needed.
Key an exception by the first Hebrew letter's `(path, offset)` alone. Validate forms
against the complete reduced atom, including atoms spanning strings and templates.
Do not add a hidden per-entry verse identity: an entry from elsewhere that fits the
current location/form is applied, as the existing contract documents.

Preserve every unrelated code point and its stored order. Full text is never Unicode
normalized. In reduced dependency forms, use SDS's exact keep/drop sets and stable
priority order; both dagesh code points have equal priority. General MAM-normal order is
defined by `py/mb_cmn/uni_denorm.py`, `give_std_mark_order`/`has_std_mark_order`. Rafe is
preserved in full source text but dropped from SDS's reduced form. Retain the current
closed character classification, including U+034F and U+FB1E and explicit U+05C8/U+05C9
support even on Unicode libraries predating their names. Do not use host normalization
or a changing host Unicode category database to expand accepted Scripture characters.
For explicit silluq-position validation, reproduce the baseline's finite accepted mark
set/category intersection and scaffold check. Unrelated apparatus strings can contain
supplementary code points; preserve them, and reject unexpected Scripture characters
as the references do. Keep embedded NUL representable in copied strings by storing
lengths/encoded JSON, not C-string assumptions or raw shell variables.

Preserve 2B and R1–R4 in `apply_rules`/`applyRules`: initial-letter shewa is vocal;
interior shewa is vocal on a dotted letter or after a letter with shewa; remaining
shewa sites rest, and all rest when the atom's letters end in the Tetragrammaton.
A begadkefat dot is qal initially or after a letter with shewa and ḥazaq otherwise;
other dotted letters are ḥazaq except vav, he and alef. Supply only U+05B0 to U+05C8
and U+05BC to U+05C9 substitutions. An exception supplies the complete distinctions,
must actually differ from the rules, and may not contain duplicate shewa/dot sites.
Do not infer new exceptions, vowel/stress policy or theological pronunciations.

### Closed template inventory and branches

The executable inventory authorities are Python `_SOURCE_REQUIRED_PARAMS`,
`_SOURCE_OPTIONAL_PARAMS`, `_SOURCE_TEXT_FIELDS`, `_SOURCE_BOUNDARIES`, `_SOURCE_COPIES`,
and JavaScript `defineTemplates`/`TEMPLATES`. Every port carries the full baseline table
of required/optional parameters, not merely names seen in today's corpus. Resolve ASCII
double quotes in template names to gershayim for dispatch only; keep the stored name.
Validate the entire tree, including C/D and copied apparatus. Traverse only eligible
Scripture in E. This inventory is exhaustive by role:

| Role | Names and selected fields |
| --- | --- |
| Inline Scripture | `מ:אות-ג`, `מ:אות-ק`, `מ:אות תלויה`, `מודגש`, `מ:סיום בטוב`, `נוסח`, `מ:הערה-2`, `מ:סילוק לפני געיה`: parameter `1` |
| Ordinary qere | `כו״ק`, `קו״כ`, `מ:כו״ק מיוחד`: parameter `2` |
| Trivial ketiv/qere | `מ:קו״כ-אם-2`: both `1` and `3`; preserve unpointed `2` |
| Poetic stress helpers | `מ:דחי`, `מ:צינור`: both stored parameters `1` and `2` for SDS annotation |
| Qamats alternatives | `מ:קמץ`: both `ד` and `ס` |
| Dual cantillation | `מ:כפול`: both `א` and `ב`; preserve combined `כפול` |
| Qere without ketiv | `קרי ולא כתיב`: plain `2`, with validated bracketed copy `1` and mark aliases |
| Special-letter copies | `מ:אות-מיוחדת-במילה`: interrupted `1` and continuous `2`; validate the flattening, including wrapper and punctuation rules, and apply aliases |
| Atom boundaries, text copied | `מ:אין פרשה בתחילת פרק`, `מ:אין פרשה בתחילת פרק בספרי אמ״ת`, `מ:אין רווח של פרשה בתחילת פרשת השבוע`, `סס`, `ססס`, `פפ`, `פפפ`, `מ:ששש`, `ר0`–`ר4`, `מ:פסק`, `מ:מקף אפור`, `כתיב ולא קרי` |
| Copy without boundary | `מ:נו״ן הפוכה`, `מ:פסוק`, `מ:עלייה`, `מ:ספר חדש`, `מ:רווח בתרי עשר בפסוק הראשון`, `מ:רווח לספר בתהלים בפסוק הראשון`, `מ:קישור בהערה`, `מ:קישור פנימי בהערה`, `ש`, `מ:לגרמיה-2` |

Literal space, maqaf and gray maqaf split atoms. Literal `__` supplies no event;
U+05C6 followed by `__` closes the pending atom. Inline fragments join across strings
and eligible wrappers. At choices, retain each alternative with its unfinished atom's
incoming context, share/deduplicate completed fragments, and join only open suffixes.
An exception anchored before a choice must match every alternative at that address.
Reconcile votes for every stored shewa/dot site, including unchanged votes, and reject
conflicts. Validate bracketed-qere/special-letter duplicates before annotation; mirror
only the two changed point values into their aliases. Preserve all inactive data.
`good_ending_plus` is outside the verse inventory, although its template is recognized.
SDS's traversal of both stored stress-helper parameters is its existing annotation
contract; it introduces no new branch-selection policy for other consumers.

Reject unknown templates/parameters, malformed duplicates or silluq scaffolds,
premarked eligible Scripture, unclassified Scripture characters, duplicate addresses,
absent/ineligible addresses, form mismatches, redundant entries and conflicting votes.
Do not partially mutate either input on success or failure, share mutable descendants
with the output, or silently recover by skipping a branch or exception.

## Per-language APIs, representation and implementation stages

All paths below are **proposed new files**, not files implemented by this session.
All clients and checkers use GPL-3.0-only SPDX notices like the existing SDS clients.
Native JSON dependency files retain yyjson's MIT notice under `third-party/yyjson/`;
record their upstream revision. Gson retains Apache-2.0 and upstream notices; record
the jar coordinate and release revision in the Java client documentation. These
dependencies do not relicense the GPL-3.0-only clients. MAM forms, sidecars and golden
data retain CC-BY-SA 4.0, Hebrew Wikisource attribution and credit to Al-Hatorah Mikraot Gedolot under
`Sheva-dagesh-sidecar/LICENSE.md` and `DATA-LICENSES.md`. Preserve golden manifest
attribution. No package registry publishing or new data-licensing policy is included.

Every port follows four natural stages: (A) representation, closed schema and error
boundary; (B) Unicode rule kernel, reduced forms and sidecar validation; (C) complete
tree/branch/alias traversal and fresh-result application; (D) CLI transport, whole-corpus
and rejection differential checks, documentation and integration. Complete A–D per
language and update this plan in the same commit as each phase's work. Acceptance is
the shared criteria below plus the language-specific points in this table.

| Target | API, JSON and error behavior | Source/dependencies; A–D emphasis and acceptance |
| --- | --- | --- |
| TypeScript | `applySds(verse: JsonValue, sidecar: JsonValue): Verse`; exported `SDSError extends Error`. Define recursive JSON types and narrowed validated verse/entry types; runtime validation is mandatory. Return a fresh native JS object tree. | `ts/sds.ts`, `ts/sds-cli.ts`; Node built-ins only, erasable TypeScript. A: closed runtime guards and readonly inputs. B: `Array.from`/code-point iteration, never UTF-16 offsets. C: typed paths/fragments/votes and `structuredClone`. D: execute `.ts` directly with observed Node; disclose unavailable `tsc` rather than claiming type checking. Must contain its implementation, not import/delegate SDS to `js/sds.mjs`. Shared runtime/design limits independence. |
| Shell (Bash) | Sourced `sds_apply VERSE_JSON_FILE SIDECAR_JSON_FILE` emits one complete JSON result on stdout. Return 0 success, 2 `SDSError` input failure, 3 infrastructure failure; diagnostics on stderr, no partial result. Files remain read only. | `shell/sds.bash`, `shell/sds-json.jq`, `shell/sds-cli.bash`; Bash 5.2 and jq 1.7 only. A: jq encodes typed tree-node records, keeping strings JSON-escaped and paths typed. B: integer code-point arrays from `explode`, rebuilt with `implode`; no raw NUL storage. C: Bash owns rule decisions, schema policy, branch traversal, pending fragment sets, aliases and votes; jq is JSON/Unicode transport, not a hidden SDS implementation. D: bounded scratch storage and a streaming checker, batching jq work per verse rather than per point. Verify under `LC_ALL=C.utf8`; measure corpus cost, without promising an unmeasured time budget. |
| Java | `public static JsonObject Sds.applySds(JsonElement verse, JsonElement sidecar)`; exported `SDSError extends IllegalArgumentException`. Use Gson objects, arrays and distinct primitive/null kinds; return an independently owned `deepCopy` tree. | `java/org/mam/sds/Sds.java`, `SDSError.java`, `SdsCli.java`; Java 21 and Gson 2.13.1 only. A: complete runtime type/schema guards, explicit JSON number validation rather than coercive getters. B: `String.codePoints()` and `new String(int[], offset, count)`, never UTF-16 indices for sidecars. C: immutable typed path records and per-call fragment/vote maps; no global mutable data or JS/Python subprocess. D: compile through the verified `jdk.compiler` module with `--release 21 -Xlint:all -Werror`, then execute with the Gson jar on the classpath. Verify deep-copy behavior and code-point diagnostics. |
| C++ | `sds::Document apply_sds(const yyjson_val *verse, const yyjson_val *sidecar)`; `Document` owns a `yyjson_mut_doc` through an RAII deleter; throw `sds::SDSError : std::runtime_error` for invalid input. Inputs remain owned by callers. | `cpp/sds.hpp`, `cpp/sds.cpp`, `cpp/sds_cli.cpp`; C++20 standard library and vendored yyjson. A: explicit JSON kinds and const access, error-safe ownership. B: length-aware UTF-8 decoding to `uint32_t` points. C: value-based typed paths and stable ordering, native C++ traversal without calling the C SDS kernel. D: compile with warnings as errors and exercise error cleanup under sanitizers as available. Returned storage must remain valid after input documents are freed. |
| C | `sds_status sds_apply(const yyjson_val *verse, const yyjson_val *sidecar, yyjson_mut_doc **out, sds_error *error)`; `*out` is NULL on failure, caller frees success with `yyjson_mut_doc_free`; separate invalid-input and allocation/I/O statuses. Error struct carries owned/caller-bounded message and contextual path under a documented lifetime. | `c/sds.h`, `c/sds.c`, `c/sds_cli.c`; C17, libc and vendored yyjson. A: lengths, checked allocation and complete unwind. B: UTF-8 point arrays/byte-offset maps, explicit type checks. C: fragment/pending/vote ownership and typed path equality; clone strings into output-owned storage. D: clean success/failure lifetimes with AddressSanitizer/UBSan if supported; no libc byte indexing used as a sidecar offset. |

The native build description is proposed at `native/sds/Makefile`; outputs go only to
`.novc/sds-build/`. Compile yyjson once with GCC as C17, then link its object into the
C and C++ clients. Share JSON/transport infrastructure where helpful, but
keep each language's SDS policy/traversal implementation distinct. Dependency sharing
also limits the independence of JSON parsing failures across those clients.

## Verification and acceptance for all five

Extend the existing workflow, not a collection of hand-authored expected examples.
Propose `py/main_sds_port_check.py` as the cloud orchestration entrypoint and targeted
differential/lint modules under `py/tests/`. All pytest invocation remains through
`py/main_test.py`; do not add path hacks or use bare pytest. New CLI wrappers accept
NDJSON requests `{"verse": ..., "sidecar": ...}` and emit
`{"ok": true, "result": ...}` or `{"ok": false, "error": {"kind": "SDSError", "message": ...}}`.
Malformed transport/infrastructure errors fail the process nonzero. A valid request
with invalid SDS input returns its rejection record without a partial result. This
transport is checker glue, not an expansion of the public SDS semantic API.

The checker must:

1. Reuse `sds-golden --all-books --format source-v2`, retaining revision labels and
   attribution, then run the existing Node checker before any port comparison. Rebuild
   sidecar bundles by book/chapter/verse from that exact sidecar revision. Re-run Python
   directly on each case and compare each port both to Python and the JS result.
2. Establish the exact expected identity set from raw `MAM-parsed/plus` book groups and
   chapter/verse keys, using the canonical MAM book-name mapping. Exclude pseudo-verses
   `0` and `תתת` and `good_ending_plus`. Require exact set equality, no duplicates, all 39
   books, no extra or omitted cases, and no unused entries. Today's 23,202 is a dated
   observation, never a permanent pinned population or hash gate. The existing Node
   checker alone misses omission of a verse with no sidecar entries; close that gap in
   the new orchestration rather than declaring Node's count a completeness proof.
3. Compare decoded envelopes recursively: exact field sets, scalar kinds, array lengths
   and order, and code points in every string, including copied fields. JSON object key
   order and equivalent JSON escapes are not semantic differences. Report book, chapter,
   verse, typed field path and first differing code-point offset with U+ values.
4. Verify both inputs' trees before/after each call, on success and rejection, and verify
   that changing/freeing a result cannot alter an input or invalidate the result's data.
   Use a recursive fold/inverse relation and changed-site census against input to show
   only the two approved point substitutions occurred, including duplicate copies.
5. Perform differential rejection probes by mechanically mutating real corpus cases:
   missing/extra fields, wrong scalar types, identities/schema, templates/parameters,
   premarked Scripture, bad code points/scaffolds/copies, duplicate/moved/absent addresses,
   nonmatching/redundant forms and shared-site conflicts. Compare accept/reject and
   successful values with **both** references; do not prescribe new expected behavior
   or silently choose a reference when they disagree. Differential Unicode probes may
   alter copied text to expose byte/unit offsets and preservation; expected outcomes
   still come from both references. No example-based expected-output fixtures.
6. Add lint-shaped comparisons of each port's complete book/template/parameter/role and
   character-classification tables against the authoritative schema. Corpus execution
   does not prove coverage of recognized templates/branches absent from that corpus.
   Compare declarative inventories including optional fields, and use reference-backed
   differential constructions for uncovered branch combinations. No alternate rules
   inferred from successful port agreement.

Acceptance requires zero unexplained value/rejection differences, complete current-corpus
coverage, preservation/immutability checks, full inventory parity and each target's actual
cloud execution. Native memory failures are failures even when output matches.
Report check time, recurrence (change-triggered), known catches and oracle limitations
for any new recurring check, following "Diagnostic value per recurring minute" in
`doc/agent-planning-principles.md`. Avoid adding five expensive corpus runs to every
default suite run; keep cheap table/source lints there and whole-corpus port checks on
SDS/dependency/schema changes. Record timings before considering nightly inclusion.

Port agreement measures faithful translation of an accepted policy. It cannot prove
the policy's linguistic correctness or the original sidecar's judgments. Independent
correctness work needs separately sourced evidence and Ben's authorization for changed
Hebrew interpretation; it must not be smuggled into port acceptance or a new golden
baseline. Preserve the references and investigate disagreements without rewriting goldens
to agree with a port.

## Cloud commands and integration handoff

Run commands from the recorded development checkout root. A full clone uses its own
`/workspace/MAM-basics/.venv/bin/python`; this session resolved it to
`/workspace/.cloud-setup/python/cpython-3.13.15-linux-x86_64-gnu/bin/python3.13`.
A linked worktree uses its home clone's interpreter by absolute path, with current
directory still at the worktree root. Re-probe versions and execute small programs
before accepting a different image; the current version table is not a setup guarantee.
If a required toolchain is absent, choose another cloud image and re-probe or report a
blocker. Do not install anything on Ben's machine.

Baseline and tool checks (existing commands):

```sh
pwd
git rev-parse --show-toplevel HEAD
git branch --show-current
git status --porcelain=v1 -z
git merge-base --is-ancestor 0641e88deba4a04447fe392d2f63dc7b60d07336 HEAD
.venv/bin/python --version
node --version
bash --version
jq --version
gcc --version
g++ --version
java --version
java -m jdk.compiler/com.sun.tools.javac.Main -version
```

At the authorized implementation start, record the plan's introducing commit and verify
its ancestry as well. Freeze current input/code HEAD and clean status. For current
checkout inputs, regenerate the scratch reference rather than copying this session's
scratch file or mislabelling changed data with the old revision:

```sh
sds_input_rev=$(git rev-parse HEAD)
.venv/bin/python py/main_phonetic_mam.py sds-golden --all-books --format source-v2 --source-revision "$sds_input_rev" --sidecar-revision "$sds_input_rev" --output-dir .novc/sds-ports
node js/check-sds-golden.mjs .novc/sds-ports/sds-golden-v2.ndjson Sheva-dagesh-sidecar
.venv/bin/python py/main_test.py py/tests/test_sds_source.py -q
```

After implementation only, the following are the **proposed** exact build/check
interfaces. Implement them in stage D; none is claimed to exist at the research baseline.
The orchestrator selects `node ts/sds-cli.ts`, `bash shell/sds-cli.bash`, or the relevant
native executable `.novc/sds-build/sds-{cpp,c}-cli`, or
`java -cp .novc/sds-build/java:.novc/sds-deps/gson-2.13.1.jar org.mam.sds.SdsCli`.
It must keep each process streaming across cases and bound scratch files/memory without
retaining the whole corpus.

```sh
mkdir -p .novc/sds-deps .novc/sds-build/java
curl -fsSL https://repo.maven.apache.org/maven2/com/google/code/gson/gson/2.13.1/gson-2.13.1.jar -o .novc/sds-deps/gson-2.13.1.jar
java -m jdk.compiler/com.sun.tools.javac.Main --release 21 -Xlint:all -Werror -cp .novc/sds-deps/gson-2.13.1.jar -d .novc/sds-build/java java/org/mam/sds/*.java
make -f native/sds/Makefile BUILD_DIR=.novc/sds-build
node ts/sds-cli.ts --help
bash shell/sds-cli.bash --help
.novc/sds-build/sds-cpp-cli --help
.novc/sds-build/sds-c-cli --help
java -cp .novc/sds-build/java:.novc/sds-deps/gson-2.13.1.jar org.mam.sds.SdsCli --help
.venv/bin/python py/main_sds_port_check.py --port typescript --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
.venv/bin/python py/main_sds_port_check.py --port shell --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
.venv/bin/python py/main_sds_port_check.py --port cpp --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
.venv/bin/python py/main_sds_port_check.py --port c --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
.venv/bin/python py/main_sds_port_check.py --port java --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
```

Use `-std=c17`/`-std=c++20`, `-Wall -Wextra -Werror`; keep dependency compilation
separate from application warnings. Offer a native sanitizer build using
`-fsanitize=address,undefined -fno-omit-frame-pointer` after probing support; exercise
both success and rejection cleanup paths.
Use `bash -n shell/sds.bash shell/sds-cli.bash` for shell syntax. A TypeScript static
compiler check remains unexecuted unless an existing cloud image supplies `tsc` and its
version is recorded; do not imply Node execution replaces it.

Run generators and checks sequentially within the checkout. Ordinary changes receive
focused verification under `doc/review-trial.md`; full mega/suite stay with the nightly
cadence unless a specific consequence cannot wait. No broad run or new schedule is
authorized merely by this plan. This documentation-only planning change needs no product
regeneration. The last pushed commit records skipped mega/full suite and the reason.

Before staging, recheck HEAD and NUL-delimited status; preserve any work not owned by this
task. Commit only task-owned files and phase state. Inspect the final diff, licensing
notices, actual recorded check results and all expected-unchanged outputs. The executor
owns fetching and reconciling newer `origin/main`, rerunning affected focused checks after
integration changes, and a normal fast-forward push. Never force-push. If a linked
worktree is used, commit there and fast-forward its home clone's `main` only after the
merged branch's checks, following `references/integration.md`. In a single full cloud
clone, the verified development commit can be pushed normally with `git push origin
HEAD:main` after confirming `origin/main` is its ancestor; do not create a second carrier
branch on origin. Reconcile a moved remote rather than overriding it. No workflow dispatch
or publication accompanies this push.

## Focused planning check receipt

Codex, 2026-12-08: the baseline Python/JavaScript corpus check and three existing SDS
tests passed as recorded above. After writing the plan, the existing prose mark-order
lint passed (1 test) and the tracked-filename Hebrew-letter lint passed (1 test), both
through `py/main_test.py`. The embedded ranking program was extracted and executed
successfully against the pinned CSV; all eight displayed ranking rows matched the
calculated data. Shell code blocks passed `bash -n`, and a NUL-delimited Git status
check confirmed that only this plan was changed. The plan was read back and compared
with the requested handoff requirements. `git diff --check` passed.

The full mega and full suite were skipped: this is one documentation file, no algorithm,
input or generated product changed, and no consequence requires overriding the trial's
nightly broad-check cadence. There is no claim that nightly checks ran here. This plan's
introducing commit records the same scope and check decision; the session's final receipt
records the normal push result and final checkout status.

## Requirement ledger and next authorized action

| Requirement | Disposition |
| --- | --- |
| Discover cloud checkout and verify supplied commit | Implemented in research; exact paths and commits above |
| Read repository guidance and canonical skills | Implemented for planning; fresh executor repeats applicable reads |
| Confirm existing Python and JavaScript implementations | Implemented by source inspection and separately recorded runtime checks |
| Choose metric, cite primary data, disclose exclusions | Implemented; dated, reproducible selection above |
| Probe actual cloud toolchains and versions | Implemented; execution probes and limitations above |
| Standalone five-port API/Unicode/schema/error/license plan | Implemented in this document; proposed implementations remain deferred |
| Whole-corpus differential and lint-shaped acceptance | Deferred execution; the complete workflow and acceptance criteria are specified above |
| Planning checks, commit and normal push | Implemented checks as recorded above; this plan's introducing commit and the session's final push receipt identify delivery |
| Implement ports, change policy/data, release or publish | Deferred; no implementation authorization given |

Next action after this plan is delivered: Ben may authorize implementation of this
specific five-target scope. Freeze that authorization and any revised scope in this
document before implementation. Until then, no stage A begins. This live implementation
plan is maintained in place; once execution is complete it becomes a finished receipt
under the iterative-document-editing skill's single-update rule.
