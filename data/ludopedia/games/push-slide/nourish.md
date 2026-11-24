---
title: Nourish
slug: nourish
aka: []
family: push-slide
also: [thinky]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2022
platforms: [web]
links:
  - {kind: itch, url: "https://chambers.itch.io/nourish", best: true, note: "грати в браузері; PuzzleScript, Pedro Câmara (chambers), рейтинг 4,8 з 37"}
  - {kind: other, url: "https://html-classic.itch.zone/html/7890020/index.html", note: "HTML-експорт PuzzleScript: повний сирець (обʼєкти, правила води, тексти табличок, рівні)"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Nourish+puzzlescript+capybara+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 70
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, fill-hole, cell-transform, all-on-targets, reach-exit, undo-unlimited, restart-level, sequential-levels, coverage-area, +fixed-direction-emitter, +water-network, +drain-when-cut, +skipping-stone, +sink-in-water, +bridge-cell, +watered-growth-blocks, +story-chapters, +signs-comments, +door-opens-when-done, +ending-cutscene]
proposes: ["+card:fixed-direction-emitter", "+card:water-network", "+card:drain-when-cut", "+card:skipping-stone", "+card:watered-growth-blocks", "+card:door-opens-when-done"]
author: opus
date: 2026-11-23
---

# Nourish — капібара штовхає лійки, що поливають клітину перед собою: розцвіти бруньки, виростити плоди й наповни ями водою

## Суть
Затишна PuzzleScript-головоломка (Pedro Câmara): рожева капібара доглядає сад кімната за кімнатою. Лійки нерухомо дивляться в один бік і щоходу поливають сусідню клітину в цьому напрямку; капібара лише штовхає їх і ящики. Політа брунька стає квіткою, що **сама стає перешкодою**; політе насіння — плодом-серцем, який треба доштовхати в гніздо. Полита яма стає ставком, вода розтікається всіма зʼєднаними ямами й поливає бруньки на березі, а без лійки висихає. Гра «розмовляє» з гравцем табличками: девʼять розділів (квіти, плоди, ящики, ящики з насінням, ями, «жабка» по воді, затоплення, мости, фінал) і фінал на пляжі.

