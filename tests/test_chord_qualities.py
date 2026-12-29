"""Every chord-quality name in catalog and rule data resolves in the shared vocabulary."""

import glob
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as handle:
        return json.load(handle)


VOCAB = _load("plugin", "data", "chord-qualities.json")
CANONICAL = {name for members in VOCAB["families"].values() for name in members}
ALIASES = {alias: name for name, spellings in VOCAB["aliases"].items() for alias in spellings}


class ChordQualityVocabularyTests(unittest.TestCase):
    def test_vocabulary_is_unambiguous(self):
        members = [name for names in VOCAB["families"].values() for name in names]
        self.assertEqual(len(members), len(set(members)), "quality listed in two families")
        spellings = [a for names in VOCAB["aliases"].values() for a in names]
        self.assertEqual(len(spellings), len(set(spellings)), "alias used twice")
        self.assertFalse(set(spellings) & CANONICAL, "alias is also a canonical name")
        self.assertFalse(set(VOCAB["aliases"]) - CANONICAL, "alias for an unknown quality")

    def test_catalog_qualities_resolve(self):
        used = set()
        for path in (("plugin", "data", "voicings.json"),
                     ("references", "lesson-voicings-ted-greene.json")):
            for row in _load(*path)["voicings"]:
                used.add(row["chord_quality"])
                used.update(row.get("also_qualities", []))
        self.assertEqual(sorted(used - CANONICAL - set(ALIASES)), [])

    def test_rule_bindings_resolve(self):
        used = set()
        pattern = os.path.join(ROOT, "plugin", "data", "masters-corpus", "**", "engine-rules.json")
        for path in glob.glob(pattern, recursive=True):
            with open(path, encoding="utf-8") as handle:
                for rule in json.load(handle)["engine_rules"]:
                    bound = rule.get("quality_binding") or []
                    used.update([bound] if isinstance(bound, str) else bound)
        self.assertTrue(used, "no engine rules found")
        known = CANONICAL | set(ALIASES) | set(VOCAB["families"]) | {"any"}
        self.assertEqual(sorted(used - known), [])


if __name__ == "__main__":
    unittest.main()
