---
title: So Fart Away
slug: so-fart-away
aka: []
family: push-slide
also: []
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: collect
year: 2025
platforms: [Windows, web]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2895750/So_Fart_Away/", best: true, note: "опис, геймплейний трейлер, скриншоти з хмарами газу; 100+ пазлів у 9 регіонах, перемотування"}
  - {kind: play, url: "https://rataiada.itch.io/so-fart-away-demo", note: "демо в браузері; «eating all spicy food without farting on others!»"}
  - {kind: itch, url: "https://rataiada.itch.io/so-fart-away", note: "джемова версія (CTRL ALT JAM): 20+ пазлів, без перемотування"}
  - {kind: other, url: "https://steamcommunity.com/id/sdumitriu/recommended/2895750", note: "відгук: газ замість ящиків, кілька хмар за раз, «super stinkers», 3 страви, 119 рівнів"}
  - {kind: other, url: "https://steamcommunity.com/app/2895750/reviews/?browsefilter=toprated", note: "Описи пройдених рівнів і взаємодій з газом"}
stage: v1
coverage: 40
mechanics: [move-4dir, keyboard-controls, push-object, item-pickup, collect-all, reach-exit, cell-transform, undo-unlimited, restart-level, sequential-levels, sound-effects, +gas-on-eat, +push-many, +cloud-compact, +npc-must-survive, +popup-wall, +trapdoor, +joke-fail-states]
proposes: ["+trigger:ate", "+effect:emit", "+role:gas", "+card:gas-on-eat", "+card:push-many", "+card:cloud-compact", "+card:npc-must-survive", "+feature:story-levels"]
author: opus
date: 2026-11-23
---

# So Fart Away — сокобан, де ящики — це твій газ: зʼїж усю гостру їжу, нікого не отруївши, і вийди

## Суть
Комедійний сітковий пазл студії Rataiada (2025, з джемової гри): Лінгвіні, помічник кулінарного критика, від гострої їжі пукає, і кожна страва лишає на полі зелені хмари газу. Хмари поводяться як ящики Sokoban: їх штовхають, кілька за раз, і можна стиснути в «super stinker». Газ — і інструмент, і перешкода: він вбиває людей, яких накриє, вʼялить квіти й псує їжу. Мета рівня — зʼїсти всю їжу й дійти до виходу, нікого не задушивши.

