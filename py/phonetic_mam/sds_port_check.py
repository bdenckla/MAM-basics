"""Change-triggered differential checks for source-v2 SDS ports.

SPDX-License-Identifier: GPL-3.0-only
Goldens and input forms retain their manifest's CC-BY-SA attribution.
"""

import argparse
from collections import Counter
from contextlib import ExitStack
from copy import deepcopy
import json
import os
from pathlib import Path
import re
import select
import subprocess
import time
import unicodedata

from mb_cmn import bib_locales, mam_bknas_and_std_bknas, paths
from phonetic_mam import sds, source_sidecar, yyjson_dependency

RUBY_IMAGE = (
    "ruby@sha256:d1495ff8630c2f86d61f9bda1b8951851f90274aa840c7e62e97876f7c4b3130"
)


def expected_inventory():
    templates = {}
    for name, required in sds._SOURCE_REQUIRED_PARAMS.items():
        fields = sds._SOURCE_TEXT_FIELDS.get(name, ())
        role = (
            "qere-only"
            if name == sds._QERE_ONLY
            else (
                "special-letter"
                if name == sds._SPECIAL_LETTER
                else (
                    "boundary"
                    if name in sds._SOURCE_BOUNDARIES
                    else (
                        "copy"
                        if name in sds._SOURCE_COPIES
                        else "choice" if len(fields) > 1 else "text"
                    )
                )
            )
        )
        templates[name] = dict(
            required=list(required),
            optional=list(sds._SOURCE_OPTIONAL_PARAMS.get(name, ())),
            role=role,
            fields=list(fields),
        )
    characters = []
    for n in range(0xFB1F):
        c = chr(n)
        flags = [
            sds.is_letter(c),
            c in sds._KEEP,
            c in sds._DROP,
            c in (sds.SHEVA_NA, sds.DAGESH_XAZAQ)
            or (0x591 <= n <= 0x5C9 or n == 0xFB1E)
            and unicodedata.category(c) == "Mn",
        ]
        if any(flags):
            characters.append([n, *flags, sds._MARK_PRIORITY.get(c, 3)])
    return dict(
        books=sorted(sds._SOURCE_BOOKS), templates=templates, characters=characters
    )


def stored_inventories():
    root = paths.repo_root()
    for name, filename, pattern in [
        ("c", "c/sds_tables.h", r"SDS_TABLES\[\] = (.*);"),
        ("java", "java/org/mam/sds/Tables.java", r"JSON = (.*); }"),
    ]:
        literal = re.search(
            pattern, (root / filename).read_text(encoding="utf-8")
        ).group(1)
        yield name, json.loads(json.loads(literal))
    for name, filename in [
        ("ruby", "ruby/lib/mam/tables.json"),
        ("lua", "lua/tables.json"),
    ]:
        yield name, json.loads((root / filename).read_text(encoding="utf-8"))
    text = (root / "haskell/src/MAM/Tables.hs").read_text(encoding="utf-8")
    numbers = json.loads(text.split("tablesJSON = B.pack ", 1)[1])
    yield "haskell", json.loads(bytes(numbers).decode("utf-8"))


def difference(actual, expected, path=()):
    if type(actual) is not type(expected):
        return f"{list(path)!r}: scalar/container kinds {type(actual).__name__} != {type(expected).__name__}"
    if isinstance(actual, str):
        for i in range(max(len(actual), len(expected))):
            a = f"U+{ord(actual[i]):04X}" if i < len(actual) else "end"
            e = f"U+{ord(expected[i]):04X}" if i < len(expected) else "end"
            if a != e:
                return f"{list(path)!r}, code-point offset {i}: got {a}, expected {e}"
    elif isinstance(actual, list):
        if len(actual) != len(expected):
            return f"{list(path)!r}: array lengths {len(actual)} != {len(expected)}"
        for i, (a, e) in enumerate(zip(actual, expected)):
            if found := difference(a, e, (*path, i)):
                return found
    elif isinstance(actual, dict):
        if actual.keys() != expected.keys():
            return f"{list(path)!r}: fields {set(actual) ^ set(expected)!r}"
        for k in actual:
            if found := difference(actual[k], expected[k], (*path, k)):
                return found
    elif actual != expected:
        return f"{list(path)!r}: {actual!r} != {expected!r}"
    return None


