# T401 · Заявки з коду — сайт сам знаходить теми лаб у репозиторії студента

Задум і педагогіка — [T402](../T402-P--code-claims-design.md) · доступ сервера до репозиторіїв — [T403](../T403-C--repo-access-server.md) · вибори — [T404](../T404-Q--code-claims-choices.md). Розвідка (поза git): `.dev/.drafts/T401/map.md` (мапа коду), `cards.tsv` (88 карток), `corpus.md` (84 репозиторії), `github-access.md`.

Цей файл — **контракт** між частинами. Хто що пише — у §6; чужих файлів і git не чіпати.

## 1. Потік

```
ноутбук: bin/repos scan ─ читає HEAD і зрізи дедлайнів ─ правила (ast) ─┐
                                                                        ▼
                    PUT /api/students/{nick}/scan  →  колекція scans (одна на студента)
                                                                        ▼
студент: «Моя гра» → «💻 Код» → панель «У твоєму коді»  ─ клік ─→  POST /api/my/scan/claims
                                                                        ▼
                              Claim { task, link → рядок на коміті, code: { sha, since, refs } }
```

Сервер репозиторіїв не клонує (T247); коли зʼявиться доступ (T403) — той самий `scan.run.scan()` піде на сервері по вебхуку `push`.

## 2. Правила (`app/api/scan/`, лише stdlib)

Швів не міняти: `types.py` (`Ref`, `Part`, `Finding`, `@rule`), `tree.py` (`Tree`, `File`, `ref()`), `run.py`, `rules/__init__.py`.

```python
from scan.tree import Tree, ref
from scan.types import Part, rule

@rule("lab1-loops")
def loops(tree: Tree) -> list[Part]:
    ...
    return [Part("for з range", refs), Part("while", …), Part("continue", …), Part("break", …), Part("else у циклу", …)]
```

- Правило повертає **всі частини, які називає картка**, у порядку картки, знайдені й ні. Що картка називає — її опис у `cards.tsv` і сторінка лаби `data/guide/labN.md`. Усі частини знайдено — `full`; частину — `part` (студент побачить «бракує: …»); жодної — `none`.
- Підпис частини — коротко, як прочитає студент, слова коду як є: «for-else», «власний клас помилки», «три тести». Частина з лічбою: `Part("три тести", refs, ok=len(tests) >= 3, got=f"{len(tests)} з 3")`.
- Доказ — `ref(file, node)`: один рядок; до трьох на частину, найясніший перший. Посилання на коміт, а не на рядок (git-картки): `Ref("", 0, 0, "<дата> · <повідомлення>", sha=<sha>)`.
- `tree.walk(ast.For, …)` обходить код гри; тести (`tests/`, `test_*.py`, `conftest.py`) — лише з `tests=True`.
- **Суворість: краще не знайти, ніж зарахувати хибно.** `full` має витримати погляд викладача. «Власне» (функція, клас, виняток, декоратор) — оголошене в репозиторії **і вжите** в коді гри. Відомі пастки з корпусу (`corpus.md`): метод кличе модульну функцію з тим самим імʼям — не рекурсія; `lambda`, що ловить лише `self`, — не замикання; `yield` під `@contextmanager` чи в залежності FastAPI — не «генератор» картки; функція «приймає й повертає внутрішню» без `@` — фабрика, не декоратор; реєстратор `@obj.method(…)` — декоратор.
- Картка, якої синтаксис не вирішує, — без правила, рядок у словнику модуля: `LLM = {"slug": "що має бути правдою в коді — одне речення для моделі"}`. Картка, якої в коді не видно зовсім (сервер на публічній адресі, exe), — `MANUAL = {"slug": "чому сайт цього не бачить — рядок студентові"}`. Правило є, але зміст сумнівний — правило + `DOUBT = {"slug": "що має підтвердити модель"}`. Кожна картка автора — рівно в одному з: правило (± `DOUBT`), `LLM`, `MANUAL`.
- Git-картки: `@rule(slug, how="git")`, читають `tree.git = {commits: [{sha, at, msg}], tags: [...], merges: n}`; без журналу `run` їх пропускає.
- Перевірка правила: (а) `app/api/tests/scan_<файл>.py` — простий скрипт без бази: зразки коду рядками в тимчасову теку, на кожне правило щонайменше один «так» і одна пастка «ні»; запуск `cd app/api && python3 tests/scan_<файл>.py`; (б) корпус — `cd app/api && python3 -m scan ../../data/repos/<група>/<нік> [slug…]` по всіх клонах: скільки `full / part / none` на картку; очима — щонайменше пʼять `full` на картку (чи всі, якщо менше) і три `part`. Записати в `.dev/.drafts/T401/rules-<файл>.md`; імена студентів — лише там.

