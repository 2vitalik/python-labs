"""The videos as the site's own fields on a student (T519): what each column is, and the value a student's rows (state.rows)
give it. A field's key is fixed here — the site makes it of the first title it is given, so a field is made under its key."""
from collections.abc import Callable
from typing import NamedTuple

import state

ALL = (("ok", "усе", "✅", "green"), ("part", "частково", "🟡", "yellow"), ("no", "нічого", "❌", "red"))
FILE = (("ok", "скачано", "💾", "green"), ("no", "не скачалось", "⚠️", "red"), ("wait", "ще не пробували", "⏳", "gray"))
WHY = tuple((w, text, emoji, "") for w, (text, emoji) in state.WHY.items())
HINT = "за останньою версією посилання"


class F(NamedTuple):
    key: str
    title: str
    emoji: str
    type: str
    about: str
    value: Callable[[list[dict]], object]  # of the rows of one student, one at least
    options: tuple = ()

    def body(self, title: str | None = None) -> dict:
        """What POST and PUT /api/fields take; `title` — the key itself, for the first call."""
        options = [{"id": i, "text": t, "emoji": e, "color": c} for i, t, e, c in self.options]
        return {"title": title or self.title, "emoji": self.emoji, "type": self.type, "options": options, "scope": "student", "about": self.about,
                "spread": False}


def whole(rows: list[dict]) -> str:
    got = {r["state"] == "ok" for r in rows}
    return "part" if len(got) == 2 else "ok" if True in got else "no"


def of(kind: str, rows: list[dict]) -> list[dict]:
    return [r for r in rows if state.kind(r["slot"]) == kind]


def came(slot: str) -> Callable[[list[dict]], object]:
    return lambda rows: next((r["state"] for r in rows if r["slot"] == slot), None)


def golds(rows: list[dict]) -> int | None:
    gold = of("gold", rows)
    return sum(r["state"] == "ok" for r in gold) if gold else None


FIELDS = (
    F("video-all", "Відео: скачано", "💾", "select", f"Чи лежать усі відео студента на ноутбуці, {HINT}; порожньо — посилань нема", whole, ALL),
    F("video-miss", "Відео: не скачано", "📭", "number", f"Скільки відео ще не на ноутбуці, {HINT}", lambda rows: sum(r["state"] != "ok" for r in rows) or None),
    F("video-why", "Відео: чому ні", "⚠️", "multi", "Чому відео не скачалось: закрите чи приватне — просити доступ, видалене чи не відео — нове посилання",
      lambda rows: [w for w in state.WHY if w in {r["why"] for r in rows}], WHY),
    *(F(f"video-demo{n}", f"Демка {n}: файл", "🎬", "select", f"Демо-відео до лаби {n} на ноутбуці, {HINT}; порожньо — посилання нема", came(f"demo{n}"), FILE) for n in (3, 4)),
    *(F(f"video-def{n}", f"Захист {n}: файл", "🔵", "select", f"Відео-захист {n} на ноутбуці, {HINT}; порожньо — посилання нема", came(f"defense{n}"), FILE) for n in (1, 2)),
    F("video-gold", "Золоті: файлів", "🥇", "number", "Скільки відео золотих карток на ноутбуці; порожньо — жодного посилання", golds),
    F("video-def-min", "Захисти: хвилин", "⏱", "number", "Скільки хвилин тривають скачані відео-захисти; те саме відео двічі — раз", lambda rows: state.minutes(of("defense", rows))),
    F("video-min", "Відео: хвилин", "⏱", "number", "Скільки хвилин тривають усі скачані відео; те саме відео двічі — раз", state.minutes),
)
SITE = {"video-demo3": "demo3", "video-demo4": "demo4", "video-def1": "defense1", "video-def2": "defense2"}  # the site's own column of the link — beside
SLUG = "video-skachano"  # the address the site makes of the title (core.fields.slugify)
VIEW = {"title": "Відео: скачано", "emoji": "💾", "folder": "Відео", "pinned": False,
        "about": "Що з відео студентів уже лежить на ноутбуці, чого нема й чому; поруч — самі посилання. Колонки пише bin/videos push — руками не правити: "
                 "наступний запис їх перепише.",
        "query": {"cols": ",".join(c for f in FIELDS for c in (f"f.{f.key}", SITE.get(f.key)) if c), "sort": "-f.video-miss"}}