def equal(actual, expected, label):
    if found := difference(actual, expected):
        raise AssertionError(f"{label}: {found}")


def preservation(actual, original, census, path=()):
    if isinstance(original, str) and isinstance(actual, str):
        assert len(actual) == len(original), (path, "string length changed")
        for i, (a, o) in enumerate(zip(actual, original)):
            if a != o:
                assert (o, a) in (
                    (sds.SHEVA, sds.SHEVA_NA),
                    (sds.DAGESH, sds.DAGESH_XAZAQ),
                ), (path, i, "unapproved substitution")
                census[f"U+{ord(o):04X}->U+{ord(a):04X}"] += 1
        equal(sds.fold(actual), sds.fold(original), f"fold/inverse at {path}")
    elif isinstance(original, list):
        assert isinstance(actual, list) and len(actual) == len(original), path
        for i, (a, o) in enumerate(zip(actual, original)):
            preservation(a, o, census, (*path, i))
    elif isinstance(original, dict):
        assert isinstance(actual, dict) and actual.keys() == original.keys(), path
        for k, o in original.items():
            preservation(actual[k], o, census, (*path, k))
    else:
        equal(actual, original, f"preservation at {path}")


def disturb(value):
    if isinstance(value, list):
        for child in value:
            disturb(child)
        value.append(None)
    elif isinstance(value, dict):
        for child in value.values():
            disturb(child)
        value["__ownership__"] = None


def python_call(request):
    before = deepcopy(request)
    try:
        result = sds.apply_sds(request["verse"], request["sidecar"])
        response = dict(ok=True, result=deepcopy(result))
        disturb(result)
    except sds.SDSError as error:
        response = dict(ok=False, error=dict(kind="SDSError", message=str(error)))
    equal(request, before, "Python input immutability")
    return response


def command(port, c_mode="c", build_dir=".novc/sds-build"):
    if port == "java":
        return [
            "java",
            "-cp",
            f"{build_dir}/java:.novc/sds-deps/gson-2.13.1.jar",
            "org.mam.sds.SdsCli",
        ]
    if port == "c":
        return [
            (
                f"{build_dir}/sds-c-cli"
                if c_mode == "c"
                else f"{build_dir}/sds-c-as-cpp-cli"
            )
        ]
    if port == "lua":
        return [f"{build_dir}/lua-runner", "lua/sds-cli.lua"]
    if port == "haskell":
        return ["sh", "haskell/run-cloud.sh"]
    if port == "ruby":
        return [
            "env",
            "-u",
            "DOCKER_HOST",
            "-u",
            "DOCKER_CONTEXT",
            "-u",
            "DOCKER_TLS",
            "-u",
            "DOCKER_TLS_VERIFY",
            "-u",
            "DOCKER_CERT_PATH",
            "docker",
            "--host=unix:///var/run/docker.sock",
            "run",
            "--rm",
            "-i",
            "--network=none",
            "--user",
            f"{os.getuid()}:{os.getgid()}",
            "--mount",
            f"type=bind,src={paths.repo_root()},dst=/work,readonly",
            "-w",
            "/work",
            RUBY_IMAGE,
            "ruby",
            "ruby/bin/sds-cli.rb",
        ]
    if port == "typescript":
        return ["node", f"{build_dir}/typescript/sds-consumer.mjs"]
    raise ValueError(port)


