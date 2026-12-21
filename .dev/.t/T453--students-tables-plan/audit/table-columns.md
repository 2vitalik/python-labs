# Колонки «Зводу» — обидва сайти

Згенеровано з коду (`core/ui/tableCols.js`, `app/vue/src/site.js`, `sites/ods/vue/src/labCols.js`) і дев-баз (еталони). Колонки лаб — один рядок на «цю лабу» (`lab.x` = `labN.x` × 5 лаб). «Еталонів» — у скількох видах-еталонах дев-бази колонка стоїть (родини `polls:`/`fields:` — окремо).

## python (`python_labs`, еталонів: 12)

| сайт | ключ | назва в UI | тип | звідки значення | редагована | еталонів |
|:--|:--|:--|:--|:--|:--|--:|
| python | `reg` | Реєстрація: сайт, бот[, GitHub] | enum | User (профіль) | ні | 7 |
| python | `group` | Група | text | User (профіль) | ні | 0 |
| python | `fio` | ПІБ заповнено | bool | User (профіль) | ні | 2 |
| python | `email` | Пошта | text | User (профіль) | ні | 0 |
| python | `seen` | Заходив на сайт | bool | User (профіль) | ні | 3 |
| python | `last` | Останній візит | date | User (профіль) | ні | 1 |
| python | `bot` | Бот привʼязаний | bool | User (профіль) | ні | 3 |
| python | `tg` | Нік у Telegram | text | User (профіль) | ні | 7 |
| python | `att` | Був на парах | number | attendance_read.summary | ні | 0 |
| python | `attlast` | Остання пара, де був | date | attendance_read.summary | ні | 0 |
| python | `graces` | Поблажок використано | number | LabMark (мітка лаби) | ні | 0 |
| python | `gh` | Посилання на GitHub | link | User (профіль) | ні | 3 |
| python | `repo` | Репозиторій на диску викладача | enum | Repo на диску (bin/repos) | ні | 3 |
| python | `commits` | Комітів усього | number | Repo на диску (bin/repos) | ні | 2 |
| python | `firstc` | Перший коміт | date | Repo на диску (bin/repos) | ні | 0 |
| python | `lastc` | Останній коміт | date | Repo на диску (bin/repos) | ні | 1 |
| python | `lab` | Лаба N: стан | lab | labs.Index.cells: факти репо + огляд агента + LabMark | клік → LabEdit | 6 |
| python | `lab.due` | Лаба N: дедлайн студента | date | labs.Index.cells: факти репо + огляд агента | ні | 5 |
| python | `lab.answer` | Лаба N: вклався в дедлайн | enum | due_case.fill (вердикт T340) | ні | 5 |
| python | `lab.case` | Лаба N: випадок | enum | due_case.fill (вердикт T340) | ні | 5 |
| python | `lab.late` | Лаба N: запізнення, год | number | due_case.fill (вердикт T340) | ні | 5 |
| python | `lab.says` | Лаба N: каже сам (опитування) | enum | due_case.fill (вердикт T340) | ні | 5 |
| python | `lab.flags` | Лаба N: на що глянути | multi | due_case.fill (вердикт T340) | ні | 5 |
| python | `lab.before` | Лаба N: комітів до дедлайну | number | labs.Index.cells: факти репо + огляд агента | ні | 10 |
| python | `lab.after` | Лаба N: комітів після дедлайну | number | labs.Index.cells: факти репо + огляд агента | ні | 5 |
| python | `lab.last` | Лаба N: останній коміт до дедлайну | date | labs.Index.cells: факти репо + огляд агента | ні | 10 |
| python | `lab.review` | Лаба N: звіт агента | enum | labs.Index.cells: факти репо + огляд агента | ні | 10 |
| python | `lab.required` | Лаба N: обовʼязкових зроблено на зрізі | text | labs.Index.cells: факти репо + огляд агента | ні | 10 |
| python | `lab.kind` | Лаба N: що за код (звіт агента) | enum | labs.Index.cells: факти репо + огляд агента | ні | 2 |
| python | `lab.asked` | Лаба N: просив подовжити | bool | LabMark (мітка лаби) | так (mark) | 10 |
| python | `lab.asked_for` | Лаба N: на скільки просив | text | LabMark (мітка лаби) | так (mark) | 0 |
| python | `lab.ext` | Лаба N: подовження | enum | LabMark (мітка лаби) | ні | 10 |
| python | `lab.met` | Лаба N: слово викладача | enum | LabMark (мітка лаби) | так (mark) | 10 |
| python | `lab.note` | Лаба N: нотатка | text | LabMark (мітка лаби) | так (mark) | 10 |
| python | `gname` | Назва гри | text | row.game (EXTRAS python) | ні | 4 |
| python | `gfill` | Опис гри: що заповнено | enum | row.game (EXTRAS python) | ні | 4 |
| python | `gents` | Сутностей | number | row.game (EXTRAS python) | ні | 3 |
| python | `gwins` | Вікон | number | row.game (EXTRAS python) | ні | 3 |
| python | `grules` | Правил | number | row.game (EXTRAS python) | ні | 3 |
| python | `glevels` | Рівнів | number | row.game (EXTRAS python) | ні | 0 |
| python | `demo3` | Демо до лаби 3 | enum | row.game (EXTRAS python) | ні (відео/оцінка — на інших сторінках) | 1 |
| python | `demo4` | Демо до лаби 4 | enum | row.game (EXTRAS python) | ні (відео/оцінка — на інших сторінках) | 1 |
| python | `defense1` | Асинхронний захист 1 | enum | row.game (EXTRAS python) | ні (відео/оцінка — на інших сторінках) | 0 |
| python | `defense2` | Асинхронний захист 2 | enum | row.game (EXTRAS python) | ні (відео/оцінка — на інших сторінках) | 0 |
| python | `claims` | Заявок у «Моїй грі» | number | row.game (EXTRAS python) | ні | 3 |
| python | `waiting` | Заявок чекають вердикту | number | row.game (EXTRAS python) | ні | 0 |
| python | `coins` | Монетки за заявками | text | row.game (EXTRAS python) | ні | 0 |
| python | `wood` | Заявлено, у ☘️ | number | row.game (EXTRAS python) | ні | 0 |
| python | `wood_ok` | Зараховано, у ☘️ | number | row.game (EXTRAS python) | ні | 0 |
| python | `grade` | Оцінка після захисту | number | row.grade (T441) | ні (відео/оцінка — на інших сторінках) | 0 |
| python | `game` | 🎮 гра (фасет /students) | bool | site.students.facets | ні | 0 |
| python | `poll.<id>` | назва опитування (по одній на кожне надіслане) | poll | Poll/votes | ні | 0 |
| python | `poll.<id>.doubt` | «…: відповідь розходиться з фактами сайту» | bool | Poll/votes × факти профілю | ні | 0 |
| python | `f.<key>[.lab]` | свої колонки викладача (bool/select/multi/number/text/date; на студента або × 5 лаб) | за типом | FieldValue | так (field) | 0 |

