"""The site's own views of /table (T352): ODS has no repositories — a lab is a card, an answer line and the teacher's points.
The teacher edits the views afterwards: this is only where they start."""
from pathlib import Path

from core import fields_seed, table_catalog, views_seed
from core.config import settings

import table_bricks  # noqa: F401 — the site's bricks of views (T474)

table_catalog.FILE = Path(__file__).with_name("table_cols.json")  # node core/ui/tools/catalog.mjs (T470 §3)
fields_seed.WATCH = "fw.last"  # «Telegram оброблено» says «є нове» on a message forwarded after it (student_facts.py)

# «Усе»: the answers and the points of every lab — a lab's state says little here till the site reads it off the answer line
LABS = ",".join(f"lab{n}.ok,lab{n}.points" for n in range(1, settings.labs + 1))
views_seed.ALL_COLS = f"fio,seen,bot,tg,{LABS},fields:"
views_seed.START_COLS = "fio,seen,last,bot,tg,polls:start"
views_seed.START_ABOUT = "Лійка реєстрації: хто зайшов на сайт і привʼязав бота."
# «Лаба N»: when the line came next to the student's deadline, the notebook file and what the rules give for it (T354);
# the platform's state column reads repositories — left out
VARIANT = "lab.vid,lab.ok,lab.tries,lab.checked,lab.due,lab.nb,lab.file,lab.work,lab.hint,lab.way,lab.stars,lab.points,lab.pnote"  # labCols.js
MARKS = "lab.asked,lab.ext,lab.met,lab.note,fields:lab,polls:lab"
views_seed.LAB_COLS |= {0: f"{VARIANT},{MARKS}"}
views_seed.DUE = False  # «Дедлайн N» judges by repositories: here it would call a student with every answer right late
views_seed.LAB_ABOUT |= {0: "Лаба: картка кожного студента, рядок відповідей і спроби, ноутбук і його файл, "
                                  "підказка за правилами, захист і зірочки, бали; подовження й відповіді опитувань."}

# the folder «Кінець семестру» (T455, T484): per lab what came, how and how late, the recording, the defence; the labs at a
# glance; what was forwarded in Telegram and is still neither a hand-in nor set aside; who is lost — the last two from the
# site's bricks (table_bricks.py): a brick changed changes them too
END = "Кінець семестру"
HANDINS = ",".join(f"lab{n}.ok,lab{n}.via,lab{n}.late_days,lab{n}.video,lab{n}.defended,lab{n}.points" for n in range(1, settings.labs + 1))


def view(slug: str, title: str, emoji: str, about: str, query: dict, pinned: bool = True) -> dict:
    return {"slug": slug, "title": title, "emoji": emoji, "folder": END, "about": about, "query": query, "pinned": pinned}


def views(labs: list[int]) -> list[dict]:
    return [view("ods-handins", "ODS: здачі й відео", "🎬",
                 "Кінець семестру: хто загубився, шлях захисту, переслане з Telegram; по кожній лабі — відповіді, як здано, "
                 "на скільки днів пізніше, запис, прийнятий захист і бали.",
                 {"cols": f"lost,way,fw.n,fw.last,fw.open,{HANDINS},{fields_seed.COLS}", "group": "group"}),
            view("labs-look", "Огляд лаб", "🔭",  # T470 §4
                 "Кожна лаба однією клітинкою: бали, дата здачі й запізнення, захист; поруч шлях захисту й нотатка.",
                 {"cols": ",".join([*(f"lab{n}.look" for n in labs), "way", "f.note"]), "group": "group"}),
            view("fw-open", "Переслане: не розібрано", "📬",
                 "Хто переслав у Telegram файл, посилання чи рядок відповідей, а здачею лаби це ще не стало й не відкладено: "
                 "найсвіжіше вгорі; розібрав у «Вхідних» — рядок пішов.",
                 {"cols": "b:contacts", "w": "b:fw-open=1", "group": "-", "sort": "b:last-forward"}),
            view("lost", "Загублені", "🧭",
                 "Не заходив на сайт, або без бота й жодної здачі, або нічого нового понад 21 день: причина — у підказці, "
                 "поруч те, чим до студента дістатись.",
                 {"cols": "lost,seen,last,tg,bot,email,card,line,way,f.note", "w": "b:lost=1", "group": "b:by-group", "sort": "b:last-visit"},
                 pinned=False)]


views_seed.SITE.append(views)
