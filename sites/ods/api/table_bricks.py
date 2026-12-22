"""The site's own bricks of views (T474): the ready pieces a look of /table is put together from — columns, filters,
groupings, orders — taken apart from the site's views. No repositories and no agent's reports here: a lab's deadline is
read off «Вчасно» and «Запізнення». Only where the shelf starts: the teacher renames, changes and archives them afterwards.
A lab's columns are said for «this lab» — the view picks the lab."""
from core import bricks_seed
from core.views_seed import course_labs

LAB, ALL, WHO, DEF, TALK, DUE, MARK = "Лаба", "Усі лаби", "Студент", "Захист", "Звʼязок", "Строки", "Бали"


def each(cols: str, join: str = ",") -> str:
    """The columns of every lab, side by side: `ok,points` → lab1.ok,lab1.points,lab2.ok…"""
    return join.join(f"lab{n}.{c}" for n in course_labs() for c in cols.split(","))


def brick(kind: str, slug: str, title: str, section: str, about: str, part: dict) -> dict:
    return {"kind": kind, "slug": slug, "title": title, "section": section, "about": about, "part": part}


bricks_seed.SEEDS += [
    brick("cols", "lab-detail", "Лаба детально", LAB,
          "Одна лаба окремими колонками: картка, відповіді й спроби, ноутбук, рівень і підказка, захист, зірочки й бали; лабу обираєш поруч",
          {"cols": "lab.vid,lab.ok,lab.tries,lab.checked,lab.nb,lab.file,lab.work,lab.hint,lab.way,lab.stars,lab.points,lab.pnote,polls:lab,fields:lab"}),
    brick("cols", "deadline", "Строк лаби", LAB, "Ця лаба: діючий строк, вчасно чи ні й на скільки днів, як здано, подовження й твоє слово",
          {"cols": "lab.due,lab.timely,lab.late_days,lab.via,lab.asked,lab.ext,lab.met,lab.note"}),
    brick("cols", "labs-look", "Огляд лаб", ALL, "Усі лаби однією клітинкою кожна: бали (без них — правильні відповіді), дата здачі, запізнення, захист",
          {"cols": each("look")}),
    brick("cols", "answers-points", "Відповіді й бали", ALL, "По кожній лабі: чи правильні відповіді й скільки балів", {"cols": each("ok,points")}),
    brick("cols", "handins", "Здачі й відео", ALL, "По кожній лабі: як здано, на скільки днів пізніше, запис і прийнятий захист",
          {"cols": each("via,late_days,video,defended")}),
    brick("cols", "registration", "Реєстрація", WHO, "Лійка старту: ПІБ, сайт, бот, Telegram, картка й рядок відповідей хоч однієї лаби",
          {"cols": "reg,fio,seen,last,bot,tg,card,line"}),
    brick("cols", "contacts", "Звʼязок", WHO, "Telegram і бот, останній візит, переслане з чату й не розібране, твої галочки «оброблено» й нотатка",
          {"cols": "tg,bot,last,fw.n,fw.last,fw.open,f.tg-done,f.mail-done,f.note"}),

    brick("filter", "no-defense", "Без захисту", DEF, "Ні прийнятого захисту, ні наміру — або намір «без захисту»", {"f.way": "none,-"}),
    brick("filter", "lost", "Загубився", TALK, "Не заходив на сайт, або без бота й жодної здачі, або нічого нового понад 21 день; причина — у підказці",
          {"f.lost": "1"}),
    brick("filter", "tg-unread", "Telegram не оброблено", TALK, "Є переслане з Telegram, а галочки «оброблено» нема або після неї переслано нове",
          {"w": "fw.n=+;f.tg-done=0|f.tg-done.new=1"}),
    brick("filter", "fw-open", "Не розібрано переслане", TALK, "Переслані файли, посилання й рядки відповідей, що ще не стали здачею лаби й не відкладені", {"f.fw.open": "+"}),
    brick("filter", "late", "Не вклався в строк", DUE, "Ця лаба: здано після строку або строк минув, а не здано", {"f.lab.timely": "late,none"}),
    brick("filter", "debts-any", "Є борги", DUE, "Хоч одна лаба: строк минув, а рядка відповідей нема — серед тих, хто брав картку лаби",
          {"w": each("timely=none", "|")}),
    brick("filter", "to-grade", "Чекає балів", MARK, "Ця лаба: рядок відповідей є, а балів ще нема", {"w": "lab.ok=+;lab.points=-"}),

    brick("group", "by-group", "За групою", "", "Академічні групи окремими блоками, як у журналі", {"group": "group"}),
    brick("group", "by-way", "За шляхом захисту", "", "Онлайн · наживо · записом · без захисту · ще нічого", {"group": "way"}),
    brick("group", "by-timely", "За строком лаби", "", "Ця лаба: вчасно · із запізненням · не здано, строк минув", {"group": "lab.timely"}),

    brick("sort", "by-points", "За балами лаби", "", "Ця лаба: найбільше балів угорі; суми за всі лаби на сайті нема", {"sort": "-lab.points"}),
    brick("sort", "last-handin", "Остання здача", "", "Ця лаба: хто здав рядок відповідей найпізніше — угорі", {"sort": "-lab.checked"}),
    brick("sort", "last-visit", "Останній візит", "", "Хто заходив на сайт найпізніше — угорі", {"sort": "-last"}),
    brick("sort", "last-forward", "Останнє переслане", "", "Від кого переслано з Telegram найпізніше — угорі", {"sort": "-fw.last"}),
]
