# SDS language clients and cloud verification

State: live

Java, C (also usable from C++), Ruby, Lua and Haskell implement the source-v2
[SDS interface](phonetic-mam-sds.md). TypeScript imports the existing JavaScript
algorithm with [type declarations](../js/sds.d.mts); it has no separate rule kernel.
All five clients preserve complete source trees and count sidecar offsets in Unicode
code points. The accepted policy, including its branch traversal, is unchanged.

## Client APIs

| Target | Entry point and files | Errors and ownership |
| --- | --- | --- |
| Java | `Sds.applySds(JsonElement verse, JsonElement sidecar)` in `java/org/mam/sds/`; Gson 2.13.1 | `SDSError extends IllegalArgumentException`; independently owned `JsonObject` result |
| C/C++ | `sds_apply` in `c/sds.h`, implementation `c/sds.c`; yyjson 0.12.0 | `sds_status` plus caller-owned `sds_error`; output NULL on failure; free success with `yyjson_mut_doc_free` |
| Ruby | `MAM::SDS.apply_sds` in `ruby/lib/mam/sds.rb`; keep its adjacent `tables.json` | `MAM::SDS::SDSError < ArgumentError`; fresh Hash/Array/String descendants |
| Lua | `sds.apply_sds` in `lua/sds.lua`; `json_adapter.lua`, `tables.json`, vendored Lunajson | `pcall` receives `{kind="SDSError", message=..., path=...}`; fresh tables, shared immutable null sentinel |
| Haskell | `applySds :: Value -> Value -> Either SdsError Value` in `haskell/src/MAM/SDS.hs` | Structured `Left`; immutable Aeson Values safely share immutable substructure |

Lua callers decode/encode through `json_adapter`: JSON null uses its non-nil `null`
sentinel, arrays carry their length at index 0, and objects have no index 0. Empty
arrays and objects remain distinct. Adapter arrays use one-based Lua storage; SDS
paths and offsets retain zero-based JSON addressing. Do not pass undecorated native
tables as JSON arrays. The small `cloud-lua.c` launcher supplies only runtime plumbing.
Consumers put both `lua/?.lua` and `lua/vendor/lunajson/?.lua` on `package.path`.
The Lua/Node transport tools' `--json-roundtrip` diagnostic compares the adapter on
null, empty arrays/objects and copied NUL/supplementary text without SDS decisions.

C callers include `sds.h`, supply `<yyjson.h>` on their include path, and link their
own yyjson library compiled as C. yyjson source/headers are not shipped here. The
tested version is **0.12.0**; [the C dependency notice](../c/THIRD-PARTY-NOTICES.md)
records its upstream commit and retained MIT notice. The header guards C linkage;
the same `sds.c` compiles as C17 or C++20. There is no separate C++ algorithm.
The API borrows const inputs and owns all result strings, including embedded NUL.
`sds_error` stores bounded message/path arrays valid until the caller overwrites them;
truncation affects diagnostics only. Allocation and input errors have distinct statuses;
I/O errors belong to transport. Java, Ruby and Lua also leave both inputs untouched
on rejection. Haskell's immutable representation guarantees that property by construction.

An ordinary consumer builds SDS with its own dependency, for example:

```sh
cc -std=c17 -I/path/to/yyjson/include -Ic -c c/sds.c -o sds.o
cc -std=c17 -I/path/to/yyjson/include -Ic client.c sds.o -L/path/to/yyjson/lib -lyyjson -o client
c++ -std=c++20 -I/path/to/yyjson/include -Ic client.cpp sds.o -L/path/to/yyjson/lib -lyyjson -o client-cpp
```

The same SDS source can also be compiled as C++20. yyjson itself remains compiled
as C. Consumers do not need the repository's Python helper or cloud cache.
For an upstream installation, use its CMake target `yyjson::yyjson` or pkg-config
module `yyjson` for the dependency include/link settings.

## Cloud builds

Run from the verified checkout root. All downloads, caches and outputs belong in cloud
scratch under `.novc/`; no local installation or package publication is involved.
Re-probe the runtime paths on each cloud machine. Python uses the checkout's hydrated
`.venv/bin/python`, following `requirements.txt` and `constraints.txt`.