Родини в еталонах: {'fields:': 1, 'polls:start': 1, 'polls:lab': 5, 'fields:lab': 5}

## ods (`ods`, еталонів: 7)

| сайт | ключ | назва в UI | тип | звідки значення | редагована | еталонів |
|:--|:--|:--|:--|:--|:--|--:|
| ods | `reg` | Реєстрація: сайт, бот[, GitHub] | enum | User (профіль) | ні | 0 |
| ods | `group` | Група | text | User (профіль) | ні | 0 |
| ods | `fio` | ПІБ заповнено | bool | User (профіль) | ні | 2 |
| ods | `email` | Пошта | text | User (профіль) | ні | 0 |
| ods | `seen` | Заходив на сайт | bool | User (профіль) | ні | 2 |
| ods | `last` | Останній візит | date | User (профіль) | ні | 1 |
| ods | `bot` | Бот привʼязаний | bool | User (профіль) | ні | 2 |
| ods | `tg` | Нік у Telegram | text | User (профіль) | ні | 2 |
| ods | `att` | Був на парах | number | attendance_read.summary | ні | 0 |
| ods | `attlast` | Остання пара, де був | date | attendance_read.summary | ні | 0 |
| ods | `graces` | Поблажок використано | number | LabMark (мітка лаби) | ні | 0 |
| ods | `lab` | Лаба N: стан | lab | labs.Index.cells: факти репо + огляд агента + LabMark ⚠ у ods порожньо/хибно (нема repos/reviews) | клік → LabEdit | 0 |
| ods | `lab.due` | Лаба N: дедлайн студента | date | labs.Index.cells: факти репо + огляд агента | ні | 5 |
| ods | `lab.answer` | Лаба N: вклався в дедлайн | enum | due_case.fill (вердикт T340) ⚠ у ods порожньо/хибно (нема repos/reviews) | ні | 0 |
| ods | `lab.case` | Лаба N: випадок | enum | due_case.fill (вердикт T340) ⚠ у ods порожньо/хибно (нема repos/reviews) | ні | 0 |
| ods | `lab.late` | Лаба N: запізнення, год | number | due_case.fill (вердикт T340) ⚠ у ods порожньо/хибно (нема repos/reviews) | ні | 0 |
| ods | `lab.says` | Лаба N: каже сам (опитування) | enum | due_case.fill (вердикт T340) ⚠ у ods порожньо/хибно (нема repos/reviews) | ні | 0 |
| ods | `lab.flags` | Лаба N: на що глянути | multi | due_case.fill (вердикт T340) ⚠ у ods порожньо/хибно (нема repos/reviews) | ні | 0 |
| ods | `lab.review` | Лаба N: звіт агента | enum | labs.Index.cells: факти репо + огляд агента ⚠ у ods порожньо/хибно (нема repos/reviews) | ні | 0 |
| ods | `lab.required` | Лаба N: обовʼязкових зроблено на зрізі | text | labs.Index.cells: факти репо + огляд агента ⚠ у ods порожньо/хибно (нема repos/reviews) | ні | 0 |
| ods | `lab.kind` | Лаба N: що за код (звіт агента) | enum | labs.Index.cells: факти репо + огляд агента ⚠ у ods порожньо/хибно (нема repos/reviews) | ні | 0 |
| ods | `lab.asked` | Лаба N: просив подовжити | bool | LabMark (мітка лаби) | так (mark) | 5 |
| ods | `lab.asked_for` | Лаба N: на скільки просив | text | LabMark (мітка лаби) | так (mark) | 0 |
| ods | `lab.ext` | Лаба N: подовження | enum | LabMark (мітка лаби) | ні | 5 |
| ods | `lab.met` | Лаба N: слово викладача | enum | LabMark (мітка лаби) | так (mark) | 5 |
| ods | `lab.note` | Лаба N: нотатка | text | LabMark (мітка лаби) | так (mark) | 5 |
| ods | `lab.vid` | Лаба N: варіант | text | row.variants (ods) | ні (на /labs/N/results) | 5 |
| ods | `lab.ok` | Лаба N: відповіді | enum | row.variants (ods) | ні (на /labs/N/results) | 6 |
| ods | `lab.tries` | Лаба N: спроб | number | row.variants (ods) | ні (на /labs/N/results) | 5 |
| ods | `lab.checked` | Лаба N: здано | date | row.variants (ods) | ні (на /labs/N/results) | 5 |
| ods | `lab.nb` | Лаба N: ноутбук | link | row.variants (ods) | ні (на /labs/N/results) | 5 |
| ods | `lab.file` | Лаба N: файл | date | row.variants (ods) | ні (на /labs/N/results) | 5 |
| ods | `lab.work` | Лаба N: рівень роботи | number | row.variants (ods) | ні (на /labs/N/results) | 5 |
| ods | `lab.hint` | Лаба N: підказка | number | row.variants (ods) | ні (на /labs/N/results) | 5 |
| ods | `lab.way` | Лаба N: захист | enum | row.variants (ods) | ні (на /labs/N/results) | 5 |
| ods | `lab.stars` | Лаба N: зірочок | number | row.variants (ods) | ні (на /labs/N/results) | 5 |
| ods | `lab.points` | Лаба N: бали | number | row.variants (ods) | ні (на /labs/N/results) | 6 |
| ods | `lab.pnote` | Лаба N: нотатка до балів | text | row.variants (ods) | ні (на /labs/N/results) | 5 |
| ods | `card` | 🎴 картка (фасет) | bool | site.students.facets | ні | 0 |
| ods | `line` | 📨 рядок (фасет) | bool | site.students.facets | ні | 0 |
| ods | `poll.<id>` | назва опитування (по одній на кожне надіслане) | poll | Poll/votes | ні | 0 |
| ods | `poll.<id>.doubt` | «…: відповідь розходиться з фактами сайту» | bool | Poll/votes × факти профілю | ні | 0 |
| ods | `f.<key>[.lab]` | свої колонки викладача (bool/select/multi/number/text/date; на студента або × 5 лаб) | за типом | FieldValue | так (field) | 0 |

Родини в еталонах: {'fields:': 1, 'polls:start': 1, 'polls:lab': 5, 'fields:lab': 5}

