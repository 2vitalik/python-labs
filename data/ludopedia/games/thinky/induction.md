---
title: Induction
slug: induction
aka: []
family: thinky
also: []
klass: avatar
axes:
  field: 3d
  time: realtime
  opponent: none
  info: full
  random: none
  goal: state
year: 2017
platforms: [Windows, macOS, Linux, Switch]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/381890/Induction/", best: true, note: "трейлер і опис: 50+ пазлів, дії в кількох таймлайнах, парадоксальні петлі часу"}
  - {kind: itch, url: "https://bryangale.itch.io/induction", note: "те саме + фічі: хореографія кількох таймлайнів, адаптивний саундтрек"}
  - {kind: official, url: "http://www.inductiongame.com", note: "сайт: платформи, пресkit"}
  - {kind: other, url: "https://fingerguns.net/reviews/2021/08/04/induction-review-switch-time-bending-brain-breaking/", note: "найдокладніший огляд механіки: перекат, запис від старту, A — відтворити, Y — рестарт, шифти — перемотка"}
  - {kind: other, url: "https://www.gamingonlinux.com/2015/06/induction-is-an-upcoming-time-travel-and-paradox-puzzler-that-will-strain-your-brain", note: "розщеплення таймлайну, керування новою копією, «усі куби мусять повернутися до точки розщеплення»"}
  - {kind: other, url: "https://indiegameenthusiast.blogspot.com/2015/06/the-watchlist-induction.html", note: "уступи заввишки з куб, SHIFT — керувати минулим «я», новий часовий цикл"}
  - {kind: other, url: "https://www.nintendoworldreport.com/review/58036/induction-switch-review", note: "копія іншого кольору; перемикачі, плитки, мости скидаються; циліндри на перемикачах"}
  - {kind: other, url: "https://www.killscreen.com/induction-like-gorgeous-time-warping-trip-through-monument-valley/", note: "інтервʼю: курка-яйце пазли, ізометрія в дусі Edge"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Induction+Bryan+Gale+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 45
mechanics: [move-4dir, height-levels, push-object, button-toggle, reach-exit, restart-level, rewind, level-select, keyboard-controls, background-music, +time-clone-replay, +timeline-branching, +paradox-check, +roll-block, +step-climb-1, +pressure-plate, +bridge-cell, +crumble-floor, +fast-forward, +world-reset-on-time-travel, +control-past-self, +optional-challenges]
proposes: ["+trigger:time_travel", "+cond:paradox", "+effect:replay", "+effect:possess", "+card:world-reset-on-time-travel", "+card:control-past-self", "+axis:undo"]
author: opus
date: 2026-11-23
---

# Induction — куб, що співпрацює зі своїми минулими «я»: розщеплюй час і будуй петлі без парадоксу

## Суть
Абстрактний пазл про подорожі в часі: гравець котить куб по ізометричних платформах до цілі. Кожна дія від старту рівня записується; натиснувши кнопку, гравець повертає світ на початок, а минуле «я» (копія іншого кольору) повторює записане, поки теперішній куб діє далі. Розвʼязок майже завжди вимагає кількох кубів одночасно: один тримає перемикач, інший іде мостом. Пізніше можна перебрати керування минулим «я» і створити парадоксальну петлю, де минуле й майбутнє залежать одне від одного.

## Поле і час
- Невеликі ізометричні рівні з кубів і плит на кількох ярусах; куб вилазить лише на уступ заввишки з себе — фактично 3D-сітка клітин з висотою.
- Час реальний: записуються перекати, натискання і кожна секунда простою, тож важить і порядок, і таймінг (встигнути на міст, доки перемикач не перемкнуто).
- Один рівень — кілька одночасних таймлайнів: теперішній куб і копії, що відтворюють записи.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Куб | player | колір | перекочується на 1 клітину; вилазить на уступ своєї висоти |
| Минуле «я» | ally | запис дій від старту | повторює записане: перекати, натискання, паузи |
| Платформа | terrain | висота | по ній котиться куб |
| Уступ | static | висота 1 | прохідний угору лише на висоту куба |
| Перемикач | switch | тримати / одноразовий | вмикає або вимикає міст, відкриває чи закриває шлях |
| Міст | gate | є / нема | зʼявляється або зникає залежно від перемикача |
| Ламкий міст / плитка | terrain | цілий / зламаний | руйнується після дотику куба |
| Циліндр | object | — | штовхається; на перемикачі тримає його натиснутим |
| Ціль | static | — | клітина, куди треба докотити куб |
| Ключі, сенсори | switch | вид | ще способи вмикати мости (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` і `custom: «уступ попереду не вищий за куб»` → ТО `move(cube, dir)`, `rotate(cube, 90)` (перекат).
- КОЛИ `tick` → ТО `custom: «до запису таймлайну додається поточна дія або простій»`.
- КОЛИ `input(time_travel)` → ТО `custom: «час рівня повертається до старту; перемикачі, мости, плитки й обʼєкти — у початковий стан; теперішній куб лишається, де стоїть»`, `spawn(past_self)`.
- КОЛИ `tick` → ТО `custom: «кожне минуле «я» виконує наступну записану дію»`.
- КОЛИ `input(take_control)` → ТО `custom: «гравець керує минулим «я» в поточному таймлайні; його запис від цієї миті переписується — новий часовий цикл, а старий таймлайн стирається»`.
- КОЛИ `enter(cube|past_self|cylinder, switch)` → ТО `set_state(bridge, on)`; КОЛИ `leave(…, switch)` → ТО `set_state(bridge, off)` (для перемикачів, що тримаються).
- КОЛИ `custom: «циліндр стоїть / не стоїть на своєму місці»` → ТО `set_state(bridge_a, on)` / `set_state(bridge_b, on)` — два мости, які не стоять разом без допомоги минулого «я».
- КОЛИ `contact(cube, cylinder)` → ЯКЩО `free(cell_behind)` → ТО `push`; інакше `block`.
- КОЛИ `leave(cube, fragile_bridge)` → ТО `set_cell(fragile_bridge, void)` (?).
- КОЛИ `custom: «минуле «я» не може виконати записану дію (шлях перекрито)»` → ТО `custom: «парадокс: кольори рівня змінюються; лікування — перемотка назад або рестарт»`.
- КОЛИ `enter(cube, goal)` → ЯКЩО `custom: «нема парадоксу: кожен куб може дійти до точки, де розщепився його таймлайн»` → ТО `win`, `window(level-select)`.
- КОЛИ `input(rewind|fast_forward)` → ТО `custom: «перемотати час назад / вперед»` без штрафу; КОЛИ `input(restart)` → ТО `restart`.
- Перемога: куб на цілі в несуперечливій історії. · Поразка: нема — парадокс лише блокує завершення. · Рахунку нема.

## Керування і ввід
- Клавіатура або геймпад: напрямки — перекат куба.
- Switch: A — відтворити минуле «я» (подорож у часі); Y — миттєвий рестарт; шифти — перемотка назад і вперед.
- ПК: SHIFT — перебрати керування минулим «я» (прев'ю 2015, IGE); решта клавіш (?).

## Вікна, меню, HUD
- `level-select`: головний шлях пазлів і бічні відгалуження; пройдений пазл повертає сюди (прев'ю Kill Screen).
- `game-screen`: ізометричний рівень, куби різних кольорів; HUD мінімальний; парадокс показано зміною кольорової гами рівня.
- `settings-window`: звук, мова (EN, ES, IT, JA, RU) (?).
- Туторіалу нема: кожен пазл вводить нову частину логіки без тексту.
- Переходи: level-select → рівень → (ціль без парадоксу) level-select.

## Фічі поза полем
- 50+ пазлів (Nintendo Life — 56): основний шлях + необовʼязкові складніші відгалуження.
- `rewind` + `fast-forward` по записаному часу, `restart-level`; undo як окремої дії нема — його роль грає перемотка.
- `achievements` і `cloud-save` (Steam); адаптивний ембієнт-саундтрек Tim Shiel — музика наростає на розвʼязку.

## Варіації й родичі
- Корпус: `games/thinky/loophole.md` (минулі «я» повторюють записане), `games/thinky/causality.md` (`+paradox-check`), `games/thinky/meet-me-at-noon.md`, `games/thinky/another-clone.md`, `games/thinky/entwined-time.md`; поза корпусом — The Misadventures of P.B. Winterbottom, Cursor\*10.
- Перекат куба по ізометричних ярусах — як у Edge (згадує Kill Screen).
- **Осі варіацій «час-клонів»:** копія повторює запис від старту (Induction) / від моменту виклику; світ при подорожі — скидається (Induction) / ні; парадокс — заборонено й блокує перемогу / дозволено; керування копією — ніколи / можна перебрати (Induction); час — покроковий / реальний (Induction).

## Цікавинки для курсу
- Запис дій з тайм-кодом і відтворення копією паралельно з живим гравцем — 🥉.
- Скидання світу до старту при кожній подорожі + детермінізм, щоб копії повторювали те саме — 🥈.
- Перевірка парадоксу: копія не може виконати записаний хід → стан «парадокс» — 🥈.
- Перебрати керування минулим «я» і переписати його запис від цієї миті (дерево таймлайнів) — 🥇.
- Перекат куба з підйомом на уступ висоти 1 — 🌳.
- Міст, що існує, лише поки натиснуто перемикач (тримає циліндр або копія) — ☘️.

## Мапа на каталог
- Є: `move-4dir` ↔ перекат; `height-levels` ↔ яруси й уступи; `push-object` ↔ циліндри; `button-toggle` ↔ перемикач → міст; `reach-exit` ↔ ціль; `rewind` + `restart-level` ↔ перемотка й рестарт; `level-select` ↔ карта пазлів; `keyboard-controls`; `background-music`.
- Уже пропоновані в корпусі: `+time-clone-replay` (Loophole), `+paradox-check` (Causality), `+timeline-branching`, `+roll-block`, `+step-climb-1`, `+pressure-plate`, `+bridge-cell`, `+crumble-floor`, `+fast-forward`, `+optional-challenges`.
- **Нема** → пропозиції карток:
  - `+world-reset-on-time-travel` «Подорож у часі скидає світ, але не теперішнього гравця» · game-logic/history · 🥈.
  - `+control-past-self` «Перебрати керування копією і переписати її запис» · entities/interact · 🥇.

## Пропозиції до словників
- `+trigger:time_travel` — гравець запустив подорож до старту (подія, після якої зʼявляється копія).
- `+cond:paradox` — копія не може виконати записану дію.
- `+effect:replay` — сутність виконує наступну дію зі свого запису.
- `+effect:possess` — гравець бере керування іншою своєю копією.
- `+card:world-reset-on-time-travel`, `+card:control-past-self` — див. «Мапа на каталог».
- `+axis:undo` — `rewind`: перемотка записаного часу замість undo.

## Джерела
- ⭐ [Steam: Induction](https://store.steampowered.com/app/381890/Induction/) — трейлер, опис (50+ пазлів, кілька таймлайнів, парадоксальні петлі), реліз 7.02.2017, Windows/macOS/Linux.
- [Finger Guns: огляд Switch](https://fingerguns.net/reviews/2021/08/04/induction-review-switch-time-bending-brain-breaking/) — перекат, уступи, запис від старту, A/Y/шифти, перемикачі, ламкі мости, блоки, «неможливо одним кубом».
- [GamingOnLinux (2015)](https://www.gamingonlinux.com/2015/06/induction-is-an-upcoming-time-travel-and-paradox-puzzler-that-will-strain-your-brain) — розщеплення таймлайну, керування копією, умова повернення до точки розщеплення, ключі й сенсори.
- [Indie Game Enthusiast (2015)](https://indiegameenthusiast.blogspot.com/2015/06/the-watchlist-induction.html) — уступи висотою з куб, SHIFT, новий цикл і стертий таймлайн.
- [Nintendo World Report](https://www.nintendoworldreport.com/review/58036/induction-switch-review) — копія іншого кольору, скидання перемикачів і мостів, циліндри на перемикачах, таймінг.
- [COGconnected](https://cogconnected.com/?p=140997) — парадокс змінює кольорову схему; міст зникає, коли зійти з перемикача.
- [Kill Screen](https://www.killscreen.com/induction-like-gorgeous-time-warping-trip-through-monument-valley/) — курка-яйце пазли, повернення на вибір рівня.
- [itch.io](https://bryangale.itch.io/induction) · [офіційний сайт](http://www.inductiongame.com).
- YouTube: [пошук «Induction Bryan Gale gameplay»](https://www.youtube.com/results?search_query=Induction+Bryan+Gale+gameplay).

## Непевне
- (?) Чи падіння з краю можливе і що тоді (смерть / блок руху) — джерела мовчать.
- (?) Точний механізм парадоксу: «змінюється кольорова схема» (COGconnected) vs «треба рестарт» (Finger Guns) vs «усі куби мусять повернутися до точки розщеплення» (GOL, 2015) — можливо, правило змінилось між прев'ю й релізом.
- (?) Ламкий міст руйнується від дотику чи після сходження; ключі й сенсори (GOL) — у релізі (?).
- (?) Клавіші ПК (SHIFT — з прев'ю 2015); чи є обмеження кількості копій.
- (?) `field: 3d` — ізометричні яруси з уступами; точніше може бути `iso` + висота клітини.
