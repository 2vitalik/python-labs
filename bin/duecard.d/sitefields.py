"""The card as the site's own fields on a lab (T499 Q4): what each column is, and the value a ledger row gives it. A field's
key is fixed here — the site makes it from the first title it is given, so a field is made under its key and named after."""
from collections.abc import Callable
from typing import NamedTuple

LIGHT = (("ok", "вчасно", "✅", "green"), ("late", "пізно", "🐢", "yellow"), ("no", "ні", "❌", "red"), ("look", "глянути", "❓", "gray"))
LEVEL = (("none", "нема", "➖", "gray"), ("demo", "демка", "🟣", "purple"), ("async", "асинхронний", "🔵", "blue"), ("online", "онлайн", "🟢", "green"))
FLAG = (("slip", "пізно менш як на годину", "⏱", ""), ("almost", "три завдання з чотирьох", "🧩", ""), ("price", "сьогоднішні ціни — інший рівень", "💱", ""),
        ("aim", "план вищий, ніж ☘️ на строк", "🎯", ""), ("side", "в іншій гілці було більше", "🌿", ""),
        ("differ", "правила і звіт розходяться", "⚖️", ""), ("repo_late", "репозиторій — після строку", "📦", ""),
        ("seen", "зріз побачено із запізненням", "🕓", ""), ("ext_late", "подовження записано після строку", "📝", ""),
        ("stale", "доступу нема, старий клон", "🔒", ""), ("video", "демки нема, є інше відео", "🎞", ""),
        ("broken", "файл на зрізі не розбирається", "💥", ""), ("recut", "звіт читав інший коміт", "✂️", ""),
        ("dates", "дати комітів підозрілі", "📆", ""), ("unsure", "агент не певен у вердикті", "🤔", ""), ("error", "клон не читається", "⚠️", ""))


class F(NamedTuple):
    key: str
    title: str
    emoji: str
    type: str
    about: str
    value: Callable[[dict], object]
    options: tuple = ()

    def body(self, title: str | None = None) -> dict:
        """What POST and PUT /api/fields take; `title` — the key itself, for the first call."""
        options = [{"id": i, "text": t, "emoji": e, "color": c} for i, t, e, c in self.options]
        return {"title": title or self.title, "emoji": self.emoji, "type": self.type, "options": options, "scope": "lab", "about": self.about,
                "spread": False}


def days(light: str, n: str, guess: bool = False) -> Callable[[dict], object]:
    """Days late where the light says «late»; for the code — the rules' guess where the card waits for a review."""
    return lambda r: r[n] if r[light] == "late" else r["guess_days"] if guess and r["guess"] == "late" else None


FIELDS = (
    F("due-all", "Картка: разом", "🏁", "select", "Найгірше з трьох — код, демка, ☘️ на свій рівень. Підказка з bin/duecard, не вердикт: останнє слово — «Слово викладача»",
      lambda r: r["all"], LIGHT),
    F("due-days", "Картка: днів", "🐢", "number", "Пізно, днів: найбільше запізнення з трьох, коли все зрештою зʼявилось", lambda r: r["days"]),
    F("due-flags", "Картка: глянути", "🚩", "multi", "Що варто перевірити очима, перш ніж вірити картці", lambda r: [i for i, *_ in FLAG if i in r["flags"]], FLAG),
    F("due-code", "Код на строк", "💻", "select", "Обовʼязкові завдання теми на останньому коміті до свого строку — за звітом агента; три з чотирьох, де четверте зроблено "
      "частково, — зараховано (🧩); ❓ — звіту нема, а правила скану знайшли не все, або три з чотирьох зʼявились уже після строку",
      lambda r: r["code"], LIGHT),
    F("due-code-k", "Код: із 4", "🧩", "number", "Скільки з чотирьох обовʼязкових завдань було на зрізі: за звітом агента, без нього — за правилами скану",
      lambda r: r["done"] if r["done"] is not None else r["k"] if r["cut"] else None),
    F("due-code-days", "Код: днів", "🐢", "number", "Пізно, днів: коли після строку зʼявився коміт з усіма обовʼязковими; для ❓ — за правилами скану",
      days("code", "code_days", guess=True)),
    F("due-code-ready", "Код: готово з", "📅", "date", "День першого коміту після строку, де вже є всі обовʼязкові", lambda r: r["ready"] if r["code"] != "ok" else None),
    F("due-demo", "Демка на строк", "🎬", "select", "Перше посилання на відео-демку лаби — до свого строку чи після", lambda r: r["demo"], LIGHT),
    F("due-demo-days", "Демка: днів", "🐢", "number", "Пізно, днів: коли після строку зʼявилось перше посилання", days("demo", "demo_days")),
    F("due-wood", "Монеток на строк", "☘️", "number", "Скільки ☘️ показувала «Моя гра» наприкінці дня строку: заявлене й «за запитом». Сторінка гри сьогодні рахує за нинішніми цінами — число там може бути іншим; порожньо — гри ще не було",
      lambda r: r["wood_due"] if r["game"] else None),
    F("due-level", "Рівень на строк", "🎚", "select", "На який захист вистачало ☘️ у день строку", lambda r: r["level"] or "none", LEVEL),
    F("due-own-level", "Свій рівень", "🎯", "select", "Захист, на який студент пішов по факту: онлайн чи наживо — 🟢, відео захисту — 🔵, ще ніякого — 🟣",
      lambda r: r["own"], LEVEL[1:]),
    F("due-own", "Монеток на свій рівень", "☘️", "select", "Чи вистачало ☘️ у день строку на свій рівень", lambda r: r["wood"], LIGHT),
    F("due-own-days", "Монетки: днів", "🐢", "number", "Пізно, днів: через скільки після строку ☘️ стало досить на свій рівень", days("wood", "wood_days")),
    F("due-claims", "Заявлене ↔ код, %", "🔗", "number", "Скільки із заявлених на день строку карток коду правила скану підтверджують на зрізі",
      lambda r: round(100 * r["claims_ok"] / r["claims_of"]) if r["claims_of"] else None),
)
HEAD, TAIL = 3, ("lab.met", "lab.note", "lab.due", "lab.ext")  # the hint, then the teacher's word beside it, then what stands behind
COLS = ",".join([*(f"f.{f.key}.lab" for f in FIELDS[:HEAD]), *TAIL, *(f"f.{f.key}.lab" for f in FIELDS[HEAD:]), "way", "plan"])


def slug(lab: int) -> str:
    """The address the site makes of the view's title (core.fields.slugify) — what a view is known by once it is renamed."""
    return f"kartka-stroku-{lab}"


def view(lab: int) -> dict:
    return {"title": f"Картка строку {lab}", "emoji": "🪪", "folder": "Картки строку", "pinned": False,
            "about": "Що студент мав на свій строк — код, демка, ☘️ на рівень захисту — і на скільки днів пізніше стало готово. Підказка з bin/duecard: "
                     "останнє слово — «Слово викладача». Колонки картки руками не правити: наступний запис їх перепише — своє пиши в «Слово» й «Нотатку».",
            "query": {"lab": str(lab), "cols": COLS, "group": "f.due-all.lab", "sort": "-f.due-days.lab"}}
