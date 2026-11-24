---
title: Hazard Pay
slug: hazard-pay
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
  goal: state
year: 2026
platforms: [Windows, macOS, Linux, PS5, Switch]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2692620/Hazard_Pay/", best: true, note: "опис: чекліст роботодавця, швабра, документи, штовхання «███» у бочки з хімією, кислота, сітковий push/pull, рейтинг за кроками; трейлер"}
  - {kind: other, url: "https://www.gamingonlinux.com/2026/08/dystopian-block-pushing-puzzler-hazard-pay-arrives-september-10/", note: "прес-реліз: кривавий слід від кроків, чани з кислотою як утилізатор, двері й вимикачі через струмопровідну рідину, 70+ рівнів, лічильник кроків"}
  - {kind: other, url: "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2692620&count=12&maxlength=0", note: "новини Steam: редактор рівнів, рівні плейтестерів у грі, щупальця"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Hazard+Pay+Smitner+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 35
mechanics: [move-4dir, keyboard-controls, push-object, pull-object, impassable-cells, item-pickup, environment-death, player-death, visited-trail, button-toggle, move-counter, leaderboard, in-game-editor, sequential-levels, +checklist-goals, +dispose-into-hazard, +blood-footprints, +conductive-puddle, +step-rank]
proposes: ["+card:checklist-goals", "+card:blood-footprints", "+card:conductive-puddle", "+card:dispose-into-hazard"]
author: opus
date: 2026-11-23
---

# Hazard Pay — Sokoban прибиральника: витри кров, не наслідь, утопи докази в кислоті й не впади туди сам

## Суть
Піксельний сітковий push/pull-пазл (Smitner Studio, 2026) у дистопії: найманий прибиральник корпорації IPT очищає покинуті лабораторії за чеклістом роботодавця. Кожна локація — компактний пазл: витерти кров шваброю, зібрати розкидані документи, заштовхати «███» (докази) у чани з кислотою. Головне ускладнення — **сліди**: пройшовши кровʼю, герой лишає кроки, які теж треба прибрати; двері й вимикачі можна «перепаяти» струмопровідною рідиною поруч. Помилка — і ти в пастці або розчинений у кислоті.

## Поле і час
- Квадратна сітка, вид згори, одна компактна локація на рівень; 70+ рівнів.
- Шари: підлога (чиста / кров / сліди / рідина) + обʼєкти (блоки, докази, бочки) + герой.
- Покроково: кожен крок рахується, кількість кроків — підсумок рівня.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Прибиральник | player | швабра | крок 4 напрямки; штовхає й тягне обʼєкти; витирає кров |
| Блок / обʼєкт | object | — | штовхається й тягнеться по сітці |
| «███» (докази, рештки) | object | — | штовхається; у чані з кислотою знищується |
| Чан / бочка з хімією | hazard | — | утилізатор: знищує заштовхнуте; герой у ньому розчиняється |
| Кров на підлозі | terrain | — | треба витерти; герой, що пройшов нею, лишає сліди |
| Кривавий слід | terrain | — | зʼявляється за героєм після крові; теж у чеклісті на прибирання |
| Документ | pickup | — | розкиданий по локації; треба зібрати |
| Струмопровідна рідина | terrain | — | зʼєднує вимикач і двері, якщо лежить між ними (?) |
| Вимикач | switch | — | керує дверима |
| Двері | gate | відчинено / зачинено | відчиняються від вимикача |
| Стіна | static | — | непрохідна |
| Істота зі щупальцями | enemy | — | «чатує в глибинах IPT»; поведінка — (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next)` → ТО `move(cleaner, dir)`, `counter(steps, +1)`.
- КОЛИ `contact(cleaner, block)` → ЯКЩО `free(cell_behind_b)` → ТО `push`; інакше `block`.
- КОЛИ `input(dir)` → ЯКЩО `occupied(cell_behind_cleaner, block)` і `custom: «гравець обрав тягнути»` (?) → ТО `pull(block)`.
- КОЛИ `enter(evidence, acid_vat)` → ТО `disappear(evidence)`, `counter(evidence_left, -1)`.
- КОЛИ `enter(cleaner, acid_vat)` → ТО `lose` (розчинився).
- КОЛИ `enter(cleaner, blood)` → ТО `set_state(cleaner, bloody)`; КОЛИ `leave(cleaner, any)` → ЯКЩО `state(cleaner, bloody)` → ТО `set_cell(cell, footprints)`.
- КОЛИ `custom: «прибиральник витирає клітину шваброю»` (?) → ТО `set_cell(cell, floor)` (кров або сліди → чиста підлога).
- КОЛИ `contact(cleaner, document)` → ТО `pickup`.
- КОЛИ `custom: «рідина зʼєднала вимикач і двері»` → ТО `set_state(door, open)` (?).
- КОЛИ `custom: «усі пункти чекліста виконано»` → ТО `win` (+ вихід до вантажівки — (?)).
- Перемога: чекліст виконано (підлога чиста, слідів нема, докази знищено, документи зібрано). · Поразка: розчинився в кислоті, загинув інакше; «у пастці» — глухий кут. · Рахунок: кількість кроків → ранг і місце в таблиці.

## Керування і ввід
- Клавіатура або геймпад (повна підтримка; DualShock, DualSense): крок 4 напрямки.
- Як вмикається тягнення (окрема кнопка-захват чи автоматично) — (?).
- Undo / рестарт — (?).

## Вікна, меню, HUD
- `main-menu` → вибір локації (`level-select`) (?) → `game-screen`.
- `game-screen` — локація; HUD: `move-counter` (лічильник кроків), `objective-text` / чекліст роботодавця (?).
- `dialogue-window` — радіоповідомлення від IPT.
- `end-screen` — кроки за рівень і ранг (?).
- `leaderboard` — глобальна й серед друзів, за кількістю кроків.
- `editor-window` — редактор рівнів.

## Фічі поза полем
- `levels-sequential`: 70+ рукотворних рівнів; пройдені можна переграти на кращий результат.
- `leaderboard-online` (глобальна + друзі) за кроками; досягнення Steam (23).
- `level-editor`: плейтестери робили ним рівні, частина увійшла в гру.
- Сюжет через оточення й радіо, вибір «слухатись чи опиратись» (?).
- «Save Anytime»; 8 мов інтерфейсу.

## Варіації й родичі
- Родичі: [Sokoban](sokoban.md); [Kwirk](kwirk.md) — обʼєкт у ямі зникає; Hazmat Hijinks — бочки з токсинами й тягнення в рукавицях; Viscera Cleanup Detail — та сама тема прибирання поза сіткою.
- Осі варіацій:
  - **мета рівня**: ящики на цілі / чекліст з кількох видів завдань (витерти, зібрати, знищити);
  - **слід гравця**: нема / слід зʼявляється лише після «брудної» клітини й сам стає завданням;
  - **зникнення обʼєкта**: дірка засипається / чан знищує обʼєкт і лишається небезпечним для героя.

## Цікавинки для курсу
- Чекліст з різнотипних цілей і перевірка «рівень чистий» — 🌳.
- Кривавий слід: стан «брудні ноги» → кожен вихід з клітини її бруднить — 🥉 (ціль, яка росте від ходів гравця).
- Чан-утилізатор: обʼєкт зникає, герой гине — таблиця взаємодій — 🌳.
- Струмопровідна рідина як провід між вимикачем і дверима — 🥉 (звʼязність клітин).
- Рейтинг за кроками з онлайн-таблицею — 🌳.
- Редактор рівнів з плейтестом — 🥈.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls` ↔ крок; `push-object` + `pull-object` ↔ push/pull; `impassable-cells` ↔ стіни; `item-pickup` ↔ документи; `environment-death` + `player-death` ↔ кислота; `visited-trail` ↔ кривавий слід; `button-toggle` ↔ вимикач і двері; `move-counter` ↔ лічильник кроків; `leaderboard` ↔ таблиці; `in-game-editor` ↔ редактор; `sequential-levels` ↔ 70+ рівнів.
- **Нема** → пропозиції карток:
  - `+checklist-goals` «Рівень = чекліст різнотипних завдань» · game-logic/win · 🌳.
  - `+dispose-into-hazard` «Обʼєкт у небезпечній клітині знищується, герой — гине» · entities/interact · 🌳.
  - `+blood-footprints` «Брудний стан лишає слід, слід — нове завдання» · entities/interact · 🥉.
  - `+conductive-puddle` «Рідина на підлозі замикає вимикач і двері» · entities/interact · 🥉.
  - `+step-rank` «Ранг за кількістю кроків» · game-logic/score · ☘️.

## Пропозиції до словників
- `+card:checklist-goals` — мета з кількох видів завдань.
- `+card:blood-footprints` — слід, що зʼявляється лише після брудної клітини.
- `+card:conductive-puddle` — рідина як провід.
- `+card:dispose-into-hazard` — утилізація обʼєкта в небезпечній клітині.

## Джерела
- ⭐ [Steam: Hazard Pay](https://store.steampowered.com/app/2692620/Hazard_Pay/) — опис, фічі, теги (Sokoban, Grid-Based Movement, Level Editor), рейтинг за кроками, трейлер.
- [GamingOnLinux: анонс дати](https://www.gamingonlinux.com/2026/08/dystopian-block-pushing-puzzler-hazard-pay-arrives-september-10/) — сліди крові, кислотні чани, струмопровідна рідина для дверей і вимикачів, 70+ рівнів, таблиці.
- [Steam News API](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2692620&count=12&maxlength=0) — редактор рівнів і рівні плейтестерів, щупальця, платформи.
- YouTube: пошук «Hazard Pay Smitner gameplay».

## Непевне
- (?) Як саме працює швабра (крок по крові з активною шваброю, окрема дія чи предмет), як вмикається тягнення, чи є undo.
- (?) Чи блоки «штовхаються в чани» — Steam пише «push ███ into chemical barrels», що ховається під «███» — не відомо.
- (?) Як рідина «перепаює» двері: проводить струм між сусідніми клітинами чи розливається від поштовху бочки.
- (?) Чи треба після чекліста дійти до виходу / вантажівки; яку роль у пазлах грає істота зі щупальцями.
- (?) Сеттинг «альтернативний 1982» і рядок «слухатись чи опиратись» — з витягу пошуку й опису, на механіку не перевірено.
