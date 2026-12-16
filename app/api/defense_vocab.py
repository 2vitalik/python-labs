"""The words of defenses and remarks (T327 §4, T328 §2–4): the one place the API, the pages and a model take them from.
A word once given stays: what is saved is never renumbered nor dropped, a new one comes with the version it came in (T449)."""
SCALE = 2  # the version of the desk: goes up with every new field, step or wording
VERSIONS = {1: "2026-11-17", 2: "2026-12-16"}
NEW_DAYS = 14  # that long after its version a new word is marked «нове»
SINCE = {  # what came after version 1, by the field or by the field and its value
    "facts.finds": 2, "facts.basics": 2, "facts.match": 2, "answers.mostly": 2, "answers.hardly": 2,
    "rates.ai": 2, "rates.all.5": 2, "between": 2,  # the half was there in version 1 as a dot no one noticed
    "marks.tired": 2, "marks.more": 2, "phrases": 2, "asks": 2, "grade": 2,
}

KINDS = {"online": "онлайн", "live": "очно", "video": "за відео"}
RESULTS = {"passed": ("✅", "зараховано"), "cond": ("🟡", "з умовою"), "again": ("🔁", "повторити")}
ANSWERS = {"yes": "так", "mostly": "скоріше так", "partly": "частково", "hardly": "скоріше ні", "no": "ні"}  # a fact left alone — «не перевіряв»
BETWEEN = ("mostly", "hardly")  # the answers that stand between two others
FACTS = {
    "own": "Код свій — сумнівів нема",
    "explains": "Пояснив місце, на яке я показав",
    "changes": "Змінив код на ходу на моє прохання",
    "runs": "Гра запустилась і не падала",
    "ready": "Прийшов підготовлений: знав, що показувати",
    "ai": "Код від ШІ пояснює як свій",
    "finds": "Швидко знаходить потрібне місце в коді",
    "basics": "Знає основи: функції, списки, класи",
    "match": "Зроблено те, що описано на сайті",
}
# steps in words of what is seen, counted from 1; a half between two steps is «між ними»
RATES = {
    "grasp": ("Розуміння коду", [("не свій", "не пояснює власний код"), ("поверхнево", "каже, що робить рядок, але не чому"),
                                 ("впевнено", "пояснює будь-яке місце"), ("глибоко", "каже, чому саме так і що буде, якщо інакше")]),
    "game": ("Гра", [("сира", "падає або основне не працює"), ("працює", "мінімум є"),
                     ("добротна", "цілісна, без видимих багів"), ("вражає", "хочеться грати й показати іншим")]),
    "code": ("Код", [("хаос", "важко знайти, де що"), ("читається", "є системні проблеми"),
                     ("охайний", "дрібні зауваження"), ("зразковий", "можна показувати як приклад")]),
    "talk": ("Захист", [("тягнув", "кожне слово довелось витягати"), ("відповідав", "на питання — так, сам не вів"),
                        ("вів сам", "показав і розповів без підказок"), ("блискуче", "структуровано, з власними висновками")]),
    "ai": ("Частка ШІ", [("усе", "сам майже нічого не писав"), ("більшість", "писав ШІ, студент правив"),
                         ("частина", "ШІ допоміг з окремими шматками"), ("майже нема", "писав сам, ШІ — хіба що спитати")]),
    "all": ("Загалом", [("😖", "не сподобалось"), ("😐", "так собі"), ("🙂", "сподобалось"), ("🤩", "дуже"),
                        ("🏆", "«6 з 5»: краще за всіх досі")]),
}
MARKS = {"star": ("⭐", "еталон"), "idea": ("💡", "своя ідея"), "again": ("🔁", "потрібен повторний"),
         "slow": ("🐢", "затягнуто"), "nerves": ("😰", "хвилювався"), "tech": ("📡", "технічні проблеми"),
         "more": ("⏭", "не все встигли"), "tired": ("😴", "я втомився", "враження цього захисту неточні")}
# own words that turn into buttons (T449): what the teacher wrote once is offered at the next defenses; these are the first
TONES = {"good": ("👍", "сильне"), "bad": ("👎", "слабке"), "memo": ("📌", "запамʼятати")}
PHRASES = {
    "good": ["пояснює своїми словами", "вільно орієнтується в проєкті", "сам знає, чого бракує", "зробив більше, ніж треба"],
    "bad": ["плутається в класах", "не памʼятає, що робить цей шматок", "довго шукає в коді", "описано більше, ніж зроблено"],
    "memo": ["обіцяв доробити", "хоче вищу оцінку", "цікавиться темою", "поспішав"],
}
PHRASE = 80  # characters
ASKS = ["Що буде, якщо прибрати цей рядок?", "Покажи, де зʼявляється ворог", "Навіщо тут клас?", "Що повертає ця функція?",
        "Як додати ще один рівень?", "Чим список відрізняється від словника?"]