## 3. Скан на сайті

`Scan` (`models/scan.py`): `user`, `repo`, `head {sha, at}`, `findings[]`, `stats`, `engine`, `by`, `made_at`. Знахідка = `Finding.api()` + два поля від збирача:

```json
{"task": "lab1-loops", "how": "ast", "state": "full", "note": "",
 "sha": "9f2c1e7…", "since": "2026-10-25T18:02:11+00:00",
 "parts": [{"label": "for з range", "ok": true, "got": "",
            "refs": [{"file": "game/field.py", "line": 41, "end": 41, "text": "for y in range(self.height):", "sha": ""}]},
           {"label": "else у циклу", "ok": true, "got": "", "refs": [{"file": "main.py", "line": 118, "end": 118, "text": "else:", "sha": ""}]}]}
```

- `sha` — коміт, на якому стоять рядки доказу: найновіший із прочитаних, де картка `full` (нема такого — `head`). Прибрав потім — заявка лишається: посилання веде на той коміт.
- `since` — дата найстарішого прочитаного коміту, де картка вже `full`: темп за дедлайнами рахує заявку з коду за нею, а не за днем кліку.

## 4. Хто що бачить — `CODE_CLAIMS` (`settings.code_claims`)

| значення | панель бачить | додати одним кліком |
|---|---|---|
| `off` | ніхто | — |
| `admin` (зараз) | викладач, і в грі студента | викладач |
| `map` | студенти | ні: до кожної картки — свій рядок ≥ 20 знаків |
| `defense` | студенти | хто захищався; решта — як у `map` |
| `all` | студенти | усі |

«Захищався» (`scan/gate.py: defended`) — відео у слоті `defense1` чи `defense2` з версією й не повернуте, або `Defense` студента з результатом `passed` / `cond`. Викладач — завжди одним кліком.

## 5. Маршрути (`routes/scans.py`)

- `PUT /api/students/{nick}/scan` — `editor_user`; тіло `{repo, head, findings, stats, engine}`; заміна цілком; знахідки на невідомі картки відкидаються, у відповіді `{kept, dropped}`.
- `GET /api/my/scan` (залежність `author`, як у `my_claims`; під `X-Game-Of` — гра студента) і `GET /api/students/{nick}/scan` (`editor_user`) — однакова відповідь:

```json
{"mode": "defense", "see": true, "quick": false, "why": "defense",
 "scan": {"repo": "https://github.com/…/…", "head": {"sha": "…", "at": "…"}, "made_at": "…", "stale": false, "stats": {"files": 4, "lines": 812, "broken": []}},
 "rows": [{"task": "lab1-loops", "title": "Цикли: for, while, break, for-else", "coin": "wood", "amount": 1, "lab": 1, "core": true,
           "state": "full", "how": "ast", "note": "", "since": "…", "sha": "…",
           "parts": [{"label": "for з range", "ok": true, "got": "", "refs": [{"file": "game/field.py", "line": 41, "text": "for y in …", "url": "https://github.com/…/blob/<sha>/game/field.py#L41"}]}],
           "claim": null, "claim_status": ""}],
 "blind": [{"task": "lab5-deploy", "title": "Сервер на публічній адресі", "coin": "bronze", "lab": 5, "why": "Сайт не бачить, чи сервер відповідає з інтернету.", "kind": "manual"}]}
```

  `see: false` — без `scan`, `rows`, `blind`. `rows` — активні картки, що мають правило, у порядку «лаба, порядок каталогу»; `lab` — з `parent` чи тегу `labN`, інакше 0; `claim` — id наявної заявки гри на цю картку. `blind` — картки зі словників `LLM` (`kind: "llm"`) і `MANUAL`, поки їх ніхто не прочитав. `why` — чому не одним кліком: `""` · `map` · `defense`. Нема скану — `scan: null`, `rows: []`.
