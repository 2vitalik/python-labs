"""The site's views of the folder «Кінець семестру» (T459, T484): who defended and how, whose defense waits for a grade, who
has not defended, who is lost, who owes a lab, whose messages wait — what the teacher asks the table in the last weeks.
The newer ones are put together from the site's bricks (table_bricks.py): a brick changed changes them too. Only where
they start: the teacher edits the views afterwards. On the tabs — the four of every day; the rest wait in the library.
`polls:status` — the latest status polls (tag `status`), `est` — where the coins lead (T513)."""
from core import fields_seed

from check_row import VIEW as CHECKS  # «Перевірки» (T456)

END = "Кінець семестру"
LAST = 4  # the latest lab with a deadline: «Не вклався в строк» opens on it, the teacher picks another next to the view


def view(slug: str, title: str, emoji: str, about: str, query: dict, pinned: bool = True) -> dict:
    return {"slug": slug, "title": title, "emoji": emoji, "folder": END, "about": about, "query": query, "pinned": pinned}


def views(labs: list[int]) -> list[dict]:
    look = ",".join([*(f"lab{n}.look" for n in labs), "grade", "est", "way", "polls:status", "f.note"])
    return [
        view("defense-talk", "Захист і звʼязок", "🛡",
             "Хто захищався онлайн, на парі чи записом, хто лише збирається, хто ніяк і хто загубився; що писав у Telegram.",
             {"cols": f"polls:status,way,def.kind,def.at,def.n,queue,plan,grade,est,msg.n,msg.last,lost,last,bot,tg,{fields_seed.COLS}",
              "group": "def.kind", "sort": "way"}),  # held online · by a recording · not yet, and there by what they mean to do
        view("to-grade", "Оцінити після захисту", "🎖",
             "Захист уже був — онлайн, на парі чи відео з посиланням, — а оцінки ще нема: черга на перегляд, найдавніші вгорі.",
             {"cols": "polls:status,def.at,def.n,plan,est,defense1,defense2,gname,gfill,claims,waiting,f.video-where,f.note",
              "w": "b:to-grade=1", "group": "def.kind", "sort": "def.at"}),
        view("not-defended", "Без захисту", "🚫",
             "Завершеного захисту нема: групами — хто збирається онлайн, хто записом, хто ніяк; поруч останній візит, коміт і повідомлення.",
             {"cols": "polls:status,way,plan,queue,est,lost,last,lastc,msg.last,tg,bot,f.note", "w": "b:not-defended=1",
              "group": "b:by-way", "sort": "b:last-visit"}),
        view("labs-look", "Огляд лаб", "🔭",
             "Кожна лаба однією клітинкою: вклався чи ні, останній коміт до строку, звіт агента; поруч оцінка, шлях захисту й нотатка.",
             {"cols": look, "group": "group"}),
        view("tg-queue", "Telegram: черга обробки", "📬",
             "Хто писав у Telegram, а галочки «оброблено» нема або після неї є нове: найсвіжіші вгорі; поставив галочку — рядок пішов.",
             {"cols": "b:contacts,polls:status,est", "w": "b:tg-unread=1", "group": "-", "sort": "b:last-message"}, pinned=False),
        view("lost", "Загублені", "🧭",
             "Захисту нема, і давно нічого нового — ні візиту, ні коміту, ні повідомлення; причина — у підказці, поруч те, чим до студента дістатись.",
             {"cols": "lost,polls:status,reg,last,lastc,msg.last,tg,bot,email,gh,est,f.note", "w": "b:lost=1", "group": "b:by-group",
              "sort": "b:last-visit"}, pinned=False),
        view("debts", "Борги", "🧾", "Хоч одна лаба з вердиктом «ні»: усі лаби клітинками, оцінка, шлях захисту й чи не загубився.",
             {"cols": "b:labs-look,est,way,polls:status,lost,f.note", "w": "b:missed-any=1", "group": "b:by-group"}, pinned=False),
        view("missed", "Не вклався в строк", "⏰",
             "Одна лаба: у кого вердикт «ні» й чому — випадок, запізнення, слова студента, строк і подовження; лабу обираєш поруч.",
             {"lab": str(LAST), "cols": "b:deadline,lab.before,lab.last,polls:status,est", "w": "b:missed=1", "group": "lab.case"}, pinned=False),
        CHECKS,
    ]
