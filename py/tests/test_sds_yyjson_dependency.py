"""Differential pin/refusal checks using synthetic source bytes, with no network.

The real pinned acquisition and C/C++ acceptance are change-triggered cloud checks.
SPDX-License-Identifier: GPL-3.0-only
"""

from copy import deepcopy
import hashlib
import json
from types import SimpleNamespace

import pytest

from phonetic_mam import sds_port_check, yyjson_dependency as dependency


@pytest.fixture
def pin(tmp_path, monkeypatch):
    payloads = {
        "yyjson.c": b"synthetic C\n",
        "yyjson.h": b"synthetic header\n",
        "LICENSE": b"synthetic notice\n",
    }
    value = {
        "version": "0.12.0",
        "commit": "a" * 40,
        "repository": "https://github.com/ibireme/yyjson",
        "files": {
            name: {
                "path": "LICENSE" if name == "LICENSE" else "src/" + name,
                "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(),
            }
            for name, raw in payloads.items()
        },
    }
    path = tmp_path / "pin.json"
    path.write_text(json.dumps(value))
    monkeypatch.setattr(dependency, "_pin_path", lambda: path)
    calls = []

    def download(url, size):
        assert ("/" + value["commit"] + "/") in url
        name = url.rsplit("/", 1)[1]
        assert size == len(payloads[name])
        calls.append(name)
        return payloads[name]

    monkeypatch.setattr(dependency, "_download", download)
    return value, payloads, path, calls


def test_fetch_round_trip_and_offline_cache_reuse(pin, tmp_path):
    value, payloads, _, calls = pin
    cache = tmp_path / "cache"
    result = dependency.fetch(cache)
    assert result["commit"] == value["commit"]
    assert {p.name: p.read_bytes() for p in cache.iterdir()} == payloads
    assert set(calls) == set(payloads)
    calls.clear()
    assert dependency.fetch(cache) == dependency.verify(cache) == result
    assert calls == []


def test_bad_existing_cache_is_not_overwritten_or_accepted(pin, tmp_path):
    _, _, _, calls = pin
    cache = tmp_path / "cache"
    dependency.fetch(cache)
    header = cache / "yyjson.h"
    header.write_bytes(b"changed")
    before = {p.name: p.read_bytes() for p in cache.iterdir()}
    calls.clear()
    with pytest.raises(dependency.DependencyError, match="pin mismatch: yyjson.h"):
        dependency.fetch(cache)
    assert {p.name: p.read_bytes() for p in cache.iterdir()} == before
    assert calls == []


def test_bad_download_installs_no_partial_cache(pin, tmp_path, monkeypatch):
    _, payloads, _, _ = pin
    monkeypatch.setattr(
        dependency,
        "_download",
        lambda url, size: payloads[url.rsplit("/", 1)[1]] + b"!",
    )
    cache = tmp_path / "cache"
    with pytest.raises(dependency.DependencyError, match="pin mismatch"):
        dependency.fetch(cache)
    assert not cache.exists() and not list(tmp_path.glob(".yyjson-*"))


def test_interrupted_download_installs_no_partial_cache(pin, tmp_path, monkeypatch):
    _, payloads, _, _ = pin

    def interrupted(url, size):
        name = url.rsplit("/", 1)[1]
        if name == "yyjson.h":
            raise OSError("synthetic transport failure")
        return payloads[name]

    monkeypatch.setattr(dependency, "_download", interrupted)
    cache = tmp_path / "cache"
    with pytest.raises(dependency.DependencyError, match="Could not fetch pinned"):
        dependency.fetch(cache)
    assert not cache.exists() and not list(tmp_path.glob(".yyjson-*"))


@pytest.mark.parametrize(
    "fault", ["version", "commit", "repository", "path", "size", "digest"]
)
def test_malformed_pin_is_refused(pin, fault):
    value, _, path, _ = pin
    broken = deepcopy(value)
    if fault in {"version", "commit", "repository"}:
        broken[fault] = "unverified"
    else:
        key, bad = {
            "path": ("path", "../../outside"),
            "size": ("bytes", True),
            "digest": ("sha256", "not a digest"),
        }[fault]
        broken["files"]["yyjson.h"][key] = bad
    path.write_text(json.dumps(broken))
    with pytest.raises(dependency.DependencyError, match="Invalid yyjson pin"):
        dependency.load_pin()


def test_checker_refuses_dependency_before_running_golden(pin, tmp_path, monkeypatch):
    def unexpected(*args, **kwargs):
        raise AssertionError("must refuse before any golden/corpus subprocess")

    monkeypatch.setattr(sds_port_check.subprocess, "run", unexpected)
    with pytest.raises(dependency.DependencyError, match="Missing yyjson pin file"):
        sds_port_check.run(SimpleNamespace(port="c", yyjson_dir=tmp_path / "missing"))
    assert not (tmp_path / "missing").exists()


def test_cache_cannot_restore_tracked_vendoring(pin, tmp_path, monkeypatch):
    root = tmp_path / "repo"
    monkeypatch.setattr(dependency.paths, "repo_root", lambda: root)
    with pytest.raises(dependency.DependencyError, match="outside Git"):
        dependency.fetch(root / "c/vendor/yyjson")
    assert not root.exists()
