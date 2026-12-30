"""#664 - a shape is not filed under a quality that needs a note it lacks."""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "plugin" / "data" / "voicings.json"

# The interval that names each quality.
DEFINING = {
    "aug": {"#5"}, "aug7": {"#5"}, "augMaj7": {"#5"},
    "dom7b13": {"b13", "#5"}, "dom7sharp11": {"#11", "#4"},
}


def test_shapes_contain_the_note_that_names_them():
    wrong = [
        (v["id"], v["chord_quality"])
        for v in json.loads(DATA.read_text(encoding="utf-8"))["voicings"]
        if v["chord_quality"] in DEFINING and not DEFINING[v["chord_quality"]] & set(v["intervals"])
    ]
    assert wrong == []
