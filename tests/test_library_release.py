"""#659 - one release carries everything, with checksums."""
import hashlib
import importlib.util
import json
import shutil
import tarfile
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_library_release", REPO / "scripts" / "build_library_release.py")
library = importlib.util.module_from_spec(spec)
spec.loader.exec_module(library)


@pytest.mark.skipif(not shutil.which("node") or not (REPO / ".git").exists(), reason="needs node and git")
def test_build(tmp_path):
    manifest = library.build("99.0.0", tmp_path)
    for name, digest in manifest["assets"].items():
        assert hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() == digest
    voicings = json.loads((tmp_path / "voicings-library.json").read_text(encoding="utf-8"))["manifest"]
    rules = json.loads((tmp_path / "manifest.json").read_text(encoding="utf-8"))
    assert voicings["plugin_commit_sha"] == rules["plugin_commit_sha"] == manifest["plugin_commit_sha"]
    with tarfile.open(tmp_path / "catalogs.tar.gz") as tar:
        assert sorted(tar.getnames()) == sorted(library.CATALOGS)
