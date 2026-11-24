---
title: Snekburd
slug: snekburd
aka: [Snakebird demake, Snekburd PICO-8]
family: thinky
also: [push-slide, grid-platformer]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: collect
year: 2025
platforms: [PICO-8, web, Windows, macOS, Linux, Raspberry Pi]
links:
  - {kind: itch, url: "https://werxzy.itch.io/snekburd", best: true, note: "грати в браузері; керування, ≈70 рівнів, редактор (v1.2), меню паузи з сіткою; коментарі з підказками"}
  - {kind: other, url: "https://www.lexaloffle.com/bbs/?pid=166218", note: "BBS PICO-8: опис, керування, список картриджів, changelog v1.1–v1.2"}
  - {kind: other, url: "https://www.lexaloffle.com/bbs/?tid=156094", note: "BBS: редактор рівнів — повний список плиток (candy, jumbo snakebird), клавіші, формат рівня 256 hex"}
  - {kind: other, url: "https://www.lexaloffle.com/bbs/cposts/sn/snekburd-8.p8.png", note: "картридж v1.2; Lua-код (розпаковано) — джерело правил candy, довжини 1, jumbo, гравітації"}
  - {kind: other, url: "https://itch.io/post/12746349", note: "підказки Karoo13 до кожного рівня: острови Intro/Snow/Jungle/Sunset/Cloud+/Void"}
  - {kind: other, url: "https://www.bontegames.com/2025/04/snekburd-browser.html", note: "короткий огляд"}
  - {kind: steam, url: "https://store.steampowered.com/app/357300/Snakebird/", note: "оригінал Snakebird (Noumenon Games)"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Snekburd+pico-8", note: "пошук; геймплей"}
stage: v1
coverage: 75
mechanics: [move-4dir, body-queue, gravity-fall, push-object, multi-cell-size, collect-all, reach-exit, environment-death, death-animation, keyboard-controls, undo-unlimited, restart-level, level-select, level-unlock, save-progress, cheat-codes, in-game-editor, editor-palette, editor-draw-tools, editor-erase, editor-undo, editor-playtest, level-exchange, music-toggle, movement-animation, particles, +grow-on-eat, +shrink-on-eat, +weightless-at-length-1, +wide-snake, +segment-support, +multi-avatar-switch, +auto-undo-on-death, +exit-all-actors, +world-map, +input-buffer, +grid-overlay-toggle, +level-share-code]
proposes: ["+effect:shrink", "+cond:supported", "+cond:weightless", "+card:shrink-on-eat", "+card:weightless-at-length-1", "+card:wide-snake", "+feature:grid-overlay"]
author: opus
date: 2026-11-23
---

# Snekburd — PICO-8 фан-демейк Snakebird: цукерка вкорочує птаха, птах довжини 1 висить у повітрі, є птах-велетень 2×2

## Суть
Неофіційний безкоштовний демейк Snakebird (з дозволу Noumenon Games): ті самі птахи-змійки з гравітацією, фрукти, блоки, шипи й портал — база описана в `games/thinky/snakebird.md`. Тут лише **відмінності**: нова їжа **цукерка** (вкорочує на 1 сегмент), особливий стан **птаха довжини 1** (не падає, не штовхає, сам є нерухомою опорою) і **jumbo-птах** — змійка завтовшки 2 клітини. ≈70 нових рівнів на 7 островах, вбудований редактор з кодами рівнів.

## Поле і час
- Рівень — сітка 16×16 клітин (екран PICO-8 128×128, плитка 8 px), вид збоку; рівень у редакторі — 256 hex-символів, по одному на клітину.
- Низ — вода: що нижче рядка 15, те пропало.
- Покроково: хід = крок голови активного птаха; далі гравітація для всіх обʼєктів до стабілізації (анімація, ввід у черзі до 3 натискань).
- Острови = окремі картриджі (Intro A–K, Snow 1–14, Upper Jungle 15–24, Lower Jungle 25–35, Sunset 36–50, Cloud+ \*1–\*5, Void W–Z і «?»); гра перемикає картриджі при переході між островами.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Snakebird | player | довжина N, колір | як в оригіналі: голова — крок у 4 напрямки, тіло — `body-queue` |
| Птах довжини 1 | player | стан «невагомий» | не падає; не може штовхати й їсти цукерку; падаючі на нього обʼєкти зупиняються |
| Jumbo snakebird | player | сегмент 2×2 | змійка завтовшки 2: голова 2×2, крок на 1 клітину; фронт — 2 клітини; не їсть дві їжі за крок |
| Сегмент тіла | segment | — | опора для себе й інших; у кінчик хвоста можна заштовхнути обʼєкт |
| Фрукт | pickup | — | зʼїсти → +1 сегмент; поки лежить — нерухома тверда опора |
| Цукерка (candy) | pickup | — | зʼїсти → −1 сегмент (зникає хвіст); теж нерухома опора |
| Земля | static | — | непрохідна, опора |
| Шипи | hazard | — | тверді для кроку й штовхання; птах, що впав на них, гине; блок на шипах лежить безпечно |
| Блок | object | багатоклітинна форма | штовхається цілим, падає; нижче поля — зникає |
| Портал | static | неактивний / активний | активний, коли зʼїдено всю їжу (фрукти й цукерки) |
| Фон, листя | static | — | лише декор, без колізій |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(head+dir)` (стіна, шипи, своє тіло, кінчик свого хвоста — зайняті) → ТО `move(head, dir)`, тіло `custom: «кожен сегмент на місце попереднього»`.
- КОЛИ `contact(head, block|other_bird)` → ЯКЩО `custom: «увесь штовханий ланцюг може зсунутись на 1; їжа в ланцюгу не зсувається»` → ТО `push`; інакше `block`. Кінчик власного хвоста для штовханого обʼєкта вільний (хвіст звільнить клітину).
- КОЛИ `contact(head, fruit)` → ТО `pickup`, `grow(bird, 1)` (новий сегмент — на місці хвоста).
- КОЛИ `contact(head, candy)` → ЯКЩО `counter(length, >, 1)` → ТО `pickup`, `grow(bird, -1)` (хвостовий сегмент зникає); інакше `block`.
- КОЛИ `counter(length, ==, 1)` → ТО `set_state(bird, weightless)`; КОЛИ довжина знову > 1 → `clear_state(bird, weightless)`.
- КОЛИ `contact(head, block|other_bird)` → ЯКЩО `state(bird, weightless)` → ТО `block` (птах довжини 1 не штовхає).
- КОЛИ `after(move)` → ЯКЩО `not supported(x)` і `not state(x, weightless)` → ТО `fall(x)` на 1; повторювати до стабілізації. Опора: земля, їжа, блок, інший птах, невагомий птах; для блока — ще й шипи.
- КОЛИ `enter(bird, spikes)` (лише падінням) або `edge(bird)` (нижче поля) → ТО `lose` → `custom: «птах розсипається частинками»` → `undo` (гра сама відкочує хід).
- КОЛИ `edge(block)` → ТО `disappear(block)` (без відкату).
- КОЛИ `all_gone(food)` → ТО `set_state(portal, active)`.
- КОЛИ `contact(head, portal)` → ЯКЩО `state(portal, active)` і `custom: «птах не на шипах»` → ТО `disappear(bird)` (вилітає); у jumbo рахується будь-яка з 4 клітин голови.
- КОЛИ `all_gone(bird)` → ТО `win`, `custom: «повернення на вибір рівня, рівень позначено»`.
- КОЛИ `input(switch)` → ТО `custom: «активним стає наступний птах»`.
- КОЛИ `input(undo)` → ТО `undo(1)`; утримання — повтор з прискоренням; без ліміту.
- КОЛИ `custom: «на рівні A введено певну послідовність із 31 натискання (найкоротший розвʼязок рівня з картинки на сторінці)»` → ТО `unlock(all_levels)`, `message("All levels unlocked!")`.
- Перемога: усі птахи в порталі. · Поразка — тимчасова (авто-undo). · Рахунку нема.

## Керування і ввід
- Стрілки — крок активного птаха; Z/C — undo (утримання — швидкий відкат); X/V — перемкнути птаха; P/Enter — пауза. Контролер Xbox/PlayStation (itch).
- На екрані вибору рівня Z/C/X/V — вибір; рух — стрілками між вузлами острова.
- Редактор: ЛКМ — малювати плитку, ПКМ — стерти, коліщатко або 0–9 — тип плитки, Ctrl+ЛКМ — піпетка, пробіл — грати/стоп, Ctrl+Z/Y — undo/redo, Ctrl+C/V — код рівня в буфер / з буфера.

## Вікна, меню, HUD
- `splash-screen` / титул з анімованою водою.
- `map-window`: острів з вузлами-рівнями (літери, числа, \*N); вхід у сусідній острів — перехід на інший картридж.
- `game-screen`: рівень 16×16 без HUD (фрукти видно на полі), підсвічений активний птах.
- `pause-menu` (меню PICO-8): reset level · exit level · music on/off · grid off / dots / lines · credits; у веб-версії — ще тонша сітка.
- `editor-window`: палітра плиток знизу/згори (виїжджає під курсором), кнопки exit · load · save (5 слотів) · play.
- `end-screen`: «well done» і феєрверк після розвʼязку острова (?); повідомлення «All levels unlocked!».
- `credits-window`.

## Фічі поза полем
- `world-map` + `level-unlock`: острови з нелінійними вузлами, найважчі — «в кутах» і необовʼязкові; Cloud+ і Void — пізні острови.
- `undo` ∞ + авто-undo після смерті; `restart-level` з меню.
- `level-editor` (v1.2): 10 типів плиток, 5 слотів, плейтест, `share-code` (256 hex, обмін у коментарях і BBS).
- Секрет: рівень «?» і бонусні варіації 7, 24, 35, 48, \*2 відкриваються найкоротшим розвʼязком без undo (підказки Karoo13); код із 31 натискання на рівні A відкриває все.
- `autosave` прогресу (cartdata PICO-8); `grid-toggle`; `music-toggle`.

## Варіації й родичі
- База: `games/thinky/snakebird.md` (Snakebird, Primer); варто звести як підрозділ огляду сиквелів.
- Родичі: `games/thinky/snekcross.md`, `games/thinky/temple-of-snek.md`, `games/thinky/would-you-love-me-if-i-was-a-snake.md` — змійки з гравітацією.
- **Осі варіацій Snakebird-сімʼї:** довжина — лише росте (оригінал) / росте й коротшає (цукерка); гравітація — для всіх / вимкнена на довжині 1; товщина — 1 клітина / 2 клітини (jumbo); вихід — голова в портал / будь-яка клітина голови 2×2.

## Цікавинки для курсу
- Цукерка: зменшення `body-queue` з хвоста, заборона на довжині 1 — ☘️.
- Стан «невагомий» від довжини 1: виняток у циклі гравітації + «тверда опора для падаючих» — 🌳.
- Jumbo-птах: змійка з сегментів 2×2, що перекриваються, перевірка фронту з двох клітин і власного хвоста — 🥈.
- «Кінчик хвоста вільний для штовханого обʼєкта» — тонкий порядок оновлення в одному кроці — 🌳.
- Формат рівня 256 hex + копіювання в буфер як обмін рівнями — ☘️.
- Розвʼязувач (BFS по станах «птахи + блоки + їжа») з перевіркою «найкоротшого розвʼязку» для секрету — 🥇.

## Мапа на каталог
- Є: `move-4dir` + `body-queue` ↔ птахи; `gravity-fall` ↔ падіння до стабілізації; `push-object` + `multi-cell-size` ↔ блоки й ланцюги; `collect-all` ↔ уся їжа відкриває портал; `reach-exit` ↔ портал; `environment-death` + `death-animation` ↔ шипи, вода, розсипання частинками; `undo-unlimited` + `restart-level`; `level-select` + `level-unlock` + `save-progress` ↔ острови; `cheat-codes` ↔ код із 31 натискання; `in-game-editor` + `editor-palette` + `editor-draw-tools` + `editor-erase` + `editor-undo` + `editor-playtest` + `level-exchange` ↔ редактор; `music-toggle`, `movement-animation`, `particles`.
- Уже пропоновані в корпусі: `+grow-on-eat`, `+segment-support`, `+multi-avatar-switch`, `+auto-undo-on-death`, `+exit-all-actors`, `+world-map` (Snakebird), `+input-buffer`, `+grid-overlay-toggle`, `+level-share-code`.
- **Нема** → пропозиції карток:
  - `+shrink-on-eat` «Їжа вкорочує тіло» · entities/state · ☘️ · слот {min_len: 1}.
  - `+weightless-at-length-1` «Тіло з одного сегмента не підкоряється гравітації» · entities/move · 🌳 — дитина `gravity-fall`.
  - `+wide-snake` «Змійка завтовшки 2 клітини» · entities/move · 🥈 — дитина `body-queue` × `multi-cell-size`.

## Пропозиції до словників
- `+effect:shrink` — тіло коротшає на N (тут `grow(bird, -1)`; ⏳ `shrink` уже є в effects.md — голос «за» в ✅).
- `+cond:supported` — опора хоч однією клітиною (ключ гравітаційної сімʼї; повтор).
- `+cond:weightless` — сутність поза гравітацією (довжина 1; також антигравітаційні блоки інших ігор).
- `+card:shrink-on-eat`, `+card:weightless-at-length-1`, `+card:wide-snake` — див. «Мапа на каталог».
- `+feature:grid-overlay` — накладна сітка з вибором стилю (крапки / лінії) у меню паузи.

## Джерела
- ⭐ [itch.io: Snekburd](https://werxzy.itch.io/snekburd) — гра в браузері, керування, редактор, ≈70 рівнів, коментарі гравців.
- [Lexaloffle BBS: Snekburd](https://www.lexaloffle.com/bbs/?pid=166218) — опис, керування, картриджі островів, changelog (секретний рівень у v1.1, редактор у v1.2).
- [Lexaloffle BBS: редактор](https://www.lexaloffle.com/bbs/?tid=156094) — 10 плиток (ground, spikes, fruit, candy, portal, background, foliage, blocks, snakebird, jumbo snakebird), клавіші, 5 слотів, формат 256 hex.
- [Картридж snekburd-8.p8.png](https://www.lexaloffle.com/bbs/cposts/sn/snekburd-8.p8.png) — Lua-код v1.2 (розпаковано зі PNG): `candy` → видалення хвоста, `no_grav = #pos == 1`, «1 length bird cannot push», шипи тверді для блоків, портал після всієї їжі, jumbo — сегменти 2×2, черга вводу до 3, код із 31 натискання.
- [Підказки Karoo13](https://itch.io/post/12746349) — назви островів і рівнів, «eat candy last», «reaching length-1 does something useful».
- [Bonte Games](https://www.bontegames.com/2025/04/snekburd-browser.html) — короткий огляд.
- YouTube: [пошук «Snekburd pico-8»](https://www.youtube.com/results?search_query=Snekburd+pico-8).

## Непевне
- (?) На яких островах зʼявляється jumbo-птах (коментар про «великих птахів» і памʼять — з Cloud; не перевірено).
- (?) Чи падіння в шипи — єдина смерть від шипів (код блокує крок і штовхання в шипи; бокове заштовхування — не перевірено грою).
- (?) Що саме відкриває секретний код: код пише «All levels unlocked!», підказки кажуть про рівень «?» і бонусні варіації 5 рівнів.
- (?) Рік: тред BBS — 28.04.2025, у черзі теж 2025; оновлення v1.2 — 06.04.2026.
- Механіки зведено з коду одного картриджа (головний острів); інші острови — окремі картриджі, які можуть мати власні доповнення (?).
