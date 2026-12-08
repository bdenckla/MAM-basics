# SDS ports for five additional language targets

State: executed 2026-12-08; all five ports and TypeScript consumer implemented and verified

The five planned targets are **Java, C usable from both C and C++, Ruby, Lua, and
Haskell**. The existing **JavaScript implementation also serves TypeScript** through
normal ESM imports; TypeScript declarations add types, not another algorithm.
Python remains the other existing reference. Ben explicitly authorized implementation,
checks, commit, integration and normal push on 2026-12-08; that instruction supersedes
the earlier awaiting-authorization status. Codex owns execution in the cloud. Corpus
changes, package releases, deployment and issue filing remain outside scope.

## Authorized execution snapshot, 2026-12-08

Source, development and integration checkout: `/workspace/MAM-basics`, a cloud full
clone, origin `https://github.com/bdenckla/MAM-basics.git`. Discovery found branch `work`,
HEAD `cb878aef91e692d5561435f00021f73b75868e45`, clean status. After fetching
`origin/main`, the clean branch fast-forwarded to
`12eb6bec6fd7bc0131463e4c2155f9e32e2e7d1b`. Both that revised-plan commit and source
baseline `0641e88deba4a04447fe392d2f63dc7b60d07336` passed ancestor checks. This is the
frozen code/input baseline for regenerated scratch goldens. Codex is the sole writer
and final integrator. No local-machine access is involved.

The five targets, APIs, source layouts, dependencies and acceptance below are approved;
TypeScript uses the existing JavaScript algorithm. No unresolved scope decisions remain.
Expected changes are the new clients, vendored dependencies/notices, build/check tooling,
declarations, interface documentation and this plan's phase record. Existing Python/JS
algorithms, corpus, sidecars and all generated products must remain unchanged. Verification
is focused; mega/full suite remain nightly. Completion evidence is maintained here.

| Execution requirement | Current disposition |
| --- | --- |
| Authorization, checkout and baseline discovery | Implemented as recorded above |
| Java A–D | Implemented; execution receipt below |
| Shared C/C++ A–D | Implemented; execution receipt below |
| Ruby A–D | Implemented; execution receipt below |
| Lua A–D | Implemented; execution receipt below |
| Haskell A–D | Implemented; execution receipt below |
| TypeScript declarations and consumer verification | Implemented; execution receipt below |
| Full corpus, rejection campaign, inventories and ownership checks | Implemented; execution receipt below |
| Focused checks, commit, integration and push | Implemented checks; normal integration/push identified by delivery Git receipt |

## Decisions and scope

Ben requested the undertaking on 2026-12-08 and refined it in this chat that day:

- Exclude Shell/Bash; do not count C++ separately from C. Write one C implementation
  that works for both C and C++ callers and compilers.
- Exclude Assembly, Perl and Awk; explicitly include Lua. Keep PHP and Perl on an
  "almost made it" list. Ben perceives PHP/Perl as declining; this plan records his
  preference rather than claiming that a one-quarter measurement establishes a trend.
- Include Haskell because Ben likes it, independently of popularity.
- Reuse plain JavaScript from TypeScript if convenient; the verified import below is
  convenient, so no separate TypeScript algorithm is planned.
- Skip Microsoft if it is troublesome; easily Linux-available languages are acceptable.
  .NET hit two setup obstacles, so it is not a selected target. Ruby supplies the fifth
  slot, with an ordinary Linux image and support in all three library inventories.

These refinements replace a literal "five highest-ranked preinstalled languages"
interpretation with ranked research, explicit exclusions/preferences, and verified
cloud-only Linux availability. Ruby and Haskell were checked in prebuilt cloud
containers, not claimed to have been installed on the original host. Nothing was
installed or accessed on Ben's local machine. The planning-stage authorization gate
was superseded by Ben's execution instruction recorded above.

## Checkout, ownership and required inputs

The actual cloud source/development/integration full clone is `/workspace/MAM-basics`,
origin `https://github.com/bdenckla/MAM-basics.git`, branch `work`. The original planning
session started clean at `cb878aef91e692d5561435f00021f73b75868e45`, fetched main and
fast-forwarded to the commander-supplied source commit
`0641e88deba4a04447fe392d2f63dc7b60d07336`. That was HEAD during SDS validation.
The original plan was committed/pushed as
`92d8759d14cfc55f8f53f9cabd7a1a5dd08f2e6a`. This scope revision resumed there, with
clean status before editing. The source commit remains an ancestor; that check passed
again during revision. The supplied Windows checkout path was context only and was
never accessed. Only this live plan is being revised.

Codex owns this authorized implementation and integration. For later continuation, use an
agent-owned cloud full clone at `/workspace/MAM-basics`, or record its actual replacement
path, HEAD, branch and status before work. A linked worktree is supported: record its
absolute development path, home clone's absolute integration path and interpreter, and
follow `dot-claude/skills/linked-worktrees/` and `references/integration.md`. Use one
writer. Never assume this session's `/tmp` files, images, SDKs or environment survive.

Require source commit `0641e88deba4a04447fe392d2f63dc7b60d07336`, original plan commit
`92d8759d14cfc55f8f53f9cabd7a1a5dd08f2e6a`, and the revision commit delivering this
scope as ancestors. The latter is the latest plan commit delivered with this document;
locate it with `git log -1 --format=%H -- doc/PLAN-sds-language-ports.md`. Inspect newer
main changes before adopting a newer code/data baseline. Golden revision arguments are
caller-supplied provenance labels, not automatic checks of checkout contents.

