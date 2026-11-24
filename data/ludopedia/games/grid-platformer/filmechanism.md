---
title: FILMECHANISM
slug: filmechanism
aka: [Filmechanism]
family: grid-platformer
also: [thinky]
klass: avatar
axes:
  field: square
  time: realtime
  opponent: none
  info: full
  random: none
  goal: state
year: 2021
platforms: [PC]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/1608270/FILMECHANISM/", best: true, note: "RECORD/RESTORE, плівка, штовхальний блок, блок з шипами, падна підлога, пружина, двері з числом; 200+ етапів; знімки екрана"}
  - {kind: other, url: "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1608270&count=30&maxlength=1500", note: "новини Steam: 1.0.3 — шипи на стелі; пізніше оновлення — редактор з публікацією онлайн, нові гімміки, Rewind; Normal/True End"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=FILMECHANISM+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 50
mechanics: [move-by-input, keyboard-controls, gravity-fall, push-object, item-pickup, key-and-door, reach-exit, touch-death, environment-death, restart-level, rewind, sequential-levels, in-game-editor, editor-window, game-screen, +level-snapshot-restore, +film-record-slots, +crumbling-floor, +spring-jump, +falling-spike-block, +pressure-plate, +weight-count-door, +tiered-hints, +level-sharing-online, +multiple-endings, +world-transition]
proposes: ["+effect:restore_snapshot", "+trigger:record", "+effect:jump", "+ui:film-slots", "+window:world-transition", "+card:film-record-slots", "+card:weight-count-door", "+card:falling-spike-block"]
author: opus
date: 2026-11-23
---

# FILMECHANISM — зніми стан етапу на плівку й віднови його, коли треба: падна підлога знову на місці, а герой — там, де стоїть

## Суть
2D пазл-платформер (Chemical Pudding / Phoenixx, 2021): камера-прибулець REC має дійти до прапорця. Ядро — пара дій **RECORD / RESTORE**: підібрана на етапі плівка записує стан етапу, а відновити записаний стан можна в будь-який момент. Так повертаються на місце падна підлога, використана пружина чи штовхнутий блок — і зʼявляється шлях, якого в поточному стані нема. Понад 200 етапів; частина — чистий пазл, частина вимагає точних стрибків.

## Поле і час
- Етап — один екран з тайлової сітки, вид збоку (за знімками екрана Steam); камера не рухається (?).
- Real-time: REC ходить і стрибає піксельно, гравітація тягне вниз; блоки, шипи й підлога падають самі.
- Стан етапу = положення й стани всіх обʼєктів (блоки, падна підлога, пружини, двері) — саме його бере знімок; REC до знімка, схоже, не входить (?).
- Етапи згруповані у світи з різними тайлсетами (трава, пустеля, фабрика…); між світами — заставка «NEXT WORLD» з кнопкою Skip.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| REC (камера-прибулець) | player | плівки в запасі | ходить, стрибає, штовхає блоки; записує й відновлює стан етапу |
| Плівка | pickup | колір/слот (?) | взяття — запис стану етапу (RECORD) |
| Прапорець | static | — | ціль етапу |
| Штовхальний блок | object | — | штовхається ліво/право; на ньому можна стояти |
| Блок з шипами | hazard | — | падає згори; удар по REC — смерть |
| Падна підлога | terrain | — | падає вниз, коли на неї стали |
| Пружина | terrain | 1 використання | один раз підкидає REC високо |
| Двері з числом | gate | число n | відчиняються, коли на кнопці лежить рівно n вантажів |
| Кнопка-вага | switch | — | рахує вантажі (блоки) на собі |
| Ключ | pickup | — | зі знімків: відкриває колону з замковою щілиною (?) |
| Колона із замком | gate | — | зі знімків: зникає ключем (?) |
| Шипи на підлозі / стелі | hazard | — | дотик — смерть; стельові додано в 1.0.3 |
| Стіна / тайл | static | — | опора й перешкода |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(left|right)` → ЯКЩО `free(next_cell)` → ТО `move(rec, dir)`.
- КОЛИ `input(jump)` → ЯКЩО `supported(rec)` → ТО `custom: «стрибок»`.
- КОЛИ `tick` → ЯКЩО `not supported(a)` → ТО `fall(a)` — REC, блоки, падна підлога.
- КОЛИ `contact(rec, block)` → ЯКЩО `moving(rec, left|right)` і `free(cell_behind)` → ТО `push`.
- КОЛИ `picked(rec, film)` → ТО `custom: «записати стан етапу на плівку»` (RECORD).
- КОЛИ `input(restore)` → ЯКЩО `has(rec, film)` → ТО `custom: «стан етапу = знімок; REC лишається, де стоїть»` (RESTORE).
- КОЛИ `enter(rec, falling_floor)` → ТО `fall(falling_floor)`.
- КОЛИ `enter(rec, spring)` → ЯКЩО `not state(spring, used)` → ТО `custom: «високий підскок»`, `set_state(spring, used)`.
- КОЛИ `custom: «спрацював блок з шипами»` → ТО `fall(spiked_block)`; КОЛИ `contact(spiked_block, rec)` → ТО `restart`.
- КОЛИ `counter(weights_on_switch, ==, n)` → ТО `set_state(number_door, open)`; інакше двері `block`.
- КОЛИ `contact(rec, key)` → ТО `pickup`; КОЛИ `contact(rec, lock_pillar)` → ЯКЩО `has(rec, key)` → ТО `disappear(lock_pillar)`, `take(rec, key)` (?).
- КОЛИ `contact(rec, spikes)` → ТО `restart`.
- КОЛИ `contact(rec, flag)` → ТО `win`, `next_level`.
- Головна взаємодія: знімок, зроблений до руйнування (падна підлога ще на місці, пружина не використана, блок ще не зсунутий), після RESTORE повертає ці обʼєкти, а REC уже стоїть в іншому місці — разом це новий маршрут.
- Перемога: дійти до прапорця. · Поразка: смерть → етап з початку (з оновленням — і Rewind). · Рахунку нема (?).

## Керування і ввід
- Ліво/право — хода; стрибок; кнопка RESTORE; рестарт етапу; з оновленням — Rewind до будь-якої миті.
- Повна підтримка контролера; клавіатура (?) — розкладку не перевірено.

## Вікна, меню, HUD
- `game-screen`: етап; HUD — слоти плівок угорі ліворуч (на знімках 1–3, різні кольори) (?), значок угорі праворуч (підказка?) (?).
- `custom-window` «NEXT WORLD» — перехід між світами з кнопкою Skip.
- `hints-window` — поетапні підказки (段階的なヒント, Steam JA).
- `editor-window` — Edit Mode: створення етапів і публікація онлайн (оновлення після релізу).
- `level-select` / мапа світів (?), `main-menu`, `pause-menu`, `settings-window` (?) — не перевірено.
- `end-screen` — Normal End і True End (новини 1.0.2).
- Переходи: етап → прапорець → наступний етап; кінець світу → NEXT WORLD → новий світ.

## Фічі поза полем
- `levels-sequential` понад 200 етапів у світах.
- `hint` — поетапні підказки «для тих, кому пазли важкі».
- `restart-level`; `rewind` — додано оновленням («раніше повернутись можна було лише рестартом»).
- `level-editor` + `level-sharing` онлайн — Edit Mode.
- `achievements` (Steam), `cloud-save` (Steam Cloud), `gamepad-support`.
- Дві кінцівки: Normal End і True End.

## Варіації й родичі
- Родичі за ядром «знімок світу без героя»: Chronescher (`thinky/chronescher`), Recursed (`thinky/recursed`), [toki-tori-2](toki-tori-2.md) (керування станом рівня), Braid / [catrap](catrap.md) (перемотування часу).
- Родичі за платформним шаром: [block-dude](block-dude.md) і [boxboy](boxboy.md) (блоки як інструмент маршруту), [solomons-key](solomons-key.md) (керування блоками рівня).
- Осі варіацій:
  - **що відкочується**: увесь світ разом із героєм (undo, rewind) / світ без героя (FILMECHANISM, Chronescher) / лише вибрані обʼєкти;
  - **як записати**: підібрати плівку (FILMECHANISM) / кнопкою будь-коли / автоматично;
  - **скільки знімків**: один / кілька слотів (тут — схоже, кілька плівок) (?);
  - **одноразові обʼєкти** (пружина, падна підлога) як ресурс, що відновлюється знімком.

## Цікавинки для курсу
- Знімок стану рівня без героя й відновлення поверх поточного положення героя — 🥉 (розділити стан на «світ» і «героя», глибоке копіювання).
- Кілька плівок-слотів зі знімками й вибір, який відновити — 🌳.
- Двері з числом: кнопка рахує вантажі, двері відчиняються при рівно n — 🌳.
- Падна підлога й одноразова пружина як ресурс, що повертається знімком — ☘️ кожна.
- Rewind до будь-якої миті (стек станів на кожен тік) поряд із RESTORE — 🥈 (два різні механізми історії в одній грі).
- Розвʼязувач: BFS по (позиція REC, стан світу, знімки) з дією RESTORE як ребром — 🥇.

## Мапа на каталог
- Є: `move-by-input` · `keyboard-controls` · `gravity-fall` · `push-object` · `item-pickup` (плівка, ключ) · `key-and-door` · `reach-exit` (прапорець) · `touch-death` (шипи) · `environment-death` (блок з шипами) · `restart-level` · `rewind` · `sequential-levels` · `in-game-editor` · `editor-window` · `game-screen`.
- **Нема** → пропозиції карток:
  - `+level-snapshot-restore` — уже пропонована в корпусі (Chronescher): знімок рівня й відновлення без руху героя.
  - `+film-record-slots` «Знімок зберігає предмет на полі; кілька слотів» · game-logic/history · 🌳.
  - `+weight-count-door` «Двері відчиняються при рівно n вантажах на кнопці» · entities/interact · 🌳 · слот {n}; родич `+pressure-plate`.
  - `+falling-spike-block` «Блок з шипами падає згори» · entities/move · ☘️.
  - `+crumbling-floor`, `+spring-jump`, `+pressure-plate`, `+tiered-hints`, `+multiple-endings` — уже пропоновані в корпусі.
  - `+level-sharing-online` «Публікація своїх етапів онлайн» · levels/editor · 🥉.
  - `+world-transition` «Заставка між світами з Skip» · interface/menus · ☘️.

## Пропозиції до словників
- `+effect:restore_snapshot` — повтор (Chronescher): стан етапу = знімок, герой лишається.
- `+trigger:record` — стан етапу записано на плівку (момент взяття плівки).
- `+effect:jump` — стрибок аватара (зараз — `custom`).
- `+ui:film-slots` — слоти плівок-знімків у HUD.
- `+window:world-transition` — екран переходу між світами.
- `+card:film-record-slots`, `+card:weight-count-door`, `+card:falling-spike-block` — див. «Мапу на каталог».

## Джерела
- ⭐ [Steam: FILMECHANISM](https://store.steampowered.com/app/1608270/FILMECHANISM/) — опис RECORD/RESTORE і гімміків (EN і JA: «двері відчиняються, коли вантажів стільки, скільки написано на блоці»), 200+ етапів, поетапні підказки, 10 знімків екрана (плівки в HUD, ключі й колони із замком, NEXT WORLD).
- [Steam News API: FILMECHANISM](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1608270&count=30&maxlength=1500) — 1.0.3: шипи на стелі, виправлення стрибка після record/restore; Normal/True End; велике оновлення: Edit Mode з публікацією онлайн, нові гімміки, Rewind.
- YouTube: пошук «FILMECHANISM gameplay».

## Непевне
- (?) Коли саме робиться запис: у мить взяття плівки чи окремою кнопкою після взяття; чи витрачається плівка на RESTORE; скільки знімків можна тримати (на знімках екрана 1–3 слоти різних кольорів).
- (?) Чи REC справді не входить у знімок (логіка механіки й аналогія з Chronescher кажуть, що так; прямо в джерелах не сказано).
- (?) Що запускає падіння блока з шипами (REC під ним, таймер, знімок).
- (?) Ключі й колони із замком, вагонетка, важіль, драбина — видно лише на знімках екрана; поведінку не перевірено.
- (?) Чи є життя, лічильник смертей, вибір етапу/мапа світів, кількість світів, розкладка клавіатури.
- (?) Платформи: перевірено лише Steam (Windows); інші порти не перевіряв.
