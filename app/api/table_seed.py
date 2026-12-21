"""The site's own views of /table (T315 §10): what each lab's deadline asks for — the columns of «Лаба N» when it is first made.
Deadline 1 — registered everywhere and a minimal lab; deadline 2 — the lab's minimum and the game described on the site;
from lab 3 on — the game's table filled, and a demo video for labs 3 and 4 (T318). The teacher edits the views afterwards:
this is only where they start."""
from pathlib import Path

from core import fields_seed, table_catalog, views_seed

import table_bricks  # noqa: F401 — the site's bricks of views (T474)
from check_row import VIEW as CHECKS  # «Перевірки» (T456)

table_catalog.FILE = Path(__file__).with_name("table_cols.json")  # node core/ui/tools/catalog.mjs (T470 §3)
fields_seed.WATCH = "msg.last"  # «Telegram оброблено» says «є нове» on a message after it (facts.py)

MARKS = "lab.before,lab.last,lab.asked,lab.ext,lab.met,lab.note,fields:lab,polls:lab"
GAME = "gname,gfill,gents,gwins,grules"
views_seed.LAB_COLS |= {
    1: f"reg,seen,bot,gh,repo,lab,lab.review,lab.required,lab.kind,{MARKS}",
    2: f"lab,lab.review,lab.required,lab.kind,gname,gfill,{MARKS}",
    3: f"lab,lab.review,lab.required,demo3,{GAME},claims,{MARKS}",
    4: f"lab,lab.review,lab.required,demo4,{GAME},claims,{MARKS}",
    0: f"lab,lab.review,lab.required,{GAME},claims,{MARKS}",
}
views_seed.LAB_ABOUT |= {
    1: "Дедлайн 1: зареєструватись усюди — сайт, бот, GitHub — і здати мінімальну версію лаби.",
    2: "Дедлайн 2: мінімум завдань лаби й гра на сайті, описана хоча б мінімально.",
    3: "Дедлайн 3: код з ООП, таблиця гри заповнена хоча б частково, демо-відео — обовʼязково.",
    4: "Дедлайн 4: код, заповнена таблиця гри, демо-відео.",
    0: "Дедлайн лаби: код і заповнена таблиця гри.",
}

# «Кінець семестру» (T459): how each student defended or means to, who is lost, what they wrote — the columns of facts.py
FACTS = {"slug": "defense-talk", "title": "Захист і звʼязок", "emoji": "🛡", "folder": "Кінець семестру",
         "about": "Хто захищався онлайн, на парі чи записом, хто лише збирається, хто ніяк і хто загубився; що писав у Telegram.",
         "query": {"cols": f"way,def.kind,def.at,def.n,queue,plan,grade,msg.n,msg.first,msg.last,msg.gap,lost,last,bot,tg,{fields_seed.COLS}",
                   "group": "way"}}


def look(labs: list[int]) -> dict:
    """«Огляд лаб» (T470 §4): every lab in one cell — the verdict, the last commit, the agent's report, the repository."""
    return {"slug": "labs-look", "title": "Огляд лаб", "emoji": "🔭", "folder": "Кінець семестру",
            "about": "Кожна лаба однією клітинкою: вклався чи ні, останній коміт до строку, звіт агента; поруч оцінка, шлях захисту й нотатка.",
            "query": {"cols": ",".join([*(f"lab{n}.look" for n in labs), "grade", "way", "f.note"]), "group": "group"}}


_core_seeds = views_seed.seeds
views_seed.seeds = lambda labs: [*_core_seeds(labs), FACTS, look(labs), CHECKS]  # the core keeps no list of a site's extra views: one on top of its own
