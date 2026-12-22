"""The site's own bricks of views (T474): the ready pieces a look of /table is put together from — columns, filters,
groupings, orders — taken apart from the site's views. Only where the shelf starts: the teacher renames, changes and
archives them afterwards. A lab's columns are said for «this lab» — the view picks the lab."""
from core import bricks_seed
from core.views_seed import course_labs

LAB, WHO, DEF, CODE, TALK, DUE = "Лаба", "Студент", "Захист", "Гра й код", "Звʼязок", "Строки"


def each(col: str, join: str = ",") -> str:
    """One column of every lab, side by side."""
    return join.join(f"lab{n}.{col}" for n in course_labs())


def brick(kind: str, slug: str, title: str, section: str, about: str, part: dict) -> dict:
    return {"kind": kind, "slug": slug, "title": title, "section": section, "about": about, "part": part}


bricks_seed.SEEDS += [
    brick("cols", "lab-detail", "Лаба детально", LAB, "Одна лаба окремими колонками: стан, звіт агента, коміти до строку, подовження й твоє слово; лабу обираєш поруч",
          {"cols": "lab,lab.review,lab.required,lab.kind,lab.before,lab.last,lab.asked,lab.ext,lab.met,lab.note,polls:lab,fields:lab"}),
    brick("cols", "deadline", "Строк і вердикт", LAB, "Ця лаба: вклався чи ні й чому — випадок, запізнення, слова студента, на що глянути, строк і подовження",
          {"cols": "lab.answer,lab.case,lab.late,lab.says,lab.flags,lab.met,lab.note,lab.due,lab.asked,lab.ext"}),
    brick("cols", "labs-look", "Огляд лаб", LAB, "Усі лаби складеними клітинками — вердикт, останній коміт до строку, звіт агента — і оцінка після захисту",
          {"cols": f"{each('look')},grade"}),
    brick("cols", "registration", "Реєстрація", WHO, "Лійка старту: ПІБ, сайт, бот, Telegram, GitHub, клон у тебе, коміти й останній з них",
          {"cols": "reg,fio,seen,last,bot,tg,gh,repo,commits,lastc"}),
    brick("cols", "contacts", "Звʼязок", WHO, "Telegram і бот, останній візит і повідомлення, твої галочки «оброблено» й нотатка",
          {"cols": "tg,bot,last,msg.n,msg.last,f.tg-done,f.mail-done,f.note"}),
    brick("cols", "defense", "Захист", DEF, "Шлях захисту — факт чи намір, останній захист, запис у черзі, план у «Моїй грі» й оцінка",
          {"cols": "way,def.kind,def.at,def.n,queue,plan,grade"}),
    brick("cols", "game", "Гра", CODE, "Гра з «Моєї гри»: назва, повнота опису, сутності, вікна, правила й заявки на картки",
          {"cols": "gname,gfill,gents,gwins,grules,claims"}),
    brick("cols", "report-code", "Звіт і код", CODE, "Обсяг опису, репозиторій, рядки й час роботи над кодом, що з заявленого є в коді, ризик-група",
          {"cols": "rep.level,rep.text,gh,commits,code.size,code.span,code.scan,match,llm,risk"}),

    brick("filter", "not-defended", "Ще не захистився", DEF, "Завершеного захисту нема — ні онлайн, ні на парі, ні відео; хто збирається, видно в «Шляху»",
          {"f.def.kind": "none"}),
    brick("filter", "no-defense", "Без захисту й наміру", DEF, "Ні захисту, ні запису в черзі, ні плану — або в плані лише демка", {"f.way": "none"}),
    brick("filter", "to-grade", "Захист без оцінки", DEF, "Захист був — онлайн, на парі чи відео з посиланням, — а оцінки після нього ще нема",
          {"w": "def.kind=online,live,record;grade=-"}),
    brick("filter", "lost", "Загубився", TALK, "Захисту нема, і давно нічого нового: ні візиту, ні коміту, ні повідомлення; причина — у підказці", {"f.lost": "1"}),
    brick("filter", "tg-unread", "Telegram не оброблено", TALK, "Студент писав, а галочки «оброблено» нема або після неї є нове",
          {"w": "msg.n=+;f.tg-done=0|f.tg-done.new=1"}),
    brick("filter", "missed", "Не вклався в строк", DUE, "Ця лаба: вердикт «ні» — твоє слово, якщо воно є, важить більше", {"f.lab.answer": "no"}),
    brick("filter", "missed-any", "Не вклався хоч раз", DUE, "Хоч одна з лаб з вердиктом «ні»", {"w": each("answer=no", "|")}),
    brick("filter", "look-closer", "Глянути очима", DUE, "Ця лаба: вердикт пограничний, або слова студента, коміти й звіт агента розходяться",
          {"w": "lab.answer=ask|lab.flags=+"}),

    brick("group", "by-group", "За групою", "", "Академічні групи окремими блоками, як у журналі", {"group": "group"}),
    brick("group", "by-way", "За шляхом захисту", "", "Онлайн · наживо · записом · без захисту", {"group": "way"}),
    brick("group", "by-verdict", "За вердиктом лаби", "", "Ця лаба: так · ні · пограничні · чекає, а в кожному — за випадком", {"group": "lab.answer,lab.case"}),

    brick("sort", "by-grade", "За оцінкою", "", "Сума курсу тут — оцінка після захисту: найвища вгорі", {"sort": "-grade"}),
    brick("sort", "last-commit", "Останній коміт", "", "Хто комітив найпізніше, за всі лаби разом, — угорі", {"sort": "-lastc"}),
    brick("sort", "last-visit", "Останній візит", "", "Хто заходив на сайт найпізніше — угорі", {"sort": "-last"}),
    brick("sort", "last-message", "Останнє повідомлення", "", "Хто писав у Telegram найпізніше — угорі", {"sort": "-msg.last"}),
]