`sh native/sds/build-cloud.sh` first obtains the external yyjson pin, then fetches
Gson and its build-only Error Prone annotations,
compiles Java with `--release 21 -Xlint:all -Werror`, builds native clients and the C++
consumer, and checks the strict NodeNext TypeScript consumer. A complete JDK 21 is
required: a compiler module inside a stripped JRE may report Java 21 but lack `ct.sym`.
Set `SDS_JAVA_HOME` to a verified complete cloud JDK if the default JDK is incomplete.
The Java runtime needs only Gson on its classpath. TypeScript's emitted consumer gets
a byte-identical copy of `js/sds.mjs` in scratch for normal ESM resolution.

Native builds use `make -f native/sds/Makefile`, with `BUILD_DIR` defaulting to
`.novc/sds-build`. Prepare yyjson using the normal cloud entry point, without
downloading Java or TypeScript dependencies:

```sh
PYTHON=/absolute/home-clone/.venv/bin/python sh native/sds/build-cloud.sh --native-only
```

Alternatively run `py/main_sds_yyjson.py fetch` with that interpreter before make.
It fetches only the exact commit in [yyjson-pin.json](../native/sds/yyjson-pin.json)
into ignored `.novc/sds-deps/yyjson-0.12.0`, and checks every source/header/license
byte length and SHA-256. A complete valid cache is reused offline; an altered or
partial existing cache fails rather than being overwritten or silently accepted.
Every C/C++ make target verifies the pin even with up-to-date objects. Pass
`PYTHON=/absolute/home-clone/.venv/bin/python` to make in a linked worktree.
`YYJSON_DIR` can select another verified external cloud directory; pass the same
directory as `--yyjson-dir` to the C port checker. The checker verifies it before
golden/corpus work and records the dependency pin with its results.

Application code uses `-Wall -Wextra -Werror`; yyjson compiles separately as C.
To build sanitizer variants after preparing the dependency:

```sh
make -f native/sds/Makefile BUILD_DIR=.novc/sds-build-san FLAGS=-O1 SANITIZE='-fsanitize=address,undefined -fno-omit-frame-pointer'
.novc/sds-build/cpp-consumer
.novc/sds-build-san/cpp-consumer
```

The C++ consumer links the C-built object; the second CLI compiles the same source
as C++20. All CLIs are streaming processes accepting NDJSON requests
`{"verse": ..., "sidecar": ...}`. Success returns `{"ok":true,"result":...}`;
SDS rejection returns `{"ok":false,"error":{"kind":"SDSError","message":...}}`
(Haskell also supplies contextual path text). Malformed transport and infrastructure
failures terminate nonzero. `--help` describes transport; `--inventory` prints closed
tables/classifications for every new algorithm client.

Ruby runs in the pinned official cloud image recorded in the plan/checker. Haskell uses
`sh haskell/run-cloud.sh deps`, then `sh haskell/run-cloud.sh build` and
`sh haskell/run-cloud.sh` for streaming execution. These scripts use the managed cloud
Docker socket, the task user's UID/GID, and read-only source mounts. Haskell package
acquisition retains the cloud proxy/CA settings; package/build caches are separate
writable mounts under `.novc/sds-haskell`. Runtime containers have networking disabled.
The Cabal project records its resolved closure in `cabal.project.freeze`; dependency
notices remain in the acquired upstream packages. Ruby uses its standard-library JSON
and adds no gem. The external yyjson pin and vendored Lunajson/Lua headers retain MIT notices;
Gson's Apache license accompanies the Java sources. Client/checker code is GPL-3.0-only.
MAM forms and goldens retain [their data terms](../DATA-LICENSES.md) and attribution.

A Claude Code cloud session on 2026-12-16 found the Docker client and daemon installed
but no daemon running: `/var/run/docker.sock` appeared only after the session started
`dockerd` itself, as root and in the background. Docker Hub then refused the pinned Ruby
manifest with 429 Too Many Requests, its limit on anonymous pulls. With
`{"registry-mirrors": ["https://mirror.gcr.io"]}` in `/etc/docker/daemon.json` and the
daemon restarted, both pinned images came through Google's mirror of Docker Hub, Docker
checked each against its pinned digest, and the checker and `haskell/run-cloud.sh` ran
unchanged.

## Focused acceptance commands