Read `AGENTS.md`, `doc/review-trial.md` ("Focused work and nightly checks"),
`doc/agent-planning-principles.md` ("Generated Outputs Are the Tests"), the canonical
`dot-claude/skills/iterative-document-editing/SKILL.md`, and
`dot-claude/skills/hebrew-prose/SKILL.md` with `references/mam-basics.md`,
`references/core-rules.md` and `references/verifying.md`. These were read for this work.
Also read `doc/phonetic-mam-sds.md`, both sidecar READMEs, `DATA-LICENSES.md` and `LICENSE`.
`doc/PLAN-pip-installable-mam.md` concerns a Python reader/package and is related context,
not a second plan for this undertaking.

| Input | Use and provenance |
| --- | --- |
| `py/phonetic_mam/sds.py`, `apply_sds` | Inspected Python source-v2 reference at source baseline |
| `js/sds.mjs`, `applySds` | Inspected/executed JS reference, also the implementation called from TypeScript |
| `doc/phonetic-mam-sds.md` | Public verse/sidecar API and golden formats |
| `MAM-parsed/plus/*.json` | Tracked public generic source, 39 books in 24 files |
| `Sheva-dagesh-sidecar/*.json` | Tracked source-v2 exception forms/addresses from the same recorded revision |
| `py/phonetic_mam/sds_golden.py`, `source_sidecar.py`; `js/check-sds-golden.mjs` | Maintained whole-corpus differential tooling; scratch outputs only |
| Primary research sources below | Pinned popularity data, language-support inventories and interoperability documentation |

No private inputs or online Bible fetches are needed. Keep algorithm sources, corpus,
sidecars, `Phonetic-MAM/`, `gh-pages/` and all generated products unchanged during this
implementation. An unexpected tracked output diff is a finding, not an output to accept.

## Popularity evidence, exclusions and preferences

