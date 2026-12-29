"""#540 - drop 2&3 and drop 2&4 are their own categories."""
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "plugin" / "model" / "VoicingCalculator.js"


@pytest.mark.skipif(not shutil.which("node"), reason="node not installed")
def test_classify_drop():
    source = re.sub(r"^\.(pragma|import).*$", "", SRC.read_text(encoding="utf-8"), flags=re.M)
    # Cmaj7 in root-to-top MIDI numbers for each spacing.
    cases = [
        [60, 64, 67, 71],  # close: C E G B
        [55, 60, 64, 71],  # drop 2: G C E B
        [52, 60, 67, 71],  # drop 3: E C G B
        [52, 55, 60, 71],  # drop 2&3: E G C B
        [48, 55, 64, 71],  # drop 2&4: C G E B
        [48, 55, 60, 64],  # doubled root: not a drop voicing
    ]
    script = source + "\nconsole.log(JSON.stringify(%s.map(classifyDrop)))" % json.dumps(cases)
    out = subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout
    assert json.loads(out) == ["close", "drop2", "drop3", "drop23", "drop24", None]