Freeze clean input/code HEAD and regenerate, rather than recycling an older golden:

```sh
sds_input_rev=$(git rev-parse HEAD)
.venv/bin/python py/main_phonetic_mam.py sds-golden --all-books --source-revision "$sds_input_rev" --sidecar-revision "$sds_input_rev" --output-dir .novc/sds-ports
node js/check-sds-golden.mjs .novc/sds-ports/sds-golden-v2.ndjson Sheva-dagesh-sidecar
.venv/bin/python py/main_sds_port_check.py --port java --golden .novc/sds-ports/sds-golden-v2.ndjson --sidecar-dir Sheva-dagesh-sidecar --require-corpus --check-errors
```

Repeat the last command with `--port c`, `ruby`, `lua`, `haskell`, and `typescript`.
C additionally requires `--c-mode cpp`; both C modes also run with
`--build-dir .novc/sds-build-san`, `ASAN_OPTIONS=detect_leaks=1:halt_on_error=1`, and
`UBSAN_OPTIONS=halt_on_error=1:print_stacktrace=1`. Run checks sequentially.
The checker writes attributed scratch receipts with input revision labels, counts,
timings, changed-site census, rejection coverage and limitations under `.novc/sds-ports`.
Alternative build directories get distinct receipt filenames.
After a whole-corpus pass, `--probes-only --check-errors` rechecks the entire mutation
campaign, transport and inventories against both references without repeating the
port/Python per-case corpus calls. It retains the Node golden check. Its separate
`-probes-receipt.json` records `corpus_calls: 0`; it cannot stand
in for a whole-corpus acceptance run. The raw identity/input inventory is still checked.

The checker first runs the maintained Node golden checker. It independently reads raw
plus book groups through the canonical book-name mapping, compares exact identity sets
and original rows, excludes pseudo-verses `0` and `תתת`, and consumes every sidecar
entry. It then re-runs Python and JavaScript for each request and compares full decoded
results, field sets, scalar kinds, array order and string code points. Differences name
the verse, typed field path and first differing U+ value/offset. All calls check input
immutability; mutable clients also disturb result descendants. The C CLI additionally
frees both input trees before serializing its result, under sanitizers in both modes.

Rejection probes mechanically alter real cases and construct template combinations
from real corpus fragments. They cover shape/kind errors, identities/schema, required
and unknown parameters, unknown templates, premarked/unclassified Scripture, malformed
copies/scaffolds, duplicate/moved/absent addresses, dependency mismatches, redundant
forms, incoming branch context, and exceptions anchored before choices. A coverage
check requires actual shared-site vote conflicts. Supplementary characters and NUL in
copied apparatus exercise preservation. There are no hand-authored expected outputs:
both references decide acceptance and successful values; disagreement fails the check.
Static tables and runtime classifications are compared against Python's complete
schema and finite character sets, including optional parameters and both new points.
The fold/inverse relation and changed-site census permit only the two SDS substitutions.

## Recurrence and evidence limits

Whole-corpus checks are change-triggered by SDS code, dependencies, schema or relevant
input changes. They are not five extra default-suite or nightly commands. The default
suite adds only `test_sds_port_tables.py`, a cheap mechanical source-table lint. Run
focused tests through `py/main_test.py`; the existing SDS tests also compare the
authoritative current-plus schema and JavaScript inventory. Measured costs and the
implementation receipt live in [the executed plan](PLAN-sds-language-ports.md).

The new lint's known value is locating schema drift in a named target table. Corpus
comparison uniquely exercises these new clients; existing generated products do not
execute them. Escape consequences are incorrect annotations, missed rejection or
native lifetime faults, localized by verse/path or sanitizer diagnostics. Ordinary
unrelated edits rarely reach this surface. No historical product defect is attributed
to a new recurring check. Focused development exposed missing compiler/dependency
prerequisites and an optimization-sensitive native compiler warning; no data repair
was made. Broad mega/full-suite checks retain the nightly cadence in `review-trial.md`.

Agreement establishes faithful translation of the accepted SDS policy. The goldens
come from Python and JavaScript follows the same policy: this is not independent
evidence of linguistic correctness or of the sidecar's judgments. No linguistic
reinterpretation, corpus refresh or new baseline acceptance is part of port verification.