Use [GitHub Innovation Graph's language CSV](https://github.com/github/innovationgraph/blob/8d31adc0dd85e8580c2e4659a3c5ddc888abdc44/data/languages.csv)
at `8d31adc0dd85e8580c2e4659a3c5ddc888abdc44` (commit date
`2026-11-23T21:28:34-08:00`). Its newest quarter is **2026 Q2, April 1–June 30**.
This is a current available publication with reporting lag, not live December usage.
The [publisher's datasheet](https://github.com/github/innovationgraph/blob/8d31adc0dd85e8580c2e4659a3c5ddc888abdc44/docs/datasheet.md)
defines `num_pushers` as unique developers per economy pushing to a public repository
containing the language during the quarter. It does not establish which language a
person edited in a multilingual repository.

Rank by summing published `num_pushers` across non-EU economy rows, filtering to
`language_type == "programming"`. Omit the EU regional row to avoid combining it with
constituent economies. There are 186 reporting non-EU economies across this quarter's
language data. Counts are subject to the publisher's 100-developer reporting threshold,
mode IP location and automated/inauthentic activity exclusions. Languages overlap;
these are not market shares, job counts or an unsuppressed census of all programmers.
The original Stack Overflow/Octoverse web endpoints returned cloud proxy CONNECT 403;
no finding relies on their unread contents.

Keep publisher rows distinct as evidence. For selection, count C/C++ once at the earlier
of their two ranks, without adding overlapping counts or claiming a measured union.
TypeScript is separately ranked by the publisher but needs no new implementation because
JavaScript is already implemented. HTML/CSS are markup and plain SQL is data in the
[primary Linguist definitions](https://github.com/github-linguist/linguist/blob/a222cb962aa0ee107021a2a5f612e37b2dca8383/lib/linguist/languages.yml).
PLpgSQL is a separate procedural language. Build/configuration/template DSLs such as
Dockerfile, Makefile, CMake, Procfile, HCL, Nix and Mako are outside this reusable-library
host-language population. Ben's exclusions and Haskell preference are explicit
overrides, so the final five are not represented as an unqualified numerical top five.

| Raw rank | Category | Aggregate pushers | Disposition |
| --- | --- | ---: | --- |
| 1 | JavaScript | 6,162,445 | Existing implementation; also serves TypeScript |
| 2 | Python | 4,509,915 | Existing implementation |
| 3 | TypeScript | 3,025,534 | Existing JS reused; declarations only |
| 4 | Shell | 2,353,843 | Excluded by Ben |
| 5 | Dockerfile | 1,819,686 | Build/configuration DSL |
| 6 | Java | 1,062,585 | Selected; compiler module verified |
| 7 | C++ | 930,908 | One shared C/C++ target, implemented in C |
| 8 | C | 874,642 | Same target as preceding row; no extra slot |
| 9 | Makefile | 791,943 | Build DSL |
| 10 | Batchfile | 706,986 | No Windows batch runtime verified; no shell target planned |
| 11 | PowerShell | 668,825 | No `pwsh`; no shell target planned |
| 12 | PHP | 547,998 | Almost made it; excluded by Ben |
| 13 | C# | 525,956 | Almost made it; skipped after setup obstacles under Ben's Linux-ease preference |
| 14 | CMake | 514,044 | Build DSL |
| 15 | Kotlin | 463,932 | No installed compiler verified; not provisioned as an additional SDK |
| 16 | PLpgSQL | 420,979 | No PostgreSQL/`psql` runtime verified |
| 17 | Swift | 395,788 | No installed compiler/runtime verified |
| 18 | Ruby | 378,267 | Selected; standard Linux cloud image and three-library support |
| 19 | Go | 369,814 | Host `/usr/bin/go` is the GNU Go board game, not a Go compiler |
| 20 | Rust | 332,146 | No host compiler verified; no need to provision another target |
| 21 | Objective-C | 283,704 | GCC Objective-C backend/runtime not found |
| 22 | Dart | 235,583 | No installed compiler/runtime verified |
| 23 | Lua | 219,502 | Selected explicitly; installed shared runtime executed |
| 26 | Assembly | 153,572 | Explicitly excluded by Ben despite available GNU assembler |
| 29 | Perl | 116,422 | Almost made it; excluded by Ben despite a working interpreter |
| 50 | Awk | 40,155 | Explicitly excluded by Ben as an inappropriate target |
| 71 | Haskell | 17,891 | Selected by Ben's preference, not numerical popularity |

The "almost made it" list is **PHP, Perl and C#/.NET**. Keep it as research context,
not deferred implementation. No claim of a measured popularity decline is made.
These are dated observations at a pinned research revision, not corpus gates.

To reproduce, save the Python block as `.novc/sds-rank.py`, fetch the pinned CSV and run
it from the development root. Revisit the quarter only when deliberately revising the
dated research, not as an automatic replacement for Ben's decisions.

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
quarter = max((int(row["year"]), int(row["quarter"])) for row in rows)
counts = collections.Counter()
for row in rows:
    if ((int(row["year"]), int(row["quarter"])) == quarter
            and row["iso2_code"] != "EU"
            and row["language_type"] == "programming"):
        counts[row["language"]] += int(row["num_pushers"])
print("Quarter:", quarter)
for rank, (name, count) in enumerate(counts.most_common(), 1):
    if rank <= 23 or name in {"Assembly", "Perl", "Awk", "Haskell"}:
        print(rank, name, count)
```

## Cross-check: established multi-language libraries

Ben requested this check on 2026-12-08. These publisher-owned inventories are practical
ecosystem evidence, not another popularity index or a representative sample of every
library. Bindings, shared implementations and independent implementations differ; full
feature parity is not implied. No library was installed or executed for this check.

| Project and pinned primary source | Languages stated in the inspected inventory |
| --- | --- |
| [Protocol Buffers runtime table](https://github.com/protocolbuffers/protobuf/blob/6aabaa5c68fae620ad738f5cccdf1fc92e8f26b4/README.md#protobuf-runtime-installation) | C++, Java, Python, Objective-C, C#, Ruby, Go, PHP, Dart, JavaScript |
| [Apache Arrow README](https://github.com/apache/arrow/blob/5cc4952f2af8b5cdf2fdedf3955426ef809182f2/README.md) | C++, C through GLib, .NET, Go, Java, JavaScript, Julia, Python, R, Ruby, Rust, Swift. Its [JS project's README](https://github.com/apache/arrow-js/blob/7a34e6812fba49fb732b78cc7aefbb0d2d38b274/README.md#packaging) states that it is written in TypeScript and offers a TypeScript package. |
| [Apache Thrift language matrix](https://github.com/apache/thrift/blob/42c2301cc441d626571f1f25cd7e3e5b5318f3af/LANGUAGES.md) | C (GLib), C++, Common Lisp, D, Dart, Delphi, .NET, Erlang, Go, Haxe, Java SE, Java ME, JavaScript, Kotlin, Lua, Node.js, Node.ts (TypeScript), OCaml, Perl, PHP, Python, Ruby, Rust, Smalltalk |

Java, C/C++ and Ruby recur in all three inventories. TypeScript has direct support in
Arrow/Thrift and Lua is explicitly listed by Thrift. Haskell is not listed in these
surveyed inventories and remains a preference choice. Shell/Bash, Assembly and Awk are
also not listed there. Absence from a surveyed table is not proof that no bindings exist.
Perl/PHP support does not override Ben's exclusions. This check supports the practicality
of the conventional library targets without pretending to select Haskell numerically.

## JavaScript reuse from TypeScript

TypeScript imports and calls the existing ES module directly:

```typescript
import {applySds, SDSError} from "./sds.mjs";
const marked = applySds(verse, sidecar);
```

The [official TypeScript module reference](https://github.com/microsoft/TypeScript-Website/blob/4d5141c3fdf9c241ee2f1a8cf9042c7334778924/packages/documentation/copy/en/modules-reference/Reference.md#file-extension-substitution)
states that `.mjs` is ESM and TypeScript looks for a matching `.d.mts` declaration.
Propose `js/sds.d.mts` for the recursive JSON/verse/sidecar types and exported `SDSError`,
plus a small documented consumer. No wrapper, second rule kernel or `ts/sds.ts` is needed.
Use ESM (`.mts` or an ESM project) and NodeNext-compatible resolution for static checking.

A scratch `.mts` consumer actually imported unchanged `js/sds.mjs`, called `applySds`
on Genesis 1:1 using tracked inputs, and checked a fresh result and unchanged input.
Node 24.19.0 executed it successfully during planning. At that stage no declaration
file was implemented and `tsc` was absent, so that observation established runtime
interoperability only. The authorized execution adds actual static checking and
compares the typed consumer's corpus results with direct JS calls; this is interface
verification, not a sixth algorithm port or independent correctness evidence.

## Actual cloud toolchains and dependency boundaries

| Target/purpose | Observed toolchain | Execution evidence |
| --- | --- | --- |
| Python reference | `/workspace/MAM-basics/.venv/bin/python`, Python 3.13.15 | Golden generation and existing focused tests |
| JS/TS existing implementation | Node v24.19.0 at `/opt/codex/runtimes/codex-primary-runtime/dependencies/node/bin/node` | Whole-corpus JS check and typed ESM consumer |
| Java | `/usr/bin/java`, OpenJDK 21.0.12.1; `java -m jdk.compiler/com.sun.tools.javac.Main`: javac 21.0.12.1 | Compiled and ran a class and source-file launcher; `javac` executable itself is absent |
| C with C++ compatibility | `/usr/bin/gcc` and `/usr/bin/g++`, GCC 14.2.0 (Debian 14.2.0-19) | C17/C++20 probes; one C source linked to a C++ caller both as C and as C++ |
| Lua | `/lib/x86_64-linux-gnu/liblua5.4.so.0`, package 5.4.7-1+b2 | Compiled scratch C loader executed Lua and checked supplementary-character `utf8.len`; no Lua CLI/development headers present |
| Haskell | GHC 9.6.7, cabal-install 3.14.1.1 in official `haskell:9.6.7-slim` cloud container | Compiled with `-Wall -Werror`, ran a program and checked Unicode `Char` counting |
| Ruby | Ruby 3.4.13, JSON 2.9.1 in official `ruby:3.4-slim` cloud image | Ran a JSON round trip and supplementary-character code-point check |

The Docker daemon is 28.4.0. Haskell's verified image is
`haskell@sha256:3abe1175a5466fe760ed90937b32b42be340281b6707dace6d5addea2148d05e`.
Ruby's verified digest and exact runtime/JSON versions are recorded in the revision
receipt. Use recorded digests for reproducing these environment observations, not for
pinning a population of MAM data. Re-probe on a new cloud instance. The host's Python
interpreter resolves to
`/workspace/.cloud-setup/python/cpython-3.13.15-linux-x86_64-gnu/bin/python3.13`.

.NET was not preinstalled. Its container pull failed with Forbidden; an SDK 10.0.100
archive downloaded into cloud scratch and printed SDK/compiler versions, but its first
build failed trying to create `/home/agent/.dotnet` on a read-only filesystem. These are
setup obstacles, not a statement that .NET cannot run on Linux. Ben preferred skipping
it; no successful C# compilation is claimed and no .NET dependency remains in the plan.

The planning-time dependency selection follows. These were not yet installed or
exercised as SDS ports during planning; the execution receipt records actual resolution:

- C: vendor `yyjson.c`, `yyjson.h` and MIT license from [yyjson 0.12.0](https://github.com/ibireme/yyjson/tree/8b4a38dc994a110abaec8a400615567bd996105f).
  Its length-aware JSON/deep-copy APIs and license were inspected. `json-c` and
  `nlohmann/json` development headers were absent. Build yyjson once as C.
- Java: Gson 2.13.1, [release commit](https://github.com/google/gson/tree/257bee9eff81889893ca02a6925aa1b620378e9e),
  Apache-2.0. Its `JsonElement.deepCopy` API/license were inspected. The jar can be fetched
  into cloud scratch without installing Maven or Gradle.
- Lua: vendor pure-Lua [Lunajson 1.2.4](https://github.com/grafi-tt/lunajson/tree/6af9e1de077d77d5ea492283ca0a180b64a87d01)
  module, decoder/encoder/SAX files and MIT license. Its pinned README/license were
  inspected. Enable a non-nil null sentinel and array-length metadata (`arraylen=true`,
  index 0); otherwise null fields disappear and empty arrays become objects. A tiny
  C launcher may use the installed Lua shared library; any needed public Lua 5.4.7
  headers come from [the upstream release](https://github.com/lua/lua/tree/1ab3208a1fceb12fca8f24ba57d6e13c5bff15e3)
  with MIT notices. The launcher contains no SDS decisions.
- Haskell: `base`, `aeson`, `text`, `containers`, `vector`, `scientific`; resolve and record
  dependency versions in a cloud-only Cabal project during implementation. GHC execution
  was verified during planning; dependency-closure execution is recorded below.
- Ruby: standard-library JSON and core Unicode string operations; no extra gem required.

If a toolchain or dependency cannot be obtained in a future cloud session, report the
blocker. Do not silently substitute a target, install on Ben's machine or claim an
unexecuted check passed.

## Existing SDS: inspection versus runtime evidence

Source inspection confirms an implemented Python `apply_sds` in
`py/phonetic_mam/sds.py` and an exported JavaScript `applySds` in `js/sds.mjs`.
They validate source verse/sidecar shapes, collect eligible atom fragments through
templates and alternatives, apply rule/exception distinctions, reconcile shared-site
votes and duplicate aliases, then modify a deep copy (`deepcopy`/`structuredClone`).
The interface document agrees with those entrypoints. Python also exposes the legacy
`apply_projected_sds`; these ports cover the current **source-v2** interface,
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

The implementation follows the paths below; the execution receipt records completion. Use
GPL-3.0-only SPDX notices for clients/checkers/declarations, following existing SDS.
Retain yyjson/Lunajson/Lua-header MIT notices, Gson Apache-2.0 notices and upstream
notices for resolved Haskell/Ruby dependencies. Do not relicense dependencies as SDS.
MAM forms and golden data retain CC-BY-SA 4.0, Hebrew Wikisource attribution and credit
to Al-Hatorah Mikraot Gedolot under `DATA-LICENSES.md` and sidecar licensing. Keep golden
manifest attribution. No new data-licensing policy or package publication is included.

Each port has four stages: **A**, representation, closed schema, ownership and error
boundary; **B**, Unicode rule kernel, reduced forms and sidecar validation; **C**,
complete tree/alternative/alias/vote traversal and fresh-result application; **D**,
CLI transport, differential/lint checks, documentation and integration. Complete A–D
per language and update phase state in this plan in the same commit as phase work.
The shared acceptance criteria below and these specific requirements apply together.

| Target | API, JSON representation and errors | Layout, dependencies and stage emphasis |
| --- | --- | --- |
| Java | `public static JsonObject Sds.applySds(JsonElement verse, JsonElement sidecar)`; exported `SDSError extends IllegalArgumentException`. Use Gson object/array/primitive/null kinds; return an independently owned `deepCopy` tree. | `java/org/mam/sds/Sds.java`, `SDSError.java`, `SdsCli.java`; Java 21 and Gson 2.13.1. A: complete runtime guards and explicit numeric validation instead of coercive getters. B: `String.codePoints()` and reconstruction from point arrays, never UTF-16 sidecar offsets. C: immutable typed paths and per-call fragment/vote maps. D: compile with the verified compiler module, `--release 21 -Xlint:all -Werror`, and verify deep copies/lifetimes. |
| C usable from C++ | `sds_status sds_apply(const yyjson_val *verse, const yyjson_val *sidecar, yyjson_mut_doc **out, sds_error *error)`; NULL output on failure, caller frees success with `yyjson_mut_doc_free`; separate input and allocation/I/O statuses. Error message/path lifetime is explicit. | One base: `c/sds.h`, `c/sds.c`, `c/sds_cli.c`, plus a C++ consumer check; libc and yyjson. A: plain C header with guarded `extern "C"` and checked ownership. B: length-aware UTF-8 code-point/byte-offset maps. C: one rule/traversal/vote implementation in the common C17/C++20 subset. D: compile the same source as C and C++, link a C++ caller to the C object, and compare both modes over the full corpus. No separate `cpp/` kernel. |
| Ruby | `MAM::SDS.apply_sds(verse, sidecar)` returns a new Hash tree; `MAM::SDS::SDSError < ArgumentError`. JSON maps to string-keyed Hash, Array, String, Integer/Float, booleans and nil. Reject wrong kinds rather than coercing strings/symbols/numbers. | `ruby/lib/mam/sds.rb`, `ruby/bin/sds-cli.rb`; standard-library JSON only. A: exact keys, `key?` for missing versus null, recursive fresh copies. B: `String#codepoints`, never `bytesize` for addresses; stable priority plus original index. C: typed path keys, alternatives/aliases/votes with no shared mutable output descendants. D: run in the verified Linux image; compare errors, full trees and input immutability. |
| Lua | `sds.apply_sds(verse, sidecar)` returns a new adapter-decoded table tree; `pcall` catches a structured `SDSError` table with kind/message/path. Preserve distinct native scalar types, a stable null sentinel, and explicit array length/kind metadata. | `lua/sds.lua`, `lua/json_adapter.lua`, `lua/sds-cli.lua`, `lua/cloud-lua.c`; installed Lua 5.4.7 library, Lunajson. A: null/empty-array/object distinctions and sentinel-preserving deep copies. B: `utf8.codes` with a separate point counter; its offsets and string `#` are bytes. C: translate zero-based JSON array indices to one-based Lua storage at access boundaries; keep original typed paths and stable mark ordering. D: execute via the tiny launcher, which supplies no SDS decisions; exercise JSON round trips and empty/null/NUL preservation. |
| Haskell | `applySds :: Value -> Value -> Either SdsError Value` in `MAM.SDS`; `Value` is Aeson's tagged JSON value. Use structured contextual `Left` errors, not partial functions or exceptions for ordinary invalid input. Output is immutable; sharing immutable substructure does not violate input immutability. | `haskell/sds.cabal`, `haskell/cabal.project`, `haskell/src/MAM/SDS.hs`, `haskell/app/Main.hs`; GHC 9.6.7, Cabal and recorded `aeson`, `text`, `containers`, `vector`, `scientific` versions. A: closed JSON shapes and exact scalar/integer checks. B: point-oriented Text traversal (or unpacked `Char`), explicit accepted ranges and stable sorting. C: algebraic typed paths/events, maps/sets of pending fragments, aliases and votes. D: compile with `-Wall -Werror`, compare full corpus and rejection campaign, and fail rather than pattern-match away malformed input. |

Propose `native/sds/Makefile` with all outputs in `.novc/sds-build/`. The C header uses
`#ifdef __cplusplus` / `extern "C"` guards. C source avoids VLAs, C-only compound
literals/designated initializers and C++-only syntax; use explicit allocation casts.
Compile it through GCC as C17 and G++ with `-x c++ -std=c++20`, while yyjson remains
compiled as C behind its C linkage. Verify a C++ caller linked to the C-built object.
These are compatibility modes of one port, not two independent algorithm oracles.
The C/Lua launcher is infrastructure only; Lua's SDS decisions stay in Lua.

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

Commands run from the recorded development checkout root. A full clone uses its own
`.venv/bin/python`; a linked worktree names its home clone's interpreter by absolute
path while remaining in the worktree directory. Re-probe actual runtimes and compile
small programs on a fresh cloud instance. Do not treat saved configurations as checks.

```sh
pwd
git rev-parse --show-toplevel HEAD
git branch --show-current
git status --porcelain=v1 -z
git merge-base --is-ancestor 0641e88deba4a04447fe392d2f63dc7b60d07336 HEAD
git merge-base --is-ancestor 92d8759d14cfc55f8f53f9cabd7a1a5dd08f2e6a HEAD
.venv/bin/python --version
node --version
gcc --version
g++ --version
java --version
java -m jdk.compiler/com.sun.tools.javac.Main -version
```

Also record/check the delivered scope-revision commit's ancestry. Freeze current clean
input/code HEAD before generating goldens. Recompute from current inputs rather than
copying this session's scratch or labelling changed data with an old source revision:

```sh
sds_input_rev=$(git rev-parse HEAD)
.venv/bin/python py/main_phonetic_mam.py sds-golden --all-books --format source-v2 --source-revision "$sds_input_rev" --sidecar-revision "$sds_input_rev" --output-dir .novc/sds-ports
node js/check-sds-golden.mjs .novc/sds-ports/sds-golden-v2.ndjson Sheva-dagesh-sidecar
.venv/bin/python py/main_test.py py/tests/test_sds_source.py -q
```

For Docker, use the managed local endpoint actually probed in this session. Preserve
registry credentials. These setup commands execute only on the cloud computer:

```sh
env -u DOCKER_HOST -u DOCKER_CONTEXT -u DOCKER_TLS -u DOCKER_TLS_VERIFY -u DOCKER_CERT_PATH docker --host=unix:///var/run/docker.sock info --format '{{.ServerVersion}}'
docker --host=unix:///var/run/docker.sock pull haskell@sha256:3abe1175a5466fe760ed90937b32b42be340281b6707dace6d5addea2148d05e
docker --host=unix:///var/run/docker.sock pull ruby:3.4-slim
```

Use the same `env -u` prefix when inherited Docker settings would select another daemon.
For Ruby, substitute the verified digest in the receipt to reproduce this observation;
record a new digest/version if deliberately adopting a newer image. Mount the checkout
read-only for runtime checks; write build outputs and package caches only to `.novc`
or a named cloud scratch directory. Containers used for pure execution need no network.
Package acquisition/builds need the cloud's normal approved network/proxy/CA settings;
do not assume the host's proxy DNS or trust store exists inside a container. Follow the
Cloud Runtime Docker/network guidance and report an actual failure instead of bypassing
TLS or destination controls.

The following are the implementation/check interfaces, absent at the research baseline.
The Lua build includes the
tiny runtime launcher, C uses the common source in both modes, and the Haskell build
runs inside the verified GHC image with `haskell/` as the Cabal project. A launcher
`haskell/run-cloud.sh` may handle container/mount/cache arguments and build/run the
Haskell executable; it contains no SDS decisions and is not a Shell language port.

```sh
mkdir -p .novc/sds-deps .novc/sds-build/java
curl -fsSL https://repo.maven.apache.org/maven2/com/google/code/gson/gson/2.13.1/gson-2.13.1.jar -o .novc/sds-deps/gson-2.13.1.jar
java -m jdk.compiler/com.sun.tools.javac.Main --release 21 -Xlint:all -Werror -cp .novc/sds-deps/gson-2.13.1.jar -d .novc/sds-build/java java/org/mam/sds/*.java
make -f native/sds/Makefile BUILD_DIR=.novc/sds-build
java -cp .novc/sds-build/java:.novc/sds-deps/gson-2.13.1.jar org.mam.sds.SdsCli --help
.novc/sds-build/sds-c-cli --help
.novc/sds-build/sds-c-as-cpp-cli --help
.novc/sds-build/lua-runner lua/sds-cli.lua --help
docker --host=unix:///var/run/docker.sock run --rm --network=none --mount type=bind,src=/workspace/MAM-basics,dst=/work,readonly -w /work ruby:3.4-slim ruby ruby/bin/sds-cli.rb --help
sh haskell/run-cloud.sh build
sh haskell/run-cloud.sh --help
.venv/bin/python py/main_sds_port_check.py --port java --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
.venv/bin/python py/main_sds_port_check.py --port c --c-mode c --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
.venv/bin/python py/main_sds_port_check.py --port c --c-mode cpp --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
.venv/bin/python py/main_sds_port_check.py --port ruby --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
.venv/bin/python py/main_sds_port_check.py --port lua --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
.venv/bin/python py/main_sds_port_check.py --port haskell --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
```

The checker maps Ruby to its read-only container and Haskell to its cloud launcher;
Java and native clients use the built paths above. Keep each process streaming over
cases, not a process per atom. Native builds use `-Wall -Wextra -Werror`; compile
dependency code separately from application warnings. Probe sanitizer support and use
`-fsanitize=address,undefined -fno-omit-frame-pointer` for native success/error cleanup.
For TypeScript declarations, stage D must record an actual cloud `tsc` version and run
a strict NodeNext consumer check plus runtime differential calls to the existing JS.
Node's type stripping is not a substitute for static checking.

Run generators/checks sequentially within the checkout. Use focused checks under
`doc/review-trial.md`; full mega/suite remain on the nightly cadence unless a specific
consequence cannot wait. No new nightly schedule or blanket broad check is authorized
by a plan. Documentation-only work needs no product regeneration. Record skipped
mega/full suite and the reason in the last pushed commit.

Before staging, recheck HEAD and NUL-delimited status and preserve work not owned by
this task. Commit only task-owned files and phase state. Fetch/reconcile newer
`origin/main`, recheck affected surfaces after integration changes and push normally.
Never force-push. A linked worktree commits there and fast-forwards its home clone's
main only after merged-branch checks, per `references/integration.md`. In a full cloud
clone, `git push origin HEAD:main` is a normal integration once `origin/main` is an
ancestor. Do not publish another carrier branch or dispatch a deployment workflow.

## Check receipts and requirement ledger

The original plan's receipt is commit `92d8759d14cfc55f8f53f9cabd7a1a5dd08f2e6a`:
Python/JS agreement over 23,202 verses/39 books, 3 SDS tests, 1 prose mark-order lint,
1 tracked-filename lint, ranking reproduction, command syntax and one-file diff checks.
These remain dated original results; no algorithm/input changed in this revision.

The revision's exact additional runtime versions/digests and focused results are
recorded below before committing. Full mega/full suite are skipped because only this
plan changes; no algorithm, input or generated product changes and no specific
consequence overrides nightly broad verification. No nightly execution is claimed.

Codex, 2026-12-08: Haskell compiled and executed with GHC 9.6.7 and cabal-install
3.14.1.1 in the image digest above. Ruby 3.4.13 and JSON 2.9.1 executed successfully in
`ruby@sha256:d1495ff8630c2f86d61f9bda1b8951851f90274aa840c7e62e97876f7c4b3130`.
Both container executions disabled networking and mounted only read-only scratch probe
inputs. Lua's existing shared runtime executed through a scratch C loader. A single
scratch C source compiled in C17 and C++20 modes and linked to a C++ caller in each
case. These probes contained no SDS port implementation. The `.mts` consumer called
the existing JS SDS successfully. The library comparison used pinned primary files.

Revision document checks: the embedded ranking program was extracted and executed;
every displayed rank/count matched the pinned CSV. Command blocks passed shell syntax
checking, the two focused prose mark-order/tracked-filename lints passed through
`py/main_test.py`, and `git diff --check` passed. NUL-delimited Git status confirmed
only this plan changed. No whole-corpus run or static TypeScript compile is newly
claimed for this documentation-only revision. Commit/push outcome is in the delivery
receipt, and the revision commit records the broad-check skip decision.

| Requirement | Disposition |
| --- | --- |
| Discover cloud paths/revisions; verify source ancestry | Implemented; actual checkout and baselines above |
| Read repository guidance and canonical skills | Implemented for planning; fresh executor repeats applicable reads |
| Confirm Python/JS source and runtime separately | Implemented; original corpus validation above and actual TS consumer reuse |
| Popularity research, higher-ranked exclusions, preferences | Implemented; pinned data, complete relevant cutoff and explicit Haskell override |
| PHP/Perl almost-made-it list; skip difficult Microsoft setup | Implemented; C# retained as context with observed limitations |
| Cross-check three multi-language libraries | Implemented from pinned primary support inventories |
| C/C++ and JS/TS share implementations | Implemented in plan; C dual-mode design and actual JS call from TS verified |
| APIs, JSON/errors, Unicode/templates/sidecars, dependencies/licensing | Implemented in this standalone five-target plan |
| Five-port differential/lint-shaped acceptance | Authorized execution tracked in the execution ledger above |
| Plan checks, commit and normal push | Revision receipt and delivery commit/final Git receipt identify completion |
| Implement ports and declarations | Authorized execution tracked above; policy/data changes and publication remain excluded |

Ben's explicit authorization of this revised five-target scope is frozen above.
This live plan is maintained in place; once executed, apply the skill's finished-receipt
single-update rule. No approval is needed merely to deliver this requested plan revision.


## Authorized execution receipt, Codex, 2026-12-08

Stages A–D are complete for all five targets. TypeScript declarations and its strict
NodeNext consumer reuse the unchanged JavaScript algorithm. The source/development/
integration checkout and frozen input revision are recorded in the authorization
snapshot above. All execution, dependency acquisition, caches and containers stayed
in the cloud; no local computer was accessed. No packages, site or issues were published.

Actual toolchains and dependencies:

| Surface | Verified version |
| --- | --- |
| Python reference | Python 3.13.15, checkout `.venv/bin/python`, hydrated with tracked requirements/constraints |
| JavaScript / TypeScript | Node 24.19.0; TypeScript 5.9.3; `@types/node` 24.19.4 |
| Java | Temurin javac 21.0.13.1 (`--release 21 -Xlint:all -Werror`), cloud scratch `/workspace/MAM-basics/.novc/sds-deps/jdk/jdk-21.0.13.1+2`; runtime OpenJDK 21.0.12.1; Gson 2.13.1; build-only Error Prone annotations 2.38.0 |
| C and C++ | GCC/G++ 14.2.0 (Debian 14.2.0-19), C17/C++20; yyjson 0.12.0 |
| Ruby | Ruby 3.4.13 (revision `48857d6f2e`), JSON 2.9.1; pinned image digest recorded above |
| Lua | Lua 5.4.7, installed package `5.4.7-1+b2`, linked `liblua5.4.so.0`; Lunajson 1.2.4 and upstream Lua 5.4.7 headers |
| Haskell | GHC 9.6.7, cabal-install 3.14.1.1; base 4.18.3.0, aeson 2.2.3.0, text 2.0.2, containers 0.6.7, vector 0.13.2.0, scientific 0.3.10.0, bytestring 0.11.5.4; full resolved closure in `haskell/cabal.project.freeze` |
| Container infrastructure | Docker daemon 28.4.0, managed cloud Unix socket; Ruby/Haskell runtime containers use read-only mounts and no network |

The stripped host Java installation lacked `ct.sym`; the complete cloud JDK above
resolved that concrete build limitation. Gson's declared annotation dependency was
needed for warning-free compilation. Haskell built its dependency closure with the
cloud proxy/CA trust retained. No remaining toolchain blocker exists.

Fresh source-v2 goldens at `12eb6bec6fd7bc0131463e4c2155f9e32e2e7d1b` and the maintained
Node checker matched **23,202 verses in 39 books**. Every target/mode below also
matched direct Python and JavaScript results over that complete current corpus.
Raw identity and row equality, unused-sidecar detection, complete book/template/
parameter/role inventories, finite character classifications, input immutability,
fresh-result ownership and the fold/substitution census passed. The census allowed
only U+05B0 → U+05C8 and U+05BC → U+05C9, including duplicate aliases.

The final expanded differential campaign passed **717 probes** for every target/mode:
**574 rejections and 143 acceptances**, including **five shared-site vote conflicts**.
Each also passed three malformed-transport comparisons against Node. Lua passed four
adapter round trips covering null, empty arrays/objects, NUL and supplementary text.
Its structured error paths are independently owned; disturbing error descendants also
left both inputs unchanged across the rejection campaign.
Ruby separately rejected nine mechanically symbol-keyed real input envelopes with
`SDSError` and unchanged inputs. Both native modes passed ASan/UBSan, leak detection,
success/error cleanup and result use after freeing both inputs. The C++ ABI consumer
linked to the C-built object and executed in ordinary and sanitizer builds.

Full corpus execution preceded the last probe-only campaign. The latter re-ran both
references on mutations and retained Node golden/raw-inventory validation, but made
zero port/Python corpus calls; separate receipts preserve that distinction. Timings
are measured wall seconds, including checker/setup overhead and container startups:

| Target / mode | Latest full run, seconds | Final probe-only run, seconds |
| --- | ---: | ---: |
| Java | 38.112 | 6.648 |
| C17 | 35.502 | 6.371 |
| C++20, same C source | 33.055 | 6.369 |
| Ruby | 65.464 | 17.760 |
| Lua | 50.097 | 5.807 |
| Haskell | 106.625 | 65.874 |
| TypeScript consumer | 38.523 | 7.471 |
| C17 + ASan/UBSan | 40.738 | 6.379 |
| C++20 + ASan/UBSan | 40.449 | 5.999 |

Focused suite: **7 passed in 21.23s**, through `py/main_test.py` for the SDS source,
new port tables, prose mark order and tracked-filename lints. The standalone new
default-suite lint reported **1 passed in 0.05s**, its call 0.02 seconds.
Black, Ruff, shell syntax, strict Java/TypeScript compilation and `git diff --check`
passed. Vendored Lua header EOF blanks remain verbatim under scoped attributes.
The cloud build script completed. Scope/ancestry audit confirmed both required
ancestors and unchanged Python/JS algorithms, golden tooling, corpus, both sidecars
and generated products. No unowned changes or unexplained product diffs remain.

Review corrected Haskell's over-unwrapping of singleton arrays, Java transport
strictness and Ruby mixed string/symbol-key rejection; the focused checks above cover
those boundaries. A native optimization-level warning was resolved without disabling
warnings. These are implementation findings, not historical product defects attributed
to the new recurring lint. Check recurrence and diagnostic limits are documented in
`doc/sds-language-ports.md`: the cheap source-table lint is default-suite work; whole
corpus checks are change-triggered. No new nightly schedule was created.

Full mega and full suite were deliberately skipped under `doc/review-trial.md`: focused
checks cover the changed clients/transport/schema, while existing generators, inputs
and products remain unchanged and no specific consequence overrides nightly broad
verification. No nightly execution is claimed. Port agreement demonstrates faithful
policy translation, not independent linguistic correctness or validation of the
sidecar's judgments. No data or interpretation was changed.

Codex owns normal fast-forward integration and `git push origin HEAD:main`; the delivery
Git receipt identifies the resulting commit and confirms push status. No implementation
or verification blockers remain.