## Поле і час
- Квадратна сітка-кімната з видом згори (піксель-арт); виходи — проходи в стінах на краю кімнати.
- Шари: підлога (у т. ч. пастки й клітини, що стають стіною) · їжа, квіти · хмари газу · Лінгвіні й люди.
- Хід = крок Лінгвіні з анімацією; часу на поразку нема.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Лінгвіні | player | — | рух 4 напрямки; їсть страву, на яку став; штовхає хмари; у газ сам не заходить |
| Гостра страва (×3 види) | pickup | вид | зʼїдена — лишає газ за своїм візерунком |
| Хмара газу | object | звичайна / стиснута | штовхається, кілька в ряд; накрита людина гине; квітка вʼяне; їжа псується |
| Стиснута хмара («super stinker») | object | — | кілька хмар, стиснутих в одну |
| Людина (охоронець, лучадор, садівник, пані) | neutral | — | стоїть; накрита газом — гине, це поразка |
| Квітка в горщику | object | кількість квіток | поглинає по хмарі за квітку, доки прохід не звільниться |
| Парфумна хмара | object | — | новий вид газу пізніх світів (?) |
| Клітина-одноразка | terrain | — | пройшов — стала стіною |
| Пастка (trapdoor) | hazard | — | спрацьовує під ногою (?) |
| Вихід | static | — | кінець рівня, коли їжі не лишилось |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(player, dir)`.
- КОЛИ `enter(player, food)` → ТО `pickup`, `spawn_at(gas, «за візерунком страви»)` — газ зʼявляється одразу; візерунок — свій у кожної з 3 страв.
- КОЛИ `contact(player, gas)` → ЯКЩО `free(cell_behind_row)` → ТО `push` — усі хмари ряду разом; інакше `block`.
- КОЛИ `contact(gas, gas)` → ЯКЩО `custom: «хмару втискають у хмару під упор»` → ТО `merge(gas, gas → super_stinker)`.
- КОЛИ `contact(gas, person)` → ТО `disappear(person)`, `lose` — з жартівливим екраном смерті.
- КОЛИ `contact(gas, flower)` → ТО `disappear(gas)`, `custom: «одна квітка в горщику вʼяне»`.
- КОЛИ `contact(gas, food)` → ТО `transform(food, rotten)` — зіпсовану не зʼїсти, тож для завершення рівня треба повернутися до попереднього стану.
- КОЛИ `leave(player, one_shot_tile)` → ТО `set_cell(one_shot_tile, wall)`.
- КОЛИ `enter(player, trapdoor)` → ТО `custom: «пастка відкривається»` (?).
- КОЛИ `enter(player, exit)` → ЯКЩО `count(food, ==, 0)` → ТО `win`, `next_level`.
- КОЛИ `input(rewind)` → ТО `undo(1)` — без ліміту, але не крізь рестарт; КОЛИ `input(restart)` → ТО `restart`.
- Перемога: уся їжа зʼїдена, Лінгвіні на виході. · Поразка: газ накрив людину. · Рахунку нема.

## Керування і ввід
- Клавіші напрямку (з оновлення — також hjkl) або геймпад — крок; Z — перемотати хід назад; R — рестарт (підказки в куті екрана).
- У джемовій версії рух між клітинами був повільний, щоб не штовхнути випадково; у релізі пришвидшено.

## Вікна, меню, HUD
- `main-menu` — головне меню з опціями (виправлено глюк навігації в патчі).
- `game-screen` — кімната; HUD — підказки клавіш Z (перемотка) і R (рестарт).
- `dialogue-window` — сюжетні рівні-діалоги між пазлами (критик Корнеліус, ярмарок «La Pimenta»).
- `end-screen` — «FARTALITIES»: жартівливі екрани смерті людини.
- `level-select` / мапа 9 регіонів — (?).

## Фічі поза полем
- 100+ пазлів (відгук рахує 119) у 9 регіонах, кожен з новою механікою; рівні-діалоги між ними.
- `undo` без ліміту («Rewind as you please»), `restart-level`.
- 15 досягнень Steam (одне — за всі пазли); мови — англійська, бразильська португальська.
- Демо в браузері на itch; джемова версія — переможець CTRL ALT JAM (найкраща гра й звук за голосуванням).

## Варіації й родичі
- Родичі: `billy-bumbum` (теж «пукання» як механіка), `ssspicy` (гостра їжа, змійка-сокобан), `sokoban`.
- Осі варіацій:
  - **звідки беруться ящики**: стоять з початку (Sokoban) / народжуються від дій гравця (тут: газ після їжі);
  - **скільки штовхається**: один ящик / ряд будь-якої довжини (тут);
  - **ящик як загроза**: нейтральний / вбиває NPC і псує обʼєкти (тут).

## Цікавинки для курсу
- Страва, що породжує хмари за візерунком, — 🌳 (шаблон зміщень від гравця).
- Штовхання ряду хмар будь-якої довжини — 🌳.
- Стиснення двох хмар в одну під упором — 🌳.
- Газ як зона ураження: людина в газі → поразка, квітка → вʼяне, їжа → псується — 🥉 (таблиця взаємодій «газ × сутність»).
- Клітина, що після проходу стає стіною, — ☘️.
- Перемотування з історією станів, яку рестарт не стирає, — 🌳.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object` ↔ хмари; `item-pickup` ↔ страви; `collect-all` + `reach-exit` ↔ зʼїсти все й вийти; `cell-transform` ↔ квіти й їжа в газі; `undo-unlimited` + `restart-level` ↔ Z і R; `sequential-levels` ↔ рівні регіонів; `sound-effects` ↔ звуки пасток і газу.
- **Нема** → пропозиції карток:
  - `+gas-on-eat` «Зʼїдений предмет породжує ящики-хмари за шаблоном» · entities/spawn · 🌳 · слот {pattern}.
  - `+push-many` «Штовхання ряду будь-якої довжини» · entities/legality · 🌳.
  - `+cloud-compact` «Два обʼєкти стискаються в один під упором» · entities/interact · 🌳.
  - `+npc-must-survive` «Нейтральні NPC мають уціліти» · game-logic/lose · ☘️.
  - `+popup-wall` (вже пропонована Chip's Challenge) — клітина стає стіною після проходу.
  - `+trapdoor` «Пастка під ногою» · entities/interact · ☘️.
  - `+joke-fail-states` «Окремий жартівливий екран на кожну поразку» · interface/menus · ☘️.

## Пропозиції до словників
- `+trigger:ate` — гравець зʼїв предмет (поки — `enter` + `pickup`).
- `+effect:emit` — сутність випускає інші сутності за шаблоном навколо себе.
- `+role:gas` — хмара: штовхається, як ящик, і шкодить, як `hazard`.
- `+card:gas-on-eat` · `+card:push-many` · `+card:cloud-compact` · `+card:npc-must-survive` — див. «Мапа на каталог».
- `+feature:story-levels` — рівні-діалоги між пазлами, що ведуть сюжет.

## Джерела
- ⭐ [Steam: So Fart Away](https://store.steampowered.com/app/2895750/So_Fart_Away/) — опис («Your farts will be your best friends and worst enemies!», «Rewind as you please», 100+ пазлів, 9 регіонів), 5 скриншотів, Steam News (пастка, hjkl, «Linguini moving into farts» як баг).
- [itch.io: демо](https://rataiada.itch.io/so-fart-away-demo) — «eating all spicy food without farting on others», клітинний рух.
- [itch.io: джемова версія](https://rataiada.itch.io/so-fart-away) — 20+ пазлів, «FARTALITIES», CTRL ALT JAM.
- [Відгук sdumitriu](https://steamcommunity.com/id/sdumitriu/recommended/2895750) — газ убиває людей, вʼялить квіти, псує їжу; кілька хмар за раз, «super stinkers»; 3 страви з різними візерунками; персонажі; undo не крізь рестарт; 119 рівнів.
- [Відгук weinima233](https://steamcommunity.com/id/weinima233/recommended/2895750) — мета «зʼїсти всю їжу й дійти до кінця», парфумна хмара, клітина, що стає стіною.
- [Відгуки гравців](https://steamcommunity.com/app/2895750/reviews/?browsefilter=toprated) — взаємодії газу з їжею, квітами та стінами.

## Непевне
- (?) Де саме зʼявляється газ і які візерунки в трьох страв — на скриншотах хмари тягнуться слідом за шляхом Лінгвіні, але правило не описано.
- (?) Чим «super stinker» відрізняється від звичайної хмари після стиснення.
- (?) Що робить парфумна хмара (відгук: «зворотне мислення», руйнування перешкод) і пастка.
- (?) Як вибирають рівні й регіони — мапа чи список.
