---
title: Filament
slug: filament
aka: [«Нитка»]
family: connect-rotate
also: [thinky]
klass: avatar
axes:
  field: free
  time: static
  opponent: none
  info: full
  random: none
  goal: state
year: 2020
platforms: [PC (Windows, Linux), Switch]
links:
  - {kind: other, url: "https://buried-treasure.org/2020/04/filament/", best: true, note: "огляд правил словами: квадратна кімната, робот тягне провід, стовпи з потрібною кількістю дотиків, провід не перетинає себе, кольорові роботи, пари стовпів відчиняють барʼєр"}
  - {kind: steam, url: "https://store.steampowered.com/app/1137350/", note: "300+ кабельних пазлів у будь-якому порядку, Hint System, трейлер"}
  - {kind: other, url: "https://www.nintendoworldreport.com/review/55276", note: "огляд Switch: кольорові й «негативні» стовпи, кілька роботів, утримання B — рестарт, ZR — кілька кроків назад, Hint Mode, дальтонічний режим"}
  - {kind: other, url: "https://maroonersrock.com/filament-steam-review", note: "огляд: дотик проводу вмикає пілон, пазли-пари, ізометричний вид"}
  - {kind: other, url: "https://wccftech.com/filament-hands-on-preview-witness-me-oh-fan-of-puzzles/", note: "превʼю: напрям обходу, колір без розриву ланцюга, перемотка проводу назад"}
  - {kind: other, url: "https://shacknews.com/article/117675/filament-review-light-up-the-night", note: "огляд: чорні стовпи гасять провід, білі очищають, без стану поразки"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Filament+game+cable+puzzle", note: "пошук; геймплей"}
stage: v1
coverage: 40
mechanics: [move-by-input, self-collision, impassable-cells, reach-exit, party-switch, rewind, restart-level, undo-redo, level-bank, completion-detection, achievements-window, settings-window, game-screen, +tether-line, +touch-count-node, +power-cut-node, +tether-recolor, +winding-direction, +linked-node-door, +hint-steps, +hold-to-restart]
proposes: ["+trigger:touched", "+effect:power", "+role:node", "+axis:control=analog", "+card:touch-count-node", "+card:power-cut-node", "+card:winding-direction"]
author: opus
date: 2026-11-23
---

# Filament — робот тягне провід і обмотує ним стовпи; кожен стовп треба торкнутись потрібну кількість разів, не перетнувши власний провід

## Суть
Пазл про **топологію проводу**: робот ходить квадратною кімнатою, за ним тягнеться провід, що огинає стовпи, як нитка цвяхи. Стовп світиться, коли провід торкнувся його потрібну кількість разів; коли світяться всі — відчиняється вихід, до якого ще треба дійти, не заплутавшись. Провід не може перетнути сам себе, тож порядок і бік обходу стовпів — увесь пазл. Межа сімʼї: **сітки нема** (вільний рух у кімнаті), логіка — граф «стовпи + послідовність дотиків»; сіткові родичі — [LYNE](lyne.md) (шлях через вузли без перетинів) і [Libble Rabble](../maze-arcade/libble-rabble.md) (мотузка на гратці стовпчиків).

## Поле і час
- Кімната-пазл — квадратна арена зі стовпами, стінами й барʼєрами; ізометричний вид (є вид згори, але з нього розвʼязувати не можна).
- Рух робота вільний, без клітин (`field: free`); стан пазла — порядок дотиків до стовпів і бік обмотки, а не координати.
- Часу нема: нічого не рухається, крім робота; стану поразки нема — можна лише заплутатись і перемотати.
- Пазли зібрано в «якорі» по 5 (кожен якір вмикає систему корабля), 300+ пазлів, порядок майже вільний; між ними — дослідження корабля від третьої особи.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Робот | player | колір проводу | ходить кімнатою; за ним тягнеться провід |
| Провід (filament) | object | шлях, колір, стан «живлення» | подовжується за роботом, огинає стовпи; не перетинає сам себе |
| Стовп | switch | потрібна кількість дотиків (1, 2 …) | світиться, коли провід торкнувся потрібну кількість разів |
| Чорний стовп («негативний») | hazard | — | дотик проводу гасить живлення далі по проводу |
| Білий стовп | switch | — | (?) «очищає» чорні стовпи довкола; сам потребує сусідніх засвічених |
| Кольоровий стовп | switch | колір | (?) тимчасово перефарбовує провід; або світиться лише від проводу свого кольору |
| Парні стовпи | switch | пара | обидва світяться → відчиняється барʼєр у кімнаті |
| Барʼєр / двері в кімнаті | gate | відкрито / закрито | пропускає робота після парних стовпів |
| Вихід | gate | — | відчиняється, коли світяться всі потрібні стовпи |
| Стіни | static | — | обмежують рух робота й проводу (кімнати-лабіринти) |
| Другий робот | ally | свій колір проводу | керується по черзі; світить лише стовпи свого кольору |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(move, dir)` → ТО `move(robot, dir)`; `custom: «провід подовжується за роботом і обмотує стовпи на шляху»`.
- КОЛИ `contact(filament, filament)` → ТО `block` — свій провід не перетнути.
- КОЛИ `contact(filament, pillar)` → ТО `counter(touches[pillar], +1)`; ЯКЩО `counter(touches[pillar], ==, required)` → ТО `set_state(pillar, lit)`.
- КОЛИ `contact(filament, black_pillar)` → ТО `clear_state(filament, powered)` — далі по проводу стовпи не світяться.
- КОЛИ `contact(filament, white_pillar)` → ЯКЩО `custom: «засвічено сусідні стовпи»` → ТО `custom: «чорні стовпи поруч стають білими»` (?).
- КОЛИ `contact(filament, colored_pillar)` → ТО `set_state(filament, color, dur)` (?) — тимчасова зміна кольору.
- КОЛИ `contact(filament[c], pillar[k])` → ЯКЩО `not same(filament, pillar, color)` → ТО `custom: «не світиться»` (пазли з кількома роботами).
- КОЛИ `contact(filament, pillar)` → ЯКЩО `custom: «обхід не в заданому напрямку (за / проти годинникової)»` → ТО `custom: «дотик не зараховано»` (?).
- КОЛИ `state_on(pillar_a, lit)` → ЯКЩО `state(pillar_b, lit)` → ТО `set_state(barrier, open)`.
- КОЛИ `all_on(pillar, lit)` → ТО `set_state(exit, open)`.
- КОЛИ `reach(robot, exit)` → ЯКЩО `state(exit, open)` → ТО `win`, `next_level`.
- КОЛИ `input(rewind)` → ТО `undo(n)` — робот змотує провід і йде назад.
- КОЛИ `input(hold_restart)` → ТО `restart`.
- КОЛИ `input(hint)` → ТО `custom: «показати кілька наступних кроків»` (?); NWR: двічі на пазл і назавжди закриває одне з фінальних досягнень.
- Перемога: дійти до відчиненого виходу · Поразка: нема (лише глухий кут) · Рахунок: нема.

## Керування і ввід
- Стік/клавіші — вільний рух робота; провід керується лише траєкторією.
- Утримання кнопки — рестарт пазла (Switch: B); інша — перемотка на кілька кроків (Switch: ZR).
- У пазлах з кількома роботами — перемикання між ними (`party-switch`).

## Вікна, меню, HUD
- `game-screen` — кімната-пазл в ізометрії, без лічильників (?).
- `map-window` (?) — корабель і якорі з пазлами; термінали з логами екіпажу.
- `settings-window` — дальтонічний режим; `achievements-window` (Steam).
- `hints-window` (?) — Hint System, додана оновленням.

## Фічі поза полем
- `puzzle-bank` 300+ пазлів у вільному порядку, якорі по 5; `rewind`, `restart-level`; `hint` (з оновленням, обмежено); `colorblind-palette`; `achievements`.
- Сюжетні головоломки поза кімнатами: візерунки на терміналах, картки з шістнадцятковим кодом.

## Варіації й родичі
- [LYNE](lyne.md) — шлях через вузли без перетинів на сітці; [Hook](hook.md) — лінії, що змотуються лише без перекриття (порядок).
- [Libble Rabble](../maze-arcade/libble-rabble.md) — мотузка між двома курсорами чіпляється за стовпчики й замикає петлі.
- Осі варіацій: **що рахує стовп: дотик / N дотиків / бік обходу** · **провід: один / кілька роботів-кольорів** · **перетин себе: заборонено** · **відкат: перемотка / рестарт**.

## Цікавинки для курсу
- Провід як ламана, що огинає точкові стовпи (геометрія «нитка на цвяхах») — 🥇 (обгортка й зняття з опор при перемотці).
- Лічильник дотиків стовпа + чорний стовп, що гасить провід далі по ланцюгу — 🥉.
- Заборона самоперетину проводу — 🌳 (перетин відрізків).
- Перемотка як стек точок проводу — 🌳.
- Дискретна версія на сітці (стовпи у вузлах, провід по ребрах) — 🥉 як задача для студента.

## Мапа на каталог
- Є: `move-by-input` · `self-collision` (провід не перетинає себе) · `impassable-cells` (стіни, найближче) · `reach-exit` · `party-switch` · `rewind` · `restart-level` · `undo-redo` · `level-bank` · `completion-detection` · `achievements-window` · `settings-window` · `game-screen`.
- Уже запропоновано: `+tether-line` (Libble Rabble) · `+hold-to-restart`.
- **Нема** → пропозиції карток:
  - `+touch-count-node` «Вузол вмикається після N дотиків лінії» · entities/state · 🌳 · слот {n}.
  - `+power-cut-node` «Вузол гасить живлення лінії далі» · entities/interact · 🌳.
  - `+tether-recolor` «Вузол перефарбовує лінію» · entities/state · ☘️.
  - `+winding-direction` «Зараховується лише обхід за / проти годинникової» · game-logic/constraints · 🥉.
  - `+linked-node-door` «Пара засвічених вузлів відчиняє двері» · entities/interact · ☘️.
  - `+hint-steps` «Підказка показує кілька наступних кроків» · game-logic/difficulty · 🌳.

## Пропозиції до словників
- `+trigger:touched` — лінія торкнулась вузла (тут записано як `contact(filament, pillar)`).
- `+effect:power` — подати / зняти живлення по лінії (тут `set_state` / `clear_state`).
- `+role:node` — точковий вузол графа, за який чіпляється лінія (стовп).
- `+axis:control=analog` — вільний рух стіком без клітин.

## Джерела
- ⭐ [Buried Treasure: Filament](https://buried-treasure.org/2020/04/filament/) — «a little robot … trails out behind him a conducting wire», стовпи з 1–2 дотиками, «you can't cross over string you've already laid», кольорові роботи, парні стовпи → барʼєр.
- [Steam](https://store.steampowered.com/app/1137350/) — Beard Envy, 23.04.2020, 300+ пазлів у будь-якому порядку, Hint System.
- [Nintendo World Report](https://www.nintendoworldreport.com/review/55276) — кольорові й негативні стовпи, кілька роботів, рестарт / крок назад, Hint Mode двічі, дальтонічний режим.
- [Marooners' Rock](https://maroonersrock.com/filament-steam-review) — «Touching pylons with the tether activates them», ізометрія, нема туторіалу.
- [Wccftech](https://wccftech.com/filament-hands-on-preview-witness-me-oh-fan-of-puzzles/) — напрям ланцюга, кольори, перемотка, кластери по 5.
- [Shacknews](https://shacknews.com/article/117675/filament-review-light-up-the-night) — чорні й білі стовпи, нема стану поразки.

## Непевне
- (?) Білі стовпи: як саме «очищають» чорні — Shacknews каже лише «purify … but you must also trigger additional pillars».
- (?) Кольорові стовпи: тимчасова зміна кольору проводу — з підсумку пошуку (огляд God is a Geek, 403); NWR — «другий робот світить лише свій колір».
- (?) «Різна висота» стовпів (NWR) — як впливає, невідомо.
- (?) Hint System: «три кроки вперед» — з коментаря читача, не з огляду; NWR — двічі на пазл.
- (?) Підлогові панелі й точна поведінка перемотки (на скільки кроків) не перевірено.
- (?) Платформи понад PC і Switch (PS4/Xbox) не перевіряла.
