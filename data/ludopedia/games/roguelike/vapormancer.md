---
title: Vapormancer
slug: vapormancer
aka: []
family: roguelike
also: [thinky]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: score
year: 2025
platforms: [web (HTML5, itch.io)]
links:
  - {kind: itch, url: "https://hazelstorm.itch.io/vapormancer", best: true, note: "грати в браузері; опис «open-ended resource optimization puzzle», коментарі з рахунками й описом flip-flop"}
  - {kind: other, url: "https://html-classic.itch.zone/html/16031614/index.html", note: "сам HTML5-білд (Godot 4.5); сирці правил — у index.pck (скрипти model/game.gd, events/*.gd)"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Vapormancer+Hazelstorm", note: "пошук; геймплей"}
stage: v1
coverage: 85
mechanics: [move-4dir, cell-click, keyboard-controls, path-preview, hover-highlight, hp-damage, key-and-door, destructible-blocks, item-pickup, inventory, inventory-items, impassable-cells, reach-exit, event-points, undo-redo, undo-unlimited, redo, restart-level, save-multi-slot, state-string, game-screen, tutorial-window, sound-effects, background-music, volume-control, music-toggle, +deterministic-combat, +damage-preview, +signed-polarity-stat, +stat-gate, +stack-multiplier, +click-to-path, +shield-first-hits, +flat-armor, +adaptive-music, +move-history, +fight-refusal]
proposes: ["+effect:fight", "+effect:stat(a, ±n)", "+cond:can_win_fight", "+cond:stat_sign(mag, >0|<0)", "+role:stack-marker", "+ui:damage-preview", "+ui:help-delta", "+ui:tooltip-panel", "+feature:save-export-import", "+feature:adaptive-music", "+feature:move-history", "+card:signed-polarity-stat", "+card:stat-gate", "+card:stack-multiplier", "+axis:session=single-map"]
author: opus
date: 2026-11-23
---

# Vapormancer — однокімнатна Magic Tower, де стат магії — одне число зі знаком: Вода «+», Вогонь «−»

## Суть
Маг Ewyn ходить по одній великій мапі 37×27, бʼється з нерухомими монстрами за детермінованою формулою, збирає зілля, ключі й предмети і має дійти до клітини Goal. Головна ідея — **MAG як одне знакове число**: зілля Води додає +1, зілля Вогню віднімає 1, тож вони гасять одне одного («flip-flop» замість простого росту атаки/захисту). Водяних ворогів бʼє лише Вогняна MAG, вогняних — лише Водяна, а «Steam» додається проти всіх. Рахунок на фініші = HP + |MAG| + 10×Steam, тож гра — відкрита оптимізація маршруту (гравці порівнюють рахунки 1300–2165). Зроблено для адвент-календаря пазлів «Confounding Calendar» 2025.

## Поле і час
- Одна мапа 37×27 клітин (`level_size` у коді), уся видима; рівнів-поверхів нема — одна «вежа» розкладена в кімнату.
- Покроково: хід = один «turn» (переміщення + одна взаємодія); вороги не рухаються й не діють поза боєм. Часу нема.
- Клітина — стек тайлів: стіна, замок, ворог, предмет, ворота, Goal, гравець; поверх ворога чи предмета може стояти мітка-множник `x2…x99`.
- Коментатор пише, що можна «вийти за межі поля» (?) — у коді перевірка межі по `y` має `>` замість `>=`.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Ewyn | player | HP 50, MAG 0, Steam 1, DEF 0 на старті | рух 4 напрямки або клік-шлях; входить у клітину цілі після взаємодії |
| Slime | enemy | тип Water; база HP 45, ATK 2 | стоїть; вразливий до Fire MAG |
| Water Sprite | enemy | тип Water; HP 3, ATK 3 | стоїть; з S Lantern дає +10 Water за перемогу |
| Fireball | enemy | тип Fire; HP 10, ATK 9 | стоїть; вразливий до Water MAG |
| Fire Sprite | enemy | тип Fire; HP 3, ATK 3 | стоїть; з S Lantern дає +10 Fire |
| Whirlwind | enemy | тип Steam; HP 20, ATK 2 | стоїть; бʼється лише Steam |
| Мітка множника x2/x3/x5/x10/x20/x30/x50/x99 | custom (stack-marker) | stacks | множить HP і ATK ворога або ефект предмета |
| H Potion | pickup | +10 HP | діє одразу |
| W Potion / F Potion | pickup | MAG +1 / −1 | діє одразу; гасять одне одного |
| S Potion | pickup | +5 HP, +1 Steam | діє одразу; Steam ×2 за S Orb |
| DEF-зілля | pickup | +DEF (?) | діє одразу |
| Key | pickup | зберігається | витрачається на Lock |
| Lock | gate | locked | непрохідний; ключ відкриває |
| Wall | static | — | непрохідна; Pickaxe руйнує |
| Pickaxe | pickup | зберігається | витрачається на одну стіну |
| Shield | pickup | shield 1 за штуку, пасивний | гасить перші N ударів кожного ворога |
| Armor | pickup | armor 1 за штуку, пасивний | −1 шкоди з кожного удару ворога |
| S Orb | pickup | пасивний | подвоює приріст Steam |
| S Lantern | pickup | пасивний | перемога над Sprite → +10×stacks MAG того ж типу |
| Double Scroll | pickup | у руці, «On Use» | MAG ×2 |
| Swap Scroll | pickup | у руці, «On Use» | MAG ×(−1): Вода ↔ Вогонь |
| Water Gate / Fire Gate | gate | знак MAG | прохідні лише при MAG > 0 / MAG < 0 |
| Goal | static | — | стати → перемога і підсумок рахунку |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(click, cell)` → ЯКЩО `path_exists(player, cell)` (A*, 4 напрямки, крізь вільні клітини; ціль може бути непрохідною) → ТО `move(player, cell)` уздовж шляху; інакше `sound(nuhuh)`.
- КОЛИ `input(dir)` → ТО те саме для сусідньої клітини.
- Сила удару гравця: проти Water — `Steam + max(0, −MAG)`; проти Fire — `Steam + max(0, MAG)`; проти Steam — `Steam`.
- Кількість ударів ворога: `turns = (HP_ворога − 1) div удар_гравця` (гравець бʼє першим); удар 0 → бій неможливий.
- Шкода за бій: `max(0, turns − Σshield) × max(0, ATK_ворога − (DEF + Σarmor))`; HP і ATK ворога — база × stacks.
- КОЛИ `contact(player, enemy)` → ЯКЩО `custom: «шкода < HP»` → ТО `custom: «бій»`, `hp(player, −шкода)`, `disappear_b`, `move(player, cell)`; інакше `block` — програти бій неможливо, гра його просто не дозволяє.
- КОЛИ `died(water_sprite|fire_sprite)` → ЯКЩО `has(player, s_lantern)` → ТО `counter(MAG, ±10×stacks)` (Вода +, Вогонь −).
- КОЛИ `contact(player, potion)` → ТО `disappear_b`, `hp(player, +n)` / `counter(MAG, ±n)` / `counter(Steam, +n)` (×2, якщо `has(player, s_orb)`) / `counter(DEF, +n)`; усе × stacks.
- КОЛИ `contact(player, key|pickaxe|shield|armor|orb|lantern|scroll)` → ТО `pickup` у слот інвентаря (однакові складаються в один слот зі stacks).
- КОЛИ `contact(player, lock)` → ЯКЩО `has(player, key)` → ТО `take(player, key)`, `unlock(lock)`, `move`; інакше `block`.
- КОЛИ `contact(player, wall)` → ЯКЩО `has(player, pickaxe)` → ТО `take(player, pickaxe)`, `set_cell(wall, floor)`, `move`; інакше `block`.
- КОЛИ `enter(player, water_gate)` → ЯКЩО `custom: «MAG > 0»` → ТО `move`; інакше `block` (Fire Gate — `MAG < 0`). Та сама перевірка робить ворота «стіною» для пошуку шляху.
- КОЛИ `input(click, inventory_slot)` → ЯКЩО `custom: «предмет не пасивний»` → ТО `use`, `take`, `custom: «MAG ×2»` (Double) або `custom: «MAG ×(−1)»` (Swap).
- КОЛИ `enter(player, goal)` → ТО `win`, `message(«HP ×1 + MAG ×1 + Steam ×10 = Final Score»)`.
- КОЛИ `input(undo|redo|restart)` → ТО `undo` / `custom: «redo»` / `restart` — без ліміту, зі стеку подій.
- Перемога: стати на Goal. · Поразка: нема (смертельний бій заборонено), лише глухий кут → undo. · Рахунок: HP + |MAG| + 10×Steam.

## Керування і ввід
- Клік по клітині — іти найкоротшим шляхом і взаємодіяти з ціллю; WASD/стрілки — крок; клік по предмету в інвентарі — використати.
- Z — undo, Y — redo (утримання — автоповтор, що прискорюється), R — рестарт, Ctrl — показати історію ходів.
- U/J, I/K, O/L — гучність master/музики/SFX; кнопка mute.
- Наведення на будь-що — опис у панелі праворуч угорі (`tooltip`), стрілка шляху й курсор цілі (`path-preview`).

## Вікна, меню, HUD
- `tutorial-window` при першому запуску: «наведіть курсор на текст угорі праворуч»; закривається кнопкою.
- `game-screen`: мапа 37×27; HUD — `hp-bar` як текст «HP», MAG «N Water / N Fire», «+ N Steam», «DEF», `inventory-bar` (слоти зі stacks), кнопки `undo-button`, `redo-button`, `restart-button`, mute.
- Панель-превʼю: спрайт, назва, опис; для ворога — HP, ATK, «твій удар N, переможеш за K ударів», «отримаєш D шкоди за T ударів» і підказка «N Fire або M Steam допомогли б / N Water зашкодили б»; координати клітини `(x, y)`.
- `custom-window` збережень: 16 слотів, стрілки вибору, превʼю слота (HP, MAG, Steam), Save / Load / Clear (подвійне підтвердження «Sure?» → «Really?»), експорт/імпорт.
- `end-screen` у тій самій панелі: «Victory!» і розкладка рахунку.
- Переходи: tutorial → game-screen; game-screen → (Goal) підсумок; Load → стан зі слота.

## Фічі поза полем
- `undo`/`redo` без ліміту, `restart-level`; історія ходів (Move, Battle (−N HP), Collect X, Get X × N, Use key, Use X).
- `save-slots` (16) з превʼю та `export-import` стану; збереження — це стек ходів, тож load їх «програє» знову (звідси баг зі Swap Scroll, який автор виправив).
- Музика з трьох кліпів перемикається за станом: MAG ≥ Steam+5 — один, MAG ≤ −(Steam+5) — інший, між ними — третій.
- `volume-sliders` і mute зберігаються в налаштуваннях; чіт-клавіші для розробника (змінити MAG/Steam/HP/DEF), вимкнені в релізі (?).

## Варіації й родичі
- Родина Magic Tower: [magic-tower](magic-tower.md), [h5mota](h5mota.md), [tactical-nexus](tactical-nexus.md) (коментатор прямо порівнює), [magic-tower-legion](magic-tower-legion.md).
- Осі варіацій:
  - **атака**: зростає монотонно (Magic Tower) / знакове число, де протилежні ресурси гасять одне одного (Vapormancer);
  - **тип ворога**: один стат на всіх / вразливість до протилежної стихії + «нейтральний» ресурс Steam;
  - **поле**: поверхи зі сходами / одна велика мапа;
  - **смертельний бій**: дозволений (поразка) / заборонений (гра відмовляє);
  - **кількість**: окремі вороги / множник xN на клітині.

## Цікавинки для курсу
- Детермінований бій «удари до смерті» з формулою й превʼю шкоди до бою — 🌳 (`hp-damage` + чиста функція).
- Знакова MAG: дві стихії в одній змінній, вразливість за знаком, ворота за знаком, скрол ×(−1) і ×2 — 🥉 (мала модель, багато наслідків для маршруту).
- Підказка «скільки ще ресурсу зріже один удар ворога» (обернена формула з цілочисельним діленням) — 🥉.
- Клік-шлях A* з непрохідними предметами/ворогами, де ціль робиться прохідною на час пошуку — 🌳.
- Undo/redo як стек подій із `do/undo` для кожного типу (Move, Battle, Collect, Unlock, Use…) і збереження як той самий стек — 🥈.
- Множник xN на клітині замість N копій сутності — ☘️.
- Розвʼязувач/оптимізатор максимального рахунку (пошук по станах: зібрані/переможені + MAG/Steam/HP) — 👑 (відкрита задача: найкращий рахунок у спільноти росте).

## Мапа на каталог
- Є: `move-4dir`, `keyboard-controls`, `cell-click`, `path-preview`, `hover-highlight` · `hp-damage` · `key-and-door` (Key/Lock) · `destructible-blocks` (Pickaxe) · `item-pickup`, `inventory`, `inventory-items` · `impassable-cells` · `reach-exit` · `event-points` · `undo-redo`, `undo-unlimited`, `redo`, `restart-level` · `save-multi-slot`, `state-string` (експорт сейва) · `game-screen`, `tutorial-window` · звук: `sound-effects`, `background-music`, `volume-control`, `music-toggle`.
- **Нема** → пропозиції карток:
  - `+deterministic-combat` «Бій-формула без рандому» · entities/combat · 🌳 — є пропозиція з Magic Tower.
  - `+damage-preview` «Превʼю шкоди до бою» · interface/hud · ☘️.
  - `+signed-polarity-stat` «Стат зі знаком: дві протилежні стихії в одному числі» · entities/state · 🥉 · слоти {pos_name, neg_name}.
  - `+stat-gate` «Ворота за значенням стату» · entities/legality · ☘️ · слот {cond: >0|<0|≥n}.
  - `+stack-multiplier` «Множник xN на клітині» · entities/state · ☘️.
  - `+click-to-path` «Клік → автошлях A* до цілі» · interface/input · 🌳.
  - `+shield-first-hits` «Щит гасить перші N ударів» · entities/combat · ☘️; `+flat-armor` «Броня віднімає з кожного удару» · entities/combat · ☘️.
  - `+fight-refusal` «Смертельний бій заборонено» · game-logic/legality · ☘️.
  - `+adaptive-music` «Музика за станом гри» · audio · 🌳; `+move-history` «Історія ходів текстом» · interface/hud · ☘️.

## Пропозиції до словників
- `+effect:fight` — авто-бій до смерті одного (повтор з Magic Tower → кандидат на ⏳).
- `+effect:stat(a, ±n)` — змінити стат героя (MAG, Steam, DEF), не HP.
- `+cond:can_win_fight` — бій не вбиває героя (передумова входу в клітину ворога).
- `+cond:stat_sign(mag, >0|<0)` — знак стату (ворота, вразливість).
- `+role:stack-marker` — мітка-множник на клітині, що масштабує сутність під нею.
- `+ui:damage-preview` — очікувана шкода бою в підказці; `+ui:help-delta` — «скільки ресурсу змінить результат»; `+ui:tooltip-panel` — фіксована панель опису того, що під курсором (не спливна `tooltip`).
- `+feature:save-export-import`, `+feature:adaptive-music`, `+feature:move-history`.
- `+card:signed-polarity-stat`, `+card:stat-gate`, `+card:stack-multiplier`.
- `+axis:session=single-map` — уся гра одна мапа без рівнів.

## Джерела
- ⭐ [itch.io: Vapormancer](https://hazelstorm.itch.io/vapormancer) — гра в браузері, опис, коментарі (flip-flop, рахунки 120…2165, Pickaxe, Double/Reverse, вихід за межі, баг Swap Scroll при завантаженні).
- [HTML5-білд](https://html-classic.itch.zone/html/16031614/index.html) — `index.pck` (Godot 4.5); правила прочитано з токенізованих скриптів `model/game.gd` (формули атаки, ударів, шкоди, A*, рахунку), `events/*.gd` (ефекти зіль, скролів, Lantern, Lock/Wall), `main.gd` (керування, підказки, сейви, музика) і сцен предметів/ворогів (базові значення).
- YouTube: пошук «Vapormancer Hazelstorm».

## Непевне
- (?) Значення DEF-зілля і конкретні HP/ATK ворогів на мапі: базові числа в таблиці — зі сцен-шаблонів; екземпляри на рівні можуть їх перевизначати, а мітки xN множать.
- (?) Поле `steam` у ворога існує в коді, але в бою не використовується — можливо, залишок.
- (?) Що саме дає вихід «за межі поля» і чи це задумано.
- (?) Чи є на мапі «негайні» (не складані) скроли: коментатор називає Double і Reverse «pickup consumables», а в шаблоні вони «On Use».
- (?) Дата релізу — 2025 за календарем; точний день не бачив.
