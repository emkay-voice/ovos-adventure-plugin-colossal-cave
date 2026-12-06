"""Colossal Cave holds together: every room, thing, exit, rule and picture
has what it needs in every language - and the game can be won in each."""
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "adventure.json").read_text(encoding="utf-8"))
LANGS = sorted(p.name for p in (ROOT / "locale").iterdir() if p.is_dir())
PICTURES = {p.stem for p in (ROOT / "pictures").glob("*.svg")}


def flat(lang):
    return json.loads((ROOT / "locale" / lang / "adventure.json").read_text(encoding="utf-8"))


def texts(lang):
    """A language's texts as the engine uses them (the files keep flat keys, for OVOS Localize)."""
    from ovos_skill_adventure.engine import nest
    return nest(flat(lang))


def exit_ids():
    return {f"{room}.{name}" for room, r in DATA["rooms"].items() for name in r.get("exits", {})}


def test_rooms_and_exits_lead_somewhere():
    assert DATA["start"] in DATA["rooms"] and DATA["win"] in DATA["rooms"]
    for room, r in DATA["rooms"].items():
        for name, e in r.get("exits", {}).items():
            assert e.get("to", name) in DATA["rooms"], (room, name)


def test_things_are_in_rooms_with_pictures():
    for item, d in DATA["items"].items():
        assert d["in"] in DATA["rooms"], item
        assert d.get("picture", item) in PICTURES, item
    for room, r in DATA["rooms"].items():
        assert r.get("picture", room) in PICTURES, room


def test_rules_name_what_exists():
    things, exits = set(DATA["items"]), exit_ids()
    for rule in DATA["actions"]:
        verb = next(v for v in ("look", "take", "use", "go") if v in rule)
        assert rule[verb] in (set(DATA["rooms"]) if verb == "go" else things | {"*"}), rule
        if "on" in rule:
            assert rule["on"] in things | exits | {"*"}, rule


def _says(lang):
    """Every text key the adventure refers to."""
    keys = set()
    for rule in DATA["actions"]:
        keys |= {rule[k] for k in ("say", "else") if k in rule}
    for item in DATA["items"].values():
        if "stuck" in item:
            keys.add(item["stuck"])
    for r in DATA["rooms"].values():
        for e in r.get("exits", {}).values():
            if "locked_say" in e:
                keys.add(e["locked_say"])
    for hint in DATA["hints"]:
        keys |= set(hint["say"])
    return keys


@pytest.mark.parametrize("lang", LANGS)
def test_every_language_has_every_text(lang):
    assert not any(isinstance(v, dict) for v in flat(lang).values())      # flat, as OVOS Localize reads it
    assert set(flat(lang)) == set(flat("en-US"))
    t, english = texts(lang), texts("en-US")
    assert t["title"] and t["names"] and t["about"] and t["intro"] and t["win"]
    assert set(t["rooms"]) == set(DATA["rooms"])
    assert set(t["items"]) == set(DATA["items"])
    assert set(t["exits"]) == exit_ids()
    assert _says(lang) <= set(t["say"]) and set(t["say"]) == set(english["say"])
    for kind in ("rooms", "items"):
        for key, value in t[kind].items():
            assert value["name"] and value.get("description"), (lang, kind, key)
    for key, value in t["exits"].items():
        assert value["names"], (lang, key)              # the way out is in the room's own description


def test_the_entry_point():
    from ovos_adventure_plugin_colossal_cave import folder
    assert (folder() / "adventure.json").is_file()


WALKTHROUGH = json.loads((Path(__file__).parent / "walkthroughs.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("lang", sorted(WALKTHROUGH))
def test_the_game_can_be_won(lang):
    engine = pytest.importorskip("ovos_skill_adventure.engine")
    words_file = Path(engine.__file__).parent / "locale" / lang / "adventure.json"
    words = engine.nest(json.loads(words_file.read_text(encoding="utf-8")))
    words["say"] = {k: (v[0] if isinstance(v, list) else v) for k, v in words["say"].items()}
    a = engine.Adventure("colossal-cave", DATA, texts(lang))
    g = a.new_game()
    e = engine.Engine(a, g, words)
    for line in WALKTHROUGH[lang]:
        e.handle(line)
    assert g["won"], g


@pytest.mark.parametrize("lang", LANGS)
def test_the_store_knows_it_in_every_language(lang):
    """locale/<lang>/skill.json: the name, what it is and what to say, for the skill stores."""
    import json
    skill = json.loads((ROOT / "locale" / lang / "skill.json").read_text(encoding="utf-8"))
    texts = json.loads((ROOT / "locale" / lang / "adventure.json").read_text(encoding="utf-8"))
    assert skill["name"] == texts["title"] and skill["description"] == texts["about"]
    assert len(skill["examples"]) >= 3 and texts["title"] in skill["examples"][0]
