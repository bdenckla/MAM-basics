"""Acquire/verify the native SDS cloud check's external yyjson source pin.

Clients supply yyjson themselves; only this repository's cloud build uses this cache.
SPDX-License-Identifier: GPL-3.0-only
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.error import URLError
from urllib.request import urlopen

from mb_cmn import paths

_FILES = {"yyjson.c": "src/yyjson.c", "yyjson.h": "src/yyjson.h", "LICENSE": "LICENSE"}
_REPOSITORY = "https://github.com/ibireme/yyjson"


class DependencyError(RuntimeError):
    """A missing, malformed or unverified build dependency."""


def _pin_path():
    return paths.repo_root() / "native/sds/yyjson-pin.json"


def load_pin():
    try:
        pin = json.loads(_pin_path().read_text(encoding="utf-8"))
        valid = (
            set(pin) == {"version", "commit", "repository", "files"}
            and isinstance(pin["version"], str)
            and re.fullmatch(r"\d+\.\d+\.\d+", pin["version"])
            and isinstance(pin["commit"], str)
            and re.fullmatch(r"[0-9a-f]{40}", pin["commit"])
            and pin["repository"] == _REPOSITORY
            and set(pin["files"]) == set(_FILES)
        )
        if not valid:
            raise ValueError("invalid fields/version/commit/repository")
        for name, upstream in _FILES.items():
            item = pin["files"][name]
            if not (
                set(item) == {"path", "bytes", "sha256"}
                and item["path"] == upstream
                and type(item["bytes"]) is int
                and item["bytes"] > 0
                and isinstance(item["sha256"], str)
                and re.fullmatch(r"[0-9a-f]{64}", item["sha256"])
            ):
                raise ValueError(f"invalid source pin for {name}")
        return pin
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise DependencyError(f"Invalid yyjson pin: {error}") from error


def default_directory():
    return paths.novc_dir() / "sds-deps" / ("yyjson-" + load_pin()["version"])


def _directory(directory):
    directory = Path(directory).resolve()
    root = paths.repo_root().resolve()
    if directory.is_relative_to(root) and not directory.is_relative_to(root / ".novc"):
        raise DependencyError(
            "yyjson cache must be outside Git: use .novc/ or external cloud scratch"
        )
    return directory


def _check(raw, item, name):
    if len(raw) != item["bytes"] or hashlib.sha256(raw).hexdigest() != item["sha256"]:
        raise DependencyError(
            f"yyjson pin mismatch: {name}; refusing unverified dependency"
        )


def _verify(directory, pin):
    for name, item in pin["files"].items():
        try:
            raw = (directory / name).read_bytes()
        except OSError as error:
            raise DependencyError(
                f"Missing yyjson pin file {directory / name}; run py/main_sds_yyjson.py fetch"
            ) from error
        _check(raw, item, name)
    return {"directory": str(directory), **pin}


def verify(directory=None):
    """Read-only verification against the tracked pin; no trust-on-first-use."""
    pin = load_pin()
    return _verify(
        _directory(default_directory() if directory is None else directory), pin
    )


def _download(url, size):
    with urlopen(url, timeout=30) as response:
        return response.read(size + 1)


def fetch(directory=None):
    """Install only a complete verified pin; never overwrite an existing bad cache."""
    pin = load_pin()
    directory = _directory(default_directory() if directory is None else directory)
    if directory.exists():
        return _verify(directory, pin)
    directory.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(
        prefix=".yyjson-", dir=directory.parent
    ) as temporary:
        temporary = Path(temporary)
        for name, item in pin["files"].items():
            url = f"https://raw.githubusercontent.com/ibireme/yyjson/{pin['commit']}/{item['path']}"
            try:
                raw = _download(url, item["bytes"])
            except (OSError, URLError) as error:
                raise DependencyError(
                    f"Could not fetch pinned yyjson {name}: {error}"
                ) from error
            _check(raw, item, name)
            (temporary / name).write_bytes(raw)
        _verify(temporary, pin)
        if directory.exists():
            raise DependencyError(f"yyjson cache appeared during fetch: {directory}")
        os.rename(temporary, directory)
    return _verify(directory, pin)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("fetch", "verify"))
    parser.add_argument("--directory", type=Path)
    args = parser.parse_args()
    try:
        result = (fetch if args.action == "fetch" else verify)(args.directory)
    except DependencyError as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, indent=2))
