"""The rule words' shelves and help (T419): CORE — the first screen of the pick · OFF — set aside, not offered (twins and
vague words; old rules still read them, the server still takes them) · HELP — hint, example, synonyms, side for each offered word.
A word back from OFF is one line out of it plus its HELP."""
from models.vocab_if import IF
from models.vocab_then import THEN
from models.vocab_when import WHEN

CORE = {
    "triggers": {"contact", "enter", "edge", "input", "tick", "timer", "counter", "hp_zero", "all_gone", "all_on",
                 "level_start", "died"},
    "conditions": {"free", "occupied", "state", "has", "counter", "moving", "prob"},
    "effects": {"disappear", "spawn_at", "transform", "respawn", "block", "push", "move", "face", "damage", "lives", "score",
                "counter", "set_state", "clear_state", "grow", "win", "lose", "next_level", "restart", "window", "message"},
}

OFF = {
    "triggers": {
        "rng": "Бери «кожен тік» і умову «з ймовірністю».",
        "picked": "Бери «А стає на клітину Б» і ефект «бере / отримує предмет».",
        "destroyed": "Бери «А загинув / знищений».",
    },
    "conditions": {"timer": "Бери умову «лічильник» з іменем «час»."},
    "effects": {
        "spawn": "Бери «зʼявляється»: місце — словами, можна не казати.",
        "clone": "Бери «зʼявляється».",
        "give": "Бери «бере / отримує предмет».",
        "use": "Бери «втрачає предмет» і ефект, який дає предмет.",
        "paint": "Бери «позначити / зафарбувати клітину».",
        "fill": "Бери «відкрити клітини» або опиши словами.",
        "game_over": "Бери «поразка 💀».",
        "pass_turn": "Бери «хід переходить».",
    },
}

SIDE_B = {  # the IF / THEN words whose «who» usually is the trigger's other side: the etalons' count (T419) + by sense
    "conditions": set(),
    "effects": {"disappear", "damage", "push", "pull", "clear_state"},
}

HELP = {
    slot: {k: {"hint": h, "eg": eg, "words": words.split(" · ")} | ({"side": "b"} if k in SIDE_B.get(slot, ()) else {})
           for k, (h, eg, words) in texts.items()}
    for slot, texts in (("triggers", WHEN), ("conditions", IF), ("effects", THEN))
}


def help_of(slot: str, kind: str) -> dict:
    """The fields vocab() adds to a word: core / off / hint / eg / words / side — only those it has."""
    out = dict(HELP[slot].get(kind, {}))
    if kind in CORE[slot]:
        out["core"] = True
    if kind in OFF[slot]:
        out["off"] = OFF[slot][kind]
    return out
