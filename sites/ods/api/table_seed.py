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

# «ODS: здачі й відео» in the folder «Кінець семестру» (T455): per lab what came, how and how late, the recording, the defence
END = "Кінець семестру"
HANDINS = ",".join(f"lab{n}.ok,lab{n}.via,lab{n}.late_days,lab{n}.video,lab{n}.defended,lab{n}.points" for n in range(1, settings.labs + 1))
_seeds = views_seed.seeds


def seeds(labs: list[int]) -> list[dict]:
    return [*_seeds(labs), {"slug": "ods-handins", "title": "ODS: здачі й відео", "emoji": "🎬", "folder": END,
                            "about": "Кінець семестру: хто загубився, шлях захисту, переслане з Telegram; по кожній лабі — відповіді, "
                                     "як здано, на скільки днів пізніше, запис, прийнятий захист і бали.",
                            "query": {"cols": f"fio,lost,way,fw.n,fw.last,fw.open,{HANDINS},{fields_seed.COLS}", "group": "group"}},
            {"slug": "labs-look", "title": "Огляд лаб", "emoji": "🔭", "folder": END,  # T470 §4
             "about": "Кожна лаба однією клітинкою: бали, дата здачі й запізнення, захист; поруч шлях захисту й нотатка.",
             "query": {"cols": ",".join([*(f"lab{n}.look" for n in labs), "way", "f.note"]), "group": "group"}}]


views_seed.seeds = seeds  # ensure_seeds() and forget_seed() read it by name
