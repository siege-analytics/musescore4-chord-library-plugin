"""#659 stage 4 - the library's files have to agree with each other."""
import json
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugin"
CORPUS = PLUGIN / "data" / "masters-corpus"

# Corpus folders that are not a master, and why.
NOT_MASTERS = {
    "bill-carter": "misfiled Alan de Mause scan (#360), kept as run history",
    "brent-greenan": "misfiled Brent Vaartstra scan (#360), kept as run history",
    "greene": "raw Ted Greene downloads; the master is ted-greene",
}


def _load(*parts):
    return json.loads(PLUGIN.joinpath(*parts).read_text(encoding="utf-8"))


def _master_ids():
    return {m["id"] for m in _load("data", "masters.json")["masters"]}


def test_every_corpus_folder_is_a_known_master():
    folders = {p.name for p in CORPUS.iterdir() if p.is_dir()}
    assert folders - _master_ids() - set(NOT_MASTERS) == set()


def test_every_rule_file_belongs_to_a_master():
    # Ellington skips, and sync_library refuses, rules with no master entry.
    owners = {p.relative_to(CORPUS).parts[0] for p in CORPUS.glob("*/*/derived/engine-rules.json")}
    assert owners - _master_ids() == set()


def test_plugin_profiles_point_at_catalog_styles():
    styles = {s["id"] for s in _load("data", "styles.json")["styles"]}
    profiles = _load("config", "styles.json")["profiles"]
    links = {p["id"]: p.get("catalogStyle") for p in profiles if p.get("builtin")}
    assert links.pop("default") is None
    assert set(links.values()) <= styles, links
