#!/usr/bin/env python3
"""Build every asset of a library release (#659).

One ``library-vX.Y.Z`` release carries the voicing catalog, the styles, idioms
and masters catalogs, and the engine rules, all from one commit. Ellington's
``manage.py sync_library --release <tag>`` loads them together.

    python3 scripts/build_library_release.py --version 2.5.0 --out-dir dist/

Writes the files plus ``library-manifest.json``, which lists their sha256.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tarfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA = REPO_ROOT / "plugin" / "data"
CATALOGS = ["styles.json", "idioms.json", "masters.json", "chord-qualities.json"]
ASSETS = [
    "voicings-library.json",
    "catalogs.tar.gz",
    "engine-rules-bundle.tar.gz",
    "manifest.json",  # engine-rules manifest
]


def _git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=REPO_ROOT, text=True).strip()


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(version: str, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    commit = _git("rev-parse", "HEAD")
    built_at = _git("show", "-s", "--format=%cI", "HEAD")

    catalog = out / "voicings-library.json"
    catalog.unlink(missing_ok=True)
    subprocess.run(
        ["node", "scripts/build_lesson_catalog.js", "plugin/data/voicings.json",
         str(catalog.resolve()), version, commit, built_at],
        cwd=REPO_ROOT, check=True,
    )
    # Kept so `sync_voicings --release` still works on its own.
    (out / "voicings-library.json.sha256").write_text(
        f"{_sha256(catalog)}  voicings-library.json\n", encoding="utf-8")

    with tarfile.open(out / "catalogs.tar.gz", "w:gz") as tar:
        for name in CATALOGS:
            tar.add(DATA / name, arcname=name)

    subprocess.run(
        [sys.executable, "scripts/build_engine_rules_bundle.py",
         "--bundle-version", version, "--out-dir", str(out.resolve())],
        cwd=REPO_ROOT, check=True,
    )

    manifest = {
        "library_version": version,
        "plugin_commit_sha": commit,
        "built_at": built_at,
        "assets": {name: _sha256(out / name) for name in ASSETS},
    }
    (out / "library-manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--out-dir", required=True, type=Path)
    args = parser.parse_args()
    build(args.version, args.out_dir)


if __name__ == "__main__":
    main()