def transport_checks(cmd):
    """Compare malformed transport handling with the strict Node transport."""
    probes = [
        b'{"verse":null,"sidecar":null,}\n',
        b"{}\n",
        b'{"verse":null,"sidecar":null} trailing\n',
    ]
    for raw in probes:
        reference = subprocess.run(
            ["node", "js/sds-port-cli.mjs"], input=raw, capture_output=True, timeout=60
        )
        actual = subprocess.run(cmd, input=raw, capture_output=True, timeout=60)
        assert (actual.returncode == 0) == (
            reference.returncode == 0
        ), "transport acceptance differs from Node"
        assert not any(
            marker in actual.stderr
            for marker in (
                b"AddressSanitizer",
                b"runtime error:",
                b"UndefinedBehaviorSanitizer",
            )
        ), actual.stderr.decode(errors="replace")
    return len(probes)


class Client:
    def __init__(self, cmd, stack, label):
        self.label = label
        log = stack.enter_context(
            (paths.repo_root() / ".novc/sds-ports" / f"{label}-stderr.log").open("wb")
        )
        self.proc = subprocess.Popen(
            cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=log
        )
        stack.callback(self.close)

    def close(self):
        if self.proc.poll() is None:
            self.proc.stdin.close()
            try:
                status = self.proc.wait(timeout=15)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait()
                raise RuntimeError(f"{self.label}: did not exit on EOF") from None
            assert status == 0, f"{self.label}: process exited {status}; see stderr log"

    def call(self, request):
        self.proc.stdin.write(
            (
                json.dumps(request, ensure_ascii=False, separators=(",", ":")) + "\n"
            ).encode()
        )
        self.proc.stdin.flush()
        if not select.select([self.proc.stdout], [], [], 60)[0]:
            raise RuntimeError(f"{self.label}: response timed out")
        line = self.proc.stdout.readline()
        if not line:
            raise RuntimeError(
                f"{self.label}: unexpected EOF; see .novc/sds-ports/{self.label}-stderr.log"
            )
        response = json.loads(line)
        assert type(response) is dict and type(response.get("ok")) is bool, response
        if response["ok"]:
            assert response.keys() == {"ok", "result"}, response
        else:
            assert (
                response.keys() == {"ok", "error"}
                and response["error"]["kind"] == "SDSError"
            ), response
        return response


def raw_corpus():
    """Independent raw identity/row inventory, bypassing the golden generator's reader."""
    result = {}
    for file in sorted((paths.mam_parsed_dir() / "plus").glob("*.json")):
        data = json.loads(file.read_text(encoding="utf-8"))
        for group in data["book39s"]:
            book = mam_bknas_and_std_bknas.MAM_HBNP_TO_BK39ID[
                group["book24_name"], group["sub_book_name"]
            ]
            for chapter, verses in group["chapters"].items():
                for verse, row in verses.items():
                    if verse in ("0", "תתת"):
                        continue
                    identity = book, int(chapter), int(verse)
                    assert identity not in result, f"duplicate raw identity {identity}"
                    result[identity] = dict(
                        book=book, chapter=int(chapter), verse=int(verse), row=row
                    )
    assert {i[0] for i in result} == set(bib_locales.ALL_BK39_IDS)
    return result


def nodes(value, path=()):
    yield path, value
    if isinstance(value, list):
        for i, child in enumerate(value):
            yield from nodes(child, (*path, i))
    if isinstance(value, dict):
        for k, child in value.items():
            yield from nodes(child, (*path, k))


def assign(value, path, new):
    for k in path[:-1]:
        value = value[k]
    value[path[-1]] = new


