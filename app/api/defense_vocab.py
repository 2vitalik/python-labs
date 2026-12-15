"""The words of defenses and remarks (T327 §4, T328 §2–4): the one place the API, the pages and a model take them from."""
SCALE = 1  # goes up when a step is reworded: an impression is read by the words it was given with

KINDS = {"online": "онлайн", "live": "очно", "video": "за відео"}
RESULTS = {"passed": ("✅", "зараховано"), "cond": ("🟡", "з умовою"), "again": ("🔁", "повторити")}
ANSWERS = {"yes": "так", "partly": "частково", "no": "ні"}  # a fact left alone — «не перевіряв»
FACTS = {
    "own": "Код свій — сумнівів нема",
    "explains": "Пояснив місце, на яке я показав",
    "changes": "Змінив код на ходу на моє прохання",
    "runs": "Гра запустилась і не падала",
    "ready": "Прийшов підготовлений: знав, що показувати",
    "ai": "Код від ШІ пояснює як свій",
}
# four steps each, in words of what is seen; a half between two steps is «між ними»
RATES = {
    "grasp": ("Розуміння коду", [("не свій", "не пояснює власний код"), ("поверхнево", "каже, що робить рядок, але не чому"),
                                 ("впевнено", "пояснює будь-яке місце"), ("глибоко", "каже, чому саме так і що буде, якщо інакше")]),
    "game": ("Гра", [("сира", "падає або основне не працює"), ("працює", "мінімум є"),
                     ("добротна", "цілісна, без видимих багів"), ("вражає", "хочеться грати й показати іншим")]),
    "code": ("Код", [("хаос", "важко знайти, де що"), ("читається", "є системні проблеми"),
                     ("охайний", "дрібні зауваження"), ("зразковий", "можна показувати як приклад")]),
    "talk": ("Захист", [("тягнув", "кожне слово довелось витягати"), ("відповідав", "на питання — так, сам не вів"),
                        ("вів сам", "показав і розповів без підказок"), ("блискуче", "структуровано, з власними висновками")]),
    "all": ("Загалом", [("😖", "не сподобалось"), ("😐", "так собі"), ("🙂", "сподобалось"), ("🤩", "дуже")]),
}
MARKS = {"star": ("⭐", "еталон"), "idea": ("💡", "своя ідея"), "again": ("🔁", "потрібен повторний"),
         "slow": ("🐢", "затягнуто"), "nerves": ("😰", "хвилювався"), "tech": ("📡", "технічні проблеми")}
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


def vocab() -> dict:
    """The same words as lists the pages draw from."""
    pair = lambda d: [{"key": k, "icon": v[0], "text": v[1], "hint": v[2] if len(v) > 2 else ""} for k, v in d.items()]  # noqa: E731
    word = lambda d: [{"key": k, "text": v} for k, v in d.items()]  # noqa: E731
    return {
        "scale": SCALE, "kinds": word(KINDS), "results": pair(RESULTS), "answers": word(ANSWERS), "facts": word(FACTS), "marks": pair(MARKS),
        "rates": [{"key": k, "text": title, "steps": [{"text": t, "hint": h} for t, h in steps]} for k, (title, steps) in RATES.items()],
        "tags": [{"key": k, "text": t, "hint": h} for k, (t, h) in TAGS.items()], "remark_kinds": pair(REMARK_KINDS), "paid": list(PAID),
        "replies": word(REPLIES), "linked": list(LINKED), "checks": word(CHECKS), "efforts": [{"coin": c, "text": t} for c, t in EFFORTS],
        "grades": list(GRADES), "wishes": word(WISHES),
    }
