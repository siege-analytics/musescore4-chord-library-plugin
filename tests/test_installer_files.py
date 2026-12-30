"""The installer packages must contain everything the plugin loads."""
import importlib.util
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

spec = importlib.util.spec_from_file_location("build_installer", REPO / "scripts" / "build_installer.py")
build_installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_installer)


def test_every_import_and_bundled_data_file_ships():
    files = set(build_installer.distribution_files())
    missing = []
    for rel in sorted(files):
        if not rel.startswith("plugin/") or not rel.endswith((".qml", ".js")):
            continue
        source = (REPO / rel).read_text(encoding="utf-8")
        for target in re.findall(r'^\s*\.?import\s+"([^"]+\.(?:js|qml))"', source, re.M):
            path = ((REPO / rel).parent / target).resolve()
            if path.relative_to(REPO).as_posix() not in files:
                missing.append((rel, target))
    assert not missing
    for needed in ("plugin/data/masters.json", "plugin/config/modes.json",
                   "plugin/tunings/standard.json", "scripts/export_gp5.py"):
        assert needed in files
    assert not any("masters-corpus" in f for f in files)