## Поле і час
- Квадратна сітка; кімната — окремий рівень із дверима, що відчиняються, коли сад виконано. Кілька десятків кімнат (≈56 мап у сирці без закоментованих чернеток).
- Шари: фон/декор · нижній (брунька, насіння, гніздо, яма / ставок / міст / засипана яма, кінець рівня) · струмінь лійки · твердий шар (капібара, стіни, двері, ящики, лійки, плоди, квітки, таблички).
- Покроково: хід = крок капібари; поливання, розтікання й висихання води рахуються в кінці ходу (`late`); «жабка» ящика по воді — кадрами `again` (0,09 с).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Капібара | player | — | рух 4 напрямки; штовхає 1 предмет; не входить у яму й ставок |
| Лійка | object | напрям ←→↑↓ (сталий) | штовхається; щоходу поливає 1 клітину перед собою |
| Струмінь | projectile | 1 клітина | живе один хід; гасне на твердому |
| Ящик | object | — | штовхається; засипає яму; «стрибає» по воді |
| Ящик з насінням | object | — | як ящик; полили → стає плодом |
| Насіння | terrain | лежить на підлозі | полили → стає плодом (якщо на ньому нічого) |
| Плід-серце | object | — | штовхається; у гнізді «світиться» |
| Гніздо-серце | zone | — | ціль для плоду |
| Брунька | terrain | — | полили (струменем або з сусіднього ставка) → квітка; на неї можна стати |
| Квітка | static | — | тверда перешкода назавжди |
| Брунька-табличка | terrain | — | полили → табличка |
| Табличка | static | текст | штовхнути — повідомлення гри; має бути прочитана |
| Яма | hazard | — | непрохідна для капібари; предмет у ній — засипає |
| Ставок | terrain | — | полита яма; вода тримається, поки звʼязана з лійкою |
| Міст | terrain | горизонт./верт. | по ньому ходять; вода тече під ним |
| Засипана яма | terrain | — | звичайна підлога |
| Двері | gate | закриті / відчинені | відчиняються, коли виконано все; під ними кінець рівня |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` і `not cell(next_cell, hole|pond)` → ТО `move(capybara, dir)`; інакше `block`.
- КОЛИ `contact(capybara, pushable)` → ЯКЩО `free(cell_behind)` → ТО `push`; інакше `block` (ланцюгом не штовхає).
- КОЛИ `tick` → ЯКЩО `not cell(waterer, hole)` → ТО `spawn_at(spray, cell_in_front(waterer))`; ЯКЩО там тверде → ТО струмінь зникає.
- КОЛИ `contact(spray, bud)` → ЯКЩО `not occupied(bud_cell, solid)` → ТО `transform(bud, flower)` — квітка тверда.
- КОЛИ `contact(spray, seed|seed_crate)` → ТО `transform(seed, heart_fruit)`.
- КОЛИ `contact(spray, sign_bud)` → ТО `transform(sign_bud, sign)`.
- КОЛИ `contact(spray, hole)` → ТО `set_cell(hole, pond)`, `fill(connected_holes_and_bridges)` — вода розтікається всією звʼязною мережею ям і мостів.
- КОЛИ `tick` → ЯКЩО `not connected(pond, spray)` → ТО `set_cell(pond, hole)` — ставок без живої лійки висихає.
- КОЛИ `adjacent(pond, bud|sign_bud)` → ТО `transform(bud, flower)` — ставок поливає берег.
- КОЛИ `enter(pushable, hole)` → ТО `disappear_a`, `set_cell(hole, filled_hole)`.
- КОЛИ `enter(pushable, pond)` → ТО `slide(pushable, dir)` по воді, доки наступна клітина — ставок; на суші — стоп.
- КОЛИ `blocked(pushable)` → ЯКЩО `cell(pushable_cell, pond)` → ТО `disappear_a`, `set_cell(pond, filled_hole)` — предмет тоне й засипає цю клітину.
- КОЛИ `enter(heart_fruit, nest)` → ТО `set_state(heart_fruit, lit)`.
- КОЛИ `contact(capybara, sign)` → ТО `message(sign_text)`, `set_state(sign, read)`.
- КОЛИ `settled` → ЯКЩО `count(bud|sign_bud, ==, 0)` і `all_on(heart_fruit, nest)` і всі таблички прочитано → ТО `set_state(door, open)`; інакше `set_state(door, closed)`.
- КОЛИ `enter(capybara, level_end)` → ТО `win`, `next_level`.
- Фінал: на пляжі капібара перестрибує 7 хвиль (`custom: «анімація стрибків»`) і гра прощається серією повідомлень.
- Перемога: усі бруньки політі, усі гнізда з плодами, таблички прочитано, капібара у дверях. · Поразки нема (у яму не впасти — «easy mode» у сирці). · Рахунку нема.

## Керування і ввід
- Стрілки/WASD — крок; Z — undo; R — рестарт (стандарт PuzzleScript; на сторінці itch керування не вказано).
- Кнопки дії нема: усе робиться кроками й поштовхами; табличку читають, штовхнувши її.

## Вікна, меню, HUD
- `main-menu` (стандарт PuzzleScript): Start / Continue.
- `game-screen`: кімната з декором, двері; HUD нема — стан видно на полі (бруньки, світні плоди, відчинені двері).
- `dialogue-window`: повідомлення табличок («Chapter 5: HOLES!…»), текстові екрани рушія.
- `end-screen`: «Thank you, player… THE END.» після стрибків через хвилі.
- Переходи: main-menu → game-screen → (капібара у дверях) наступна кімната → … → пляж → end-screen.

## Фічі поза полем
- `levels-sequential` розділами (`story-chapters`): Intro, 1 Flowers, 2 Fruit, 3 Boxes, 4 Fruit boxes, 5 Holes, 6 Skipping, 7 Sinking, 8 Bridges, 9 Finale.
- `undo` без ліміту, `restart-level`, `continue`.
- Наратив «гра, що говорить» — таблички, обовʼязкові до прочитання (двері не відчиняться).
- Нема вибору рівня, підказок, редактора.

## Варіації й родичі
- Родичі: `bunnys-flowers` (Sokoban про сад), `kikos-apple-adventure` (ковзання по морю), `kwirk` (ящик засипає яму), `sokoban`.
- Осі варіацій:
  - **джерело ефекту**: лійка зі сталим напрямком, що діє лише на 1 клітину (Nourish) / розприскувач по колу (`coverage-area`) / промінь до упору (лазери `connect-rotate`);
  - **що робить ефект із ціллю**: брунька → тверда квітка (Nourish) / ціль лишається прохідною;
  - **вода**: розтікається звʼязною мережею й висихає без джерела (Nourish) / рівень води як стан клітини / вода статична;
  - **предмет на воді**: «жабка» до берега, тоне при упорі (Nourish) / пливе як пліт / тоне одразу.

## Цікавинки для курсу
- Sokoban-ядро + ящик засипає яму — ☘️.
- Лійка: штовхний обʼєкт зі сталим напрямком, що щоходу діє на клітину перед собою — 🌳.
- Вода: flood fill від струменя по ямах і мостах + висихання частин, що втратили звʼязок із лійкою — 🥉 (BFS щоходу, два проходи).
- «Жабка» по воді й затоплення при упорі — 🌳.
- Двері, що перевіряють кілька умов рівня щоходу (бруньки, гнізда, таблички) — ☘️.
- Політа брунька стає перешкодою — порядок поливання важить; розвʼязувач BFS — 🥈.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object`; `impassable-cells`; `fill-hole` ↔ ящик/лійка в ямі; `cell-transform` ↔ брунька → квітка, насіння → плід; `all-on-targets` ↔ плоди в гніздах; `reach-exit` ↔ двері; `undo-unlimited`, `restart-level`, `sequential-levels`; `coverage-area` ↔ лійка (зона 1 клітина, напрямлена).
- **Нема** → пропозиції карток:
  - `+fixed-direction-emitter` «Штовхний обʼєкт діє на клітину в сталому напрямку» · entities/interact · 🌳.
  - `+water-network` (уже пропонована) — вода заповнює звʼязну мережу ям.
  - `+drain-when-cut` «Вода висихає без звʼязку з джерелом» · entities/state · 🥉.
  - `+skipping-stone` (уже пропонована) — предмет «стрибає» по воді до берега.
  - `+sink-in-water` (уже пропонована) — упершись на воді, тоне й засипає клітину.
  - `+bridge-cell` (уже пропонована) — міст над ямою, вода під ним.
  - `+watered-growth-blocks` «Виконана ціль стає перешкодою» · entities/legality · 🌳.
  - `+door-opens-when-done` «Двері рівня відчиняються, коли виконано всі умови» · game-logic/win · ☘️.
  - `+story-chapters`, `+signs-comments` (уже пропоновані) — розділи й таблички-оповідач.
  - `+ending-cutscene` — фінальна анімація з хвилями.