def probes(cases, templates):
    base = cases[0]
    for target in ("verse", "sidecar"):
        for key in base[target]:
            r = deepcopy(base)
            del r[target][key]
            yield f"{target}-missing-{key}", r
        r = deepcopy(base)
        r[target]["extra"] = None
        yield f"{target}-extra", r
        for value in (None, [], False, 1, "object"):
            r = deepcopy(base)
            r[target] = value
            yield f"{target}-kind-{type(value).__name__}", r
    for target, key, values in [
        ("verse", "book", [None, 0, False, "unknown"]),
        ("verse", "chapter", [0, -1, 1.5, True, "1", None]),
        ("verse", "verse", [0, -1, 1.5, True, "1", None]),
        ("sidecar", "schema", [None, [], False, 1, "unknown"]),
        ("sidecar", "entries", [None, {}, False, "[]"]),
        ("verse", "row", [None, {}, [], [[], []], [[], [], None]]),
    ]:
        for value in values:
            r = deepcopy(base)
            r[target][key] = value
            yield f"{target}-{key}-{value!r}", r
    for code in (0, 10, 0x5C8, 0x5C9, 0x5EB, 0x600, 0x10000, 0x1F600):
        r = deepcopy(base)
        r["verse"]["row"][2].append(chr(code))
        yield f"Scripture-U+{code:04X}", r
    r = deepcopy(base)
    r["verse"]["row"][0].append("apparatus\0\U0001f600")
    yield "copied-supplementary-NUL", r
    exception_cases = [r for r in cases if r["sidecar"]["entries"]][:8]
    for index, original in enumerate(exception_cases):
        e = original["sidecar"]["entries"][0]
        r = deepcopy(original)
        r["sidecar"]["entries"].append(deepcopy(e))
        yield f"duplicate-address-{index}", r
        for key, values in [
            (
                "path",
                [
                    [],
                    ["2", 0],
                    [2, -1],
                    [2, False],
                    [2, 999999],
                    [2, "0"],
                    [2, 0, "absent"],
                    None,
                ],
            ),
            ("offset", [-1, 1.5, True, "0", None, e["offset"] + 1, 999999]),
            (
                "form",
                [
                    None,
                    1,
                    False,
                    "",
                    e["form"] + "!",
                    sds.apply_rules(sds.fold(e["form"])),
                ],
            ),
        ]:
            for value in values:
                r = deepcopy(original)
                r["sidecar"]["entries"][0][key] = value
                yield f"entry-{index}-{key}-{value!r}", r
        for key in e:
            r = deepcopy(original)
            del r["sidecar"]["entries"][0][key]
            yield f"entry-{index}-missing-{key}", r
        r = deepcopy(original)
        r["sidecar"]["entries"][0]["extra"] = None
        yield f"entry-{index}-extra", r
        r = deepcopy(original)
        # Keep a valid complete reduced form, but change a dependency vowel.
        r["sidecar"]["entries"][0]["form"] = sds.reduce_form(
            e["form"][:1] + "\N{HEBREW POINT PATAH}" + e["form"][1:]
        )
        yield f"entry-{index}-nonmatching-dependencies", r
        for family in ((sds.SHEVA, sds.SHEVA_NA), (sds.DAGESH, sds.DAGESH_XAZAQ)):
            for offset, mark in enumerate(e["form"]):
                if mark in family:
                    r = deepcopy(original)
                    r["sidecar"]["entries"][0]["form"] = (
                        e["form"][:offset] + mark + e["form"][offset:]
                    )
                    yield f"entry-{index}-duplicate-point-U+{ord(mark):04X}", r
                    break
    for name, (request, path) in templates.items():
        for key, value in [
            ("tmpl_name", "unknown"),
            ("tmpl_name", None),
            ("tmpl_params", None),
            ("tmpl_params", []),
        ]:
            r = deepcopy(request)
            assign(r["verse"]["row"], (*path, key), value)
            yield f"template-{name}-{key}-{value!r}", r
        r = deepcopy(request)
        parent = r["verse"]["row"]
        for k in path:
            parent = parent[k]
        parent.setdefault("tmpl_params", {})["unknown"] = []
        yield f"template-{name}-extra-param", r
        for required in sds._SOURCE_REQUIRED_PARAMS[name]:
            r = deepcopy(request)
            parent = r["verse"]["row"]
            for k in path:
                parent = parent[k]
            del parent["tmpl_params"][required]
            yield f"template-{name}-missing-{required}", r
        if name in (sds._QERE_ONLY, sds._SPECIAL_LETTER, sds._SILLUQ):
            r = deepcopy(request)
            assign(r["verse"]["row"], (*path, "tmpl_params", "2"), ["bad\0\U0001f600"])
            yield f"template-{name}-bad-copy-or-scaffold", r
            for key in ("1", "2"):
                parent = request["verse"]["row"]
                for component in path:
                    parent = parent[component]
                value = parent["tmpl_params"][key]
                for wrapped in ([value], [[value]]):
                    r = deepcopy(request)
                    assign(r["verse"]["row"], (*path, "tmpl_params", key), wrapped)
                    yield f"template-{name}-single-text-nesting-{key}", r
    # Real corpus text is reused to exercise every table role, optional field and
    # inline/choice combination. Both references decide all outcomes.
    sample = next(
        text
        for _, text in nodes(base["verse"]["row"][2])
        if isinstance(text, str) and any(sds.is_letter(c) for c in text)
    )
    conflict_prefix = conflict_suffix = None
    for request in cases[:512]:
        for _, value in nodes(request["verse"]["row"][2]):
            if not isinstance(value, str):
                continue
            for candidate in re.split("[ \u05be~]", value):
                try:
                    sds.reduce_form(candidate)
                except sds.SDSError:
                    continue
                parts = sds.clusters(candidate)
                predicted = sds.clusters(sds.apply_rules(candidate))
                for i, part in enumerate(predicted):
                    if i > 0 and i < len(parts) - 1 and sds.SHEVA_NA in part:
                        conflict_prefix = "".join(parts[: i + 1])
                        conflict_suffix = "".join(parts[i + 1 :])
                        break
                if conflict_prefix:
                    break
            if conflict_prefix:
                break
        if conflict_prefix:
            break
    assert conflict_prefix is not None, "no real shared-site conflict seed found"
    for name, policy in expected_inventory()["templates"].items():
        if name in (sds._SPECIAL_LETTER, sds._QERE_ONLY, sds._SILLUQ):
            continue  # Real copies/scaffolds above carry their validated dependencies.
        for optional in (False, True):
            params = {k: [sample] for k in policy["required"]}
            if optional:
                params.update({k: ["__"] for k in policy["optional"]})
            r = deepcopy(base)
            r["sidecar"]["entries"] = []
            r["verse"]["row"][2] = [
                dict(tmpl_name=name.replace("״", '"'), tmpl_params=params)
            ]
            yield f"inventory-role-{name}-{optional}", r
        if policy["role"] == "choice":
            params = {k: ["__"] for k in policy["required"]}
            for i, k in enumerate(policy["fields"]):
                params[k] = [] if i == 0 else [conflict_suffix]
            r = deepcopy(base)
            r["sidecar"]["entries"] = []
            r["verse"]["row"][2] = [
                conflict_prefix,
                dict(tmpl_name=name, tmpl_params=params),
                " ",
            ]
            yield f"shared-site-conflict-{name}", r
            # An exception anchored before a choice must fit every branch.
            form = exception_cases[0]["sidecar"]["entries"][0]["form"]
            parts = sds.clusters(sds.fold(form))
            for mismatch in (False, True):
                params = {k: ["__"] for k in policy["required"]}
                for i, k in enumerate(policy["fields"]):
                    params[k] = [
                        "".join(parts[1:])
                        + ("\N{HEBREW POINT PATAH}" if mismatch and i == 1 else "")
                    ]
                r = deepcopy(base)
                r["sidecar"]["entries"] = [dict(path=[2, 0], offset=0, form=form)]
                r["verse"]["row"][2] = [
                    parts[0],
                    dict(tmpl_name=name, tmpl_params=params),
                ]
                yield f"exception-before-choice-{name}-{mismatch}", r
            for split in range(min(len(sample), 24) + 1):
                for boundary in (False, True):
                    params = {k: ["__"] for k in policy["required"]}
                    for i, k in enumerate(policy["fields"]):
                        params[k] = [
                            sample[:split] + (" " if boundary and i == 1 else "")
                        ]
                    r = deepcopy(base)
                    r["sidecar"]["entries"] = []
                    r["verse"]["row"][2] = [
                        sample[:split],
                        dict(tmpl_name=name, tmpl_params=params),
                        sample[split:],
                    ]
                    yield f"choice-context-{name}-{split}-{boundary}", r