ASK, ASK_NOTE = 200, 300  # characters of a question and of the words beside its answer
# the grade after a defense (T441): whole points; one that may go up asks the student what they want
GRADES = (0, 100)
GRADE_NOTE = 500  # characters of the line to the student
WISHES = {"take": "мене влаштовує", "raise": "покращуватиму"}

TAGS = {
    "naming": ("Імена", "змінні, функції, класи названі незрозуміло чи не за змістом"),
    "style": ("Стиль", "PEP 8, форматування, імпорти, коментарі, мертвий код"),
    "dup": ("Дублювання", "копіпаст, однакові шматки"),
    "size": ("Розмір", "завеликі функції, класи, файли; глибока вкладеність"),
    "structure": ("Структура", "поділ на модулі й класи, відповідальності, логіка впереміш із виводом"),
    "oop": ("ООП", "класи, наслідування, інкапсуляція, зайві чи відсутні обʼєкти"),
    "data": ("Дані", "структури даних, магічні числа й рядки, константи, глобальні змінні"),
    "logic": ("Логіка", "зайві умови, складні вирази, можна простіше"),
    "bug": ("Баг", "працює не так, падає, крайні випадки"),
    "errors": ("Помилки", "винятки, перевірка вводу, робота з файлами"),
    "game": ("Гра", "геймплей, інтерфейс, що бачить гравець"),
    "repo": ("Репозиторій", "коміти, зайві файли, структура тек, README"),
    "learn": ("Розібратись", "вивчити й пояснити наступного разу"),
    "other": ("Інше", "не лягло нікуди"),
}
MAX_TAGS = 2
REMARK_KINDS = {
    "debt": ("🔴", "борг", "мало бути зроблено: блокує «зараховано», без монеток"),
    "better": ("🟡", "покращення", "працює, але можна краще"),
    "quest": ("🟢", "виклик", "нове завдання понад принесене"),
    "tip": ("💬", "порада", "думка на майбутнє, відповідь не потрібна"),
}
PAID = ("better", "quest")  # the kinds a reward may stand on (T329 §2)
REPLIES = {"fixed": "виправив", "partly": "частково", "skipped": "не робив", "ask": "не згоден або є питання"}
LINKED = ("fixed", "partly")  # an answer that says «done» shows where
CHECKS = {"accepted": "прийнято", "returned": "повернуто"}
EFFORTS = [("wood", "дрібниця"), ("tin", "пів години"), ("bronze", "вечір"), ("silver", "кілька вечорів")]  # one coin of each


def steps(key: str, named: list) -> list[dict]:
    """A scale as its page draws it: the steps and, between every two, the half."""
    out = []
    for n, (text, hint) in enumerate(named, 1):
        if n > 1:
            out.append({"value": n - 0.5, "text": "", "hint": f"між «{named[n - 2][0]}» і «{text}»", "between": True,
                        "since": max(SINCE["between"], SINCE.get(f"rates.{key}", 1))})
        out.append({"value": n, "text": text, "hint": hint, "between": False, "since": SINCE.get(f"rates.{key}.{n}", SINCE.get(f"rates.{key}", 1))})
    return out


def vocab() -> dict:
    """The same words as lists the pages draw from; `since` — the version a word came in."""
    pair = lambda d: [{"key": k, "icon": v[0], "text": v[1], "hint": v[2] if len(v) > 2 else ""} for k, v in d.items()]  # noqa: E731
    word = lambda d: [{"key": k, "text": v} for k, v in d.items()]  # noqa: E731
    dated = lambda name, rows: [r | {"since": SINCE.get(f"{name}.{r['key']}", 1)} for r in rows]  # noqa: E731
    return {
        "scale": SCALE, "versions": VERSIONS, "new_days": NEW_DAYS, "since": {k: SINCE[k] for k in ("grade", "phrases", "asks")},
        "limits": {"phrase": PHRASE, "ask": ASK, "ask_note": ASK_NOTE, "grade_note": GRADE_NOTE},
        "kinds": word(KINDS), "results": pair(RESULTS), "facts": dated("facts", word(FACTS)), "marks": dated("marks", pair(MARKS)), "tones": pair(TONES),
        "answers": [{"value": k, "text": v, "between": k in BETWEEN, "since": SINCE.get(f"answers.{k}", 1)} for k, v in ANSWERS.items()],
        "rates": [{"key": k, "text": title, "since": SINCE.get(f"rates.{k}", 1), "steps": steps(k, named)} for k, (title, named) in RATES.items()],
        "tags": [{"key": k, "text": t, "hint": h} for k, (t, h) in TAGS.items()], "remark_kinds": pair(REMARK_KINDS), "paid": list(PAID),
        "replies": word(REPLIES), "linked": list(LINKED), "checks": word(CHECKS), "efforts": [{"coin": c, "text": t} for c, t in EFFORTS],
        "grades": list(GRADES), "wishes": word(WISHES),
    }