## Пропозиції до словників
- Нових слів у реченнях не знадобилось: `fill`, `slide`, `connected`, `settled` уже є в словниках.
- `+card:fixed-direction-emitter`, `+card:water-network`, `+card:drain-when-cut`, `+card:skipping-stone`, `+card:watered-growth-blocks`, `+card:door-opens-when-done` — див. «Мапа на каталог».

## Джерела
- ⭐ [itch.io: Nourish](https://chambers.itch.io/nourish) — «A pleasant puzzle, chill and wholesome as a capybara taking care of a garden», Made with PuzzleScript, HTML5, оновлення 06/09/22 і 10/05/23.
- [HTML-експорт гри](https://html-classic.itch.zone/html/7890020/index.html) — сирець: шари, правила поштовху, струменя, води (розтікання, висихання, «жабка», затоплення), умови дверей і перемоги, тексти табличок і розділів, фінал на пляжі.
- YouTube: пошук «Nourish puzzlescript capybara gameplay».

## Непевне
- (?) Рік: перша дата на itch — оновлення 06/09/22; дату публікації не бачив.
- (?) Керування — стандарт PuzzleScript; на сторінці не вказано.
- (?) Мости: у сирці нема правил напрямку для капібари на мосту — ходити, схоже, можна в усі боки; чи предмет зупиняється на мосту посеред «жабки» — з логіки правил, у грі не перевіряв.
- (?) Число кімнат (≈56) — підрахунок мап у сирці, без закоментованих чернеток; фінальна мапа пляжу теж серед них.