def run(args):
    started = time.monotonic()
    dependency = yyjson_dependency.verify(args.yyjson_dir) if args.port == "c" else None
    root = paths.repo_root()
    (root / ".novc/sds-ports").mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["node", "js/check-sds-golden.mjs", str(args.golden), str(args.sidecar_dir)],
        check=True,
    )
    raw = raw_corpus()
    bundles = {}
    for bk24id in bib_locales.ALL_BK24_IDS:
        for book, verses in source_sidecar.read_file(bk24id, args.sidecar_dir).items():
            for (chapter, verse), entries in verses.items():
                bundles[book, chapter, verse] = entries
    cases = []
    seen = set()
    manifest = None
    templates = {}
    with args.golden.open(encoding="utf-8") as stream:
        for index, line in enumerate(stream):
            record = json.loads(line)
            if index == 0:
                manifest = record
                assert (
                    manifest["schema"] == "mam-sds-golden-v2"
                    and manifest["attribution"]
                )
                continue
            assert (
                record.keys() == {"record", "input", "expected"}
                and record["record"] == "case"
            )
            v = record["input"]
            identity = tuple(v[k] for k in ("book", "chapter", "verse"))
            assert identity not in seen, f"duplicate golden {identity}"
            seen.add(identity)
            equal(v, raw[identity], f"raw input {identity}")
            bundle = dict(
                schema=sds.SOURCE_SIDECAR_SCHEMA,
                book=v["book"],
                chapter=v["chapter"],
                verse=v["verse"],
                entries=bundles.pop(identity, []),
            )
            request = dict(verse=v, sidecar=bundle)
            cases.append(request)
            for path, node in nodes(v["row"]):
                if isinstance(node, dict) and "tmpl_name" in node:
                    templates.setdefault(
                        node["tmpl_name"].replace('"', "״"), (request, path)
                    )
    assert (
        manifest is not None and cases and not bundles
    ), "empty goldens or unused entries"
    if args.require_corpus:
        assert seen == set(raw), f"missing/extra identities: {set(raw)^seen}"
        assert set(manifest["books"]) == set(bib_locales.ALL_BK39_IDS)
    inventory = expected_inventory()
    for name, stored in stored_inventories():
        equal(
            stored,
            {k: v for k, v in inventory.items() if k != "characters"},
            f"{name} stored tables",
        )
    cmd = command(args.port, args.c_mode, args.build_dir)
    transport_count = transport_checks(cmd)
    adapter_count = 0
    if args.port == "lua":
        payloads = [None, [], {}, [cases[0], None, [], {}, "copied\0\U0001f600"]]
        data = "".join(
            json.dumps(p, ensure_ascii=False) + "\n" for p in payloads
        ).encode()
        reference = subprocess.check_output(
            ["node", "js/sds-port-cli.mjs", "--json-roundtrip"], input=data, timeout=60
        )
        actual = subprocess.check_output(
            [*cmd, "--json-roundtrip"], input=data, timeout=60
        )
        equal(
            [json.loads(line) for line in actual.splitlines()],
            [json.loads(line) for line in reference.splitlines()],
            "Lua adapter / Node JSON round trips",
        )
        adapter_count = len(payloads)
    if args.port != "typescript":
        runtime = json.loads(subprocess.check_output([*cmd, "--inventory"], timeout=60))
        equal(runtime, inventory, f"{args.port} complete runtime inventory")
    census = Counter()
    rejection_messages = Counter()
    rejection_categories = Counter()
    rejection_counts = Counter()
    probe_count = 0
    with ExitStack() as stack:
        js = Client(["node", "js/sds-port-cli.mjs"], stack, "javascript")
        client = Client(cmd, stack, f"{args.port}-{args.c_mode}")

        def check(label, request, golden=None):
            py = python_call(request)
            javascript = js.call(request)
            equal(py["ok"], javascript["ok"], f"reference disagreement {label}")
            if py["ok"]:
                equal(
                    py["result"],
                    javascript["result"],
                    f"reference disagreement {label}",
                )
            port = client.call(request)
            equal(port["ok"], py["ok"], f"{args.port} acceptance {label}")
            if port["ok"]:
                equal(port["result"], py["result"], f"{args.port}/Python {label}")
                equal(port["result"], javascript["result"], f"{args.port}/JS {label}")
                if golden is not None:
                    equal(port["result"], golden, f"golden {label}")
                preservation(port["result"], request["verse"], census)
            else:
                for category in (
                    "competing distinctions",
                    "redundant",
                    "form mismatch",
                    "absent or ineligible",
                    "copies differ",
                    "silluq",
                ):
                    if category in py["error"]["message"]:
                        rejection_categories[category] += 1
                rejection_messages[
                    py["error"]["message"].split(":", 1)[0].split(" at ", 1)[0]
                ] += 1
            return port["ok"]

        if not args.probes_only:
            with args.golden.open(encoding="utf-8") as stream:
                next(stream)
                for request, line in zip(cases, stream):
                    record = json.loads(line)
                    identity = tuple(
                        request["verse"][k] for k in ("book", "chapter", "verse")
                    )
                    check(str(identity), request, record["expected"])
        if args.check_errors:
            for label, request in probes(cases, templates):
                accepted = check(label, request)
                rejection_counts["accepted" if accepted else "rejected"] += 1
                probe_count += 1
            assert rejection_categories[
                "competing distinctions"
            ], "campaign did not reach shared-site vote conflicts"
    receipt = dict(
        port=args.port,
        yyjson_dependency=dependency,
        c_mode=args.c_mode,
        build_dir=args.build_dir,
        verses=len(cases),
        corpus_calls=0 if args.probes_only else len(cases),
        books=len({i[0] for i in seen}),
        exact_raw_identity_set=args.require_corpus,
        probes=probe_count,
        transport_probes=transport_count,
        adapter_roundtrips=adapter_count,
        probe_results=dict(rejection_counts),
        rejection_messages=dict(rejection_messages),
        rejection_categories=dict(rejection_categories),
        corpus_template_names=sorted(templates),
        changed_sites=dict(census),
        seconds=round(time.monotonic() - started, 3),
        manifest=manifest,
        oracle_limit="Faithful policy translation; not independent linguistic correctness evidence.",
    )
    build_suffix = (
        "" if args.build_dir == ".novc/sds-build" else "-" + Path(args.build_dir).name
    )
    probe_suffix = "-probes" if args.probes_only else ""
    output = (
        root
        / ".novc/sds-ports"
        / f"{args.port}-{args.c_mode}{build_suffix}{probe_suffix}-receipt.json"
    )
    output.write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                k: v
                for k, v in receipt.items()
                if k not in ("manifest", "rejection_messages", "corpus_template_names")
            }
        )
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--port",
        required=True,
        choices=("java", "c", "ruby", "lua", "haskell", "typescript"),
    )
    parser.add_argument("--c-mode", choices=("c", "cpp"), default="c")
    parser.add_argument("--golden", type=Path, required=True)
    parser.add_argument(
        "--sidecar-dir", type=Path, default=Path("Sheva-dagesh-sidecar")
    )
    parser.add_argument("--require-corpus", action="store_true")
    parser.add_argument("--check-errors", action="store_true")
    parser.add_argument(
        "--probes-only",
        action="store_true",
        help="recheck mutations/inventories without repeating corpus calls; writes a separate receipt",
    )
    parser.add_argument("--build-dir", default=".novc/sds-build")
    parser.add_argument(
        "--yyjson-dir",
        type=Path,
        help="verified external yyjson source directory used by the native build",
    )
    try:
        run(parser.parse_args())
    except yyjson_dependency.DependencyError as error:
        parser.exit(2, f"{error}\n")