- `POST /api/my/scan/claims` (`author`) — `{tasks: [slug…], notes: {slug: "рядок"}}` → `{made: [claim.api()…], skipped: [slug…]}`. На кожну картку: знахідка `full` (інакше 422 зі списком), картка активна; вже заявлена — у `skipped`. `quick: false` — кожна картка з рядком ≥ 20 знаків, інакше 422 `{need_note: [...]}`. Заявка: `note` — рядок студента чи порожньо; `link` — `url` першого доказу; `code = {sha, since, refs: [{label, file, line, end}]}`; картка «за запитом» — `why`: рядок студента, а без нього «Сайт знайшов у коді: <файл>:<рядок> — <частина>». Перевірки єдності, історія (`record_new`) — ті самі, що в `my_claims`. Алерт у Telegram — один на всю пачку, не на кожну заявку.
- `pace.trail` рахує заявку з коду за `code.since`. Заявка з коду не входить у «⏳ чекають вердикту» (доказ перевірила машина); повернути її викладач може, як будь-яку.

## 6. Хто що пише (один автор на файл)

| хто | файли |
|---|---|
| головна сесія | шви §2, `models/scan.py`, рядки у спільних файлах (`main.py`, `db.py`, `config.py`, `site.env`, `api.js`, `Claim.code`), інтеграція, коміти |
| R1 | `scan/rules/lab1.py`, `lab2.py`, `tests/scan_lab12.py` |
| R2 | `scan/rules/lab3.py`, `lab4.py`, `tests/scan_lab34.py` |
| R3 | `scan/rules/python.py`, `project.py`, `lab5.py`, `arch.py`, `tests/scan_rest.py` |
| B | `scan/gate.py`, `scan/view.py`, `routes/scans.py`, правка `pace.py` і лічильника «⏳», `bin/labscan.py` + підкоманда `scan` у `bin/repos`, `tests/smoke_scan.py` |
| F | `app/vue/src/components/CodeScan*.vue`, `codeScan.js`, один тег у секції «💻 Код», позначка «з коду» в `ClaimLinkRow.vue` |

## 6а. Доповнення після першого кола

- `Tree.text(name)` — вміст не-Python файла (README, requirements, шаблон); `Tree.junk` — закомічені теки зі `SKIP` (`.venv`, `__pycache__`); `Tree.root`.
- Журнал для git-правил: коміт має `web: bool` (набраний на сайті GitHub — комітер `noreply@github.com`), теги — `[{name, sha}]`.
- **Сумнівне** (`DOUBT`): збирач ставить знахідці `doubt: true` і `ask` — речення зі словника. Така картка не додається одним кліком ні в кого: до неї завжди рядок студента, доки модель не підтвердить (тоді `doubt: false`, `how: "ast+llm"`). У `rows` поле `doubt` іде на фронт.
- Картка «за запитом»: рядок студента — лише у `why`, `note` порожній.
- Відповідь `GET` має `github: bool` — чи є в студента посилання на репозиторій.
- Панель: «частково» показується відкрито, коли знайдено щонайменше половину частин; решта часткових — у «ще нема в коді».

## 7. `bin/repos scan [нік…] [--dry]`

На студента з клоном: коміти до читання — `HEAD` і зріз кожної лаби, дедлайн якої минув (як рахує `cut`); кожен — `git archive <sha> | tar -x` у тимчасову теку (клон не чіпати) → `scan.run.scan(тека, git=журнал до цього коміту)`; злиття за §3; `PUT` на сайт (`-t dev` — дев), копія — `data/reviews/<нік>/scan.json`; рядок на студента: нік · файлів · `full / part / none`. `--dry` — нічого не слати. У `auto` не вмикати: серверний API цього маршруту ще не має.
