---
title: Bagman (Le Bagnard)
slug: bagman
aka: [Le Bagnard, Bagnard, Bagitman, Gilligan's Gold]
family: grid-platformer
also: [maze-arcade]
klass: avatar
axes:
  field: square
  time: realtime
  opponent: ai
  info: partial
  random: none
  goal: score
year: 1982
platforms: [arcade]
links:
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Bagman_(video_game)", best: true, note: "мета, загрози, керування однією кнопкою з усіма діями, рахунок, порти, Super Bagman"}
  - {kind: other, url: "https://arcade-museum.com/Videogame/le-bagnard", note: "KLOV: синій бонусний мішок за стіною, половинна швидкість з мішком, вагонетки й поручні, бонус-таймер, 2 переслідувачі"}
  - {kind: other, url: "https://www.arcade-history.com/game/166/", note: "залізо (Z80, AY-8910, TMS5110 мова), порти й клони, рекорд"}
  - {kind: wiki, url: "https://fr.wikipedia.org/wiki/Le_Bagnard_(jeu_vidéo)", note: "FR: запозичення з Crazy Kong і Pac-Man, синтез мови"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Bagman+arcade+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 55
mechanics: [move-4dir, keyboard-controls, ladder-climb, gravity-fall, chase-player, touch-death, player-death, carrier-platform, item-pickup, collect-quota, destructible-blocks, event-points, time-bonus, score-records, attract-demo, sound-effects, +carry-object, +carry-slows, +drop-on-enemy, +stun-tool, +deposit-target, +moving-hazard, +hang-from-beam, +flip-screen-rooms, +speech-synth, +alternating-players]
proposes: ["+effect:drop", "+effect:deposit(a, target)", "+cond:below_on_ladder(b, a)", "+cond:carrying(a)", "+role:vehicle", "+role:deposit", "+ui:bonus-timer", "+card:carry-slows", "+card:drop-on-enemy", "+axis:control=one-button-context"]
author: opus
date: 2026-11-23
---

# Bagman — шахтар-каторжник тягає мішки з золотом нагору в тачку, ховаючись від охоронців на драбинах

## Суть
Аркада 1982 року від французької Valadon Automation: Bagman бігає шахтою з трьох екранів, підбирає мішки з грошима й несе їх угору до тачки на поверхні. Заважають двоє охоронців-переслідувачів, вагонетки й ліфти, що опускаються. Захист — кирка (оглушує охоронця) або мішок, скинутий на голову охоронцю, що лізе знизу тією самою драбиною. Усі дії — однією кнопкою, що означає «взяти / покласти / схопитись» залежно від місця.

## Поле і час
- Рівень = три екрани шахти, зʼєднані шахтними проходами й поверхнею (Wikipedia); KLOV описує поле як три екрани завширшки зі скролом (?). Видно лише поточний екран (`info: partial`).
- Платформи-штреки, драбини, ліфти, рейки вагонеток, поручні під стелею; гравітація — падіння між рівнями штреку (?).
- Real-time: охоронці й вагонетки рухаються постійно; бонус-таймер рівня спадає.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Bagman | player | життя (?) | рух 4 напрямки по штреках і драбинах; несе один предмет |
| Охоронець (cop / злий шахтар) | enemy | 2 на рівні | переслідує гравця; дотик → втрата життя; оглушується |
| Мішок з грошима (жовтий) | object | — | підібрати → нести; з мішком швидкість ×½ |
| Синій бонусний мішок | object | удвічі важчий, дорожчий | лежить за стіною, яку пробиває лише кирка |
| Тачка | container | на поверхні | приймає мішки; її можна підняти й переставити |
| Кирка | pickup | — | оглушує охоронця; пробиває стіну до синього мішка |
| Драбина | terrain | — | лізти вгору/вниз; мішок звідси скидається на охоронця нижче |
| Ліфт | terrain | їде вниз | везе гравця й допомагає втекти; ліфт, що опускається, — загроза |
| Вагонетка | hazard | рух по рейках | дотик → смерть; на неї можна стрибнути згори й їхати |
| Поручень під стелею | terrain | — | схопитися (навіть з мішком) і перечекати вагонетку; з нього зістрибнути на вагонетку |
| Стіна з бонусом | static | — | руйнується киркою |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(button)` → ЯКЩО `occupied(here, bag)` і руки вільні → ТО `carry(bag)`, `speed(player, ×0.5)`; повторно — `custom: «покласти мішок»`.
- КОЛИ `input(button)` → ЯКЩО `occupied(here, wheelbarrow)` і `has(player, bag)` → ТО `custom: «мішок у тачку»`, `score(bag)`.
- КОЛИ `input(button)` → ЯКЩО `occupied(here, pickaxe)` → ТО `pickup`/`custom: «покласти кирку»`.
- КОЛИ `contact(pickaxe, guard)` → ТО `stun(guard, n)`, `score(stun)`.
- КОЛИ `input(button)` на драбині → ЯКЩО `has(player, bag)` і `custom: «охоронець нижче на тій самій драбині»` → ТО `fall(bag)`, `stun(guard, n)`, `score(stun)`.
- КОЛИ `contact(pickaxe, bonus_wall)` → ТО `set_cell(wall, floor)` (відкрито синій мішок).
- КОЛИ `input(button)` під поручнем → ТО `custom: «схопитися / відпустити»`; висячи, вагонетка проходить знизу.
- КОЛИ `custom: «гравець відпустив поручень над вагонеткою»` → ТО `custom: «їде вагонеткою»`; `input(joystick)` → зістрибнути; наступний поручень — вийти.
- КОЛИ `contact(player, guard)` (не оглушеного) → ТО `lives(−1)`.
- КОЛИ `contact(player, cart)` (не з поручня) → ТО `lives(−1)`; ліфт, що опускається на гравця, — так само (?).
- КОЛИ `input(button)` біля тачки без мішка → ТО `custom: «підняти / поставити тачку»` (фан-ремейк: тачка нагорі драбини чи ліфта оглушує охоронця, що піднімається (?)).
- КОЛИ `custom: «горизонтальний крок»` → ТО `score(+n)`.
- КОЛИ `all_gone(bag)` (усі в тачці) → ТО `score(bonus_timer)`, `next_level` (?).
- Перемога: нема — нескінченний цикл рівнів. · Поразка: життя скінчились. · Рахунок: кожен горизонтальний крок, кожен мішок у тачці (синій дорожчий), кожне оглушення, залишок бонус-таймера.

## Керування і ввід
- 4-позиційний джойстик: ходьба, драбини, зістрибнути з вагонетки.
- Одна кнопка — контекстна: взяти/покласти мішок, взяти/покласти кирку, схопитися/відпустити поручень (і з мішком), покласти мішок у тачку, підняти/поставити тачку.
- 1–2 гравці по черзі.

## Вікна, меню, HUD
- `attract-demo` і заставка з мелодією «Turkey in the Straw»; синтезована мова (TMS5110).
- `game-screen`: поточний екран шахти; HUD — `score`, `hi-score`, `lives` (?), бонус-таймер (`timer-countdown`), номер гравця.
- `end-screen` / game over і `leaderboard` рекордів (?).
- Переходи: attract → (монета, старт) → game-screen ↔ сусідні екрани → (усі мішки) наступний рівень → (життя 0) game over.

## Фічі поза полем
- `operator-settings` (DIP) — кількість життів, бонусне життя (?).
- Чергування двох гравців; рекорд 6 840 850 (1983).
- Мова персонажа як звукова фішка.

## Варіації й родичі
- Super Bagman (1984): більші скрольні рівні, зброя в зброяра, порятунок вʼязня з підземелля за додаткове життя, дорожчі мішки, які важче нести.
- Клони й порти: Bagitman (C64, TRS-80 CoCo, 1983), Gilligan's Gold (Ocean, 1984; ПК 2022), Goldmine (Memotech MTX, 1983); бутлеги на платах Crazy Kong і Moon Cresta; реконструкція коду 2010; фан-ремейк «Bagman Comes Back».
- Родичі: [lode-runner](lode-runner.md) (золото, охоронці, драбини), [miner-2049er](miner-2049er.md) (шахта, ліфти), [space-panic](space-panic.md) (оглушити переслідувача), [mr-dos-castle](mr-dos-castle.md), [chuckie-egg](chuckie-egg.md).
- Осі варіацій: **як позбутися ворога** — оглушити інструментом / скинути предмет згори / впіймати в яму (Lode Runner) · **ноша** — без ваги / уповільнює (Bagman) · **мета** — зібрати все / донести до точки здачі (Bagman).

## Цікавинки для курсу
- «Нести предмет» зі штрафом швидкості й здачею в ціль — 🌳.
- Скинути предмет на ворога, що нижче на тій самій драбині, — 🥉 (перевірка вертикальної лінії й стану ворога).
- Контекстна одна кнопка (взяти/покласти/схопитися/їхати) — 🌳.
- Вагонетка-загроза, що стає транспортом, якщо сісти згори, + поручні — 🥉.
- Кілька екранів одного рівня з переходами між ними, вороги поза кадром — 🥈.
- Очки за кожен горизонтальний крок — ☘️.

## Мапа на каталог
- Є: `move-4dir`, `keyboard-controls` · `ladder-climb` · `gravity-fall` · `chase-player` · `touch-death`, `player-death` · `carrier-platform` (ліфт, вагонетка) · `item-pickup` · `collect-quota` (мішки в тачку) · `destructible-blocks` (стіна під кирку) · `event-points`, `time-bonus`, `score-records` · `attract-demo` · `sound-effects`.
- **Нема** → пропозиції карток:
  - `+carry-object` «Нести один предмет» · entities/interact · 🌳; `+carry-slows` «Ноша уповільнює» · entities/move · ☘️.
  - `+deposit-target` «Здати предмет у точку» · game-logic/win · ☘️.
  - `+drop-on-enemy` «Скинути предмет на ворога знизу» · entities/combat · 🌳.
  - `+stun-tool` «Інструмент оглушує ворога» · entities/combat · ☘️.
  - `+moving-hazard` «Вагонетка: рухома загроза, що стає транспортом» · entities/move · 🌳.
  - `+hang-from-beam` «Повиснути на поручні» · entities/move · 🌳.
  - `+flip-screen-rooms` «Рівень з кількох екранів» · levels · 🌳.
  - `+speech-synth` «Голос персонажа» · audio · ☘️; `+alternating-players` «Двоє гравців по черзі» · game-logic/opponent · ☘️.

## Пропозиції до словників
- `+effect:drop` — покласти/скинути ношу (пара до `carry`); `+effect:deposit(a, target)` — здати ношу в ціль.
- `+cond:below_on_ladder(b, a)` — B нижче A на тій самій драбині; `+cond:carrying(a)` — A щось несе.
- `+role:vehicle` — транспорт, що везе гравця й водночас убиває при зіткненні; `+role:deposit` — точка здачі (тачка).
- `+ui:bonus-timer` — бонус, що спадає з часом.
- `+card:carry-slows`, `+card:drop-on-enemy`.
- `+axis:control=one-button-context` — одна кнопка з контекстними діями.

## Джерела
- ⭐ [Wikipedia: Bagman](https://en.wikipedia.org/wiki/Bagman_(video_game)) — мета, загрози (охоронці, вагонетки, ліфти), кирка й скидання мішка, три екрани, повний перелік дій кнопки, нарахування очок, видавці, порти, Super Bagman.
- [KLOV: Le Bagnard](https://arcade-museum.com/Videogame/le-bagnard) — синій мішок за стіною, ×½ швидкості з мішком, поручні й вагонетки, ліфти для втечі, бонус-таймер, 2 переслідувачі, чергування гравців.
- [Arcade History #166](https://www.arcade-history.com/game/166/) — залізо, порти, бутлеги, рекорд, мелодія.
- [Wikipedia FR](https://fr.wikipedia.org/wiki/Le_Bagnard_(jeu_vidéo)) — дизайн рівнів з Crazy Kong, логіка погоні з Pac-Man, TMS5110.

## Непевне
- (?) Три екрани з переходами (Wikipedia) чи один скрольний рівень (KLOV).
- (?) Кількість життів, бонусне життя, точні очки за крок/мішок/оглушення — не бачив.
- (?) Чи вбиває ліфт, що опускається, і чи можна з мішком лізти драбиною.
- (?) Що відбувається, коли всі мішки здано (новий рівень чи нова розкладка).
- (?) Тачка, що оглушує охоронця згори, — з фан-ремейку, не з оригіналу.
- (?) Чи гра справді на клітинній логіці (рівні з плиток Crazy Kong — так, рух гравця — піксельний).
