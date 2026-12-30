"""#539 - selectable chord-symbol style, display only."""
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "plugin" / "model" / "ChordSymbolStyle.js"


@pytest.mark.skipif(not shutil.which("node"), reason="node not installed")
def test_format_name():
    cases = [
        ("Cm7b5 — Fret 3 — Drop 2", "sher", "Cmi7(b5) — Fret 3 — Drop 2"),
        ("Cm7b5", "compact", "Cø7"),
        ("Bbmaj7", "sher", "BbMA7"),
        ("F#m7", "compact", "F#-7"),
        ("C7#5", "compact", "C+7"),
        ("C7b9", "sher", "C7(b9)"),
        ("C7", "sher", "C7"),
        ("C7sus4", "compact", "C7sus4"),
        ("C Quartal — E shape", "sher", "C Quartal — E shape"),
        ("My voicing", "compact", "My voicing"),
        ("Cmaj7", "standard", "Cmaj7"),
    ]
    source = re.sub(r"^\.pragma.*$", "", SRC.read_text(encoding="utf-8"), flags=re.M)
    script = source + "\nconsole.log(JSON.stringify(%s.map(function(c){return formatName(c[0], c[1])})))" % json.dumps(cases)
    out = subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True, encoding="utf-8").stdout
    assert json.loads(out) == [c[2] for c in cases]
