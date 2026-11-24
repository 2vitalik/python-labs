---
title: Spring Falls
slug: spring-falls
aka: []
family: thinky
also: [dig-gravity]
klass: cursor
axes:
  field: hex
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2019
platforms: [PC, macOS, Linux, iOS, Android]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/1040550/Spring_Falls/", best: true, note: "SPARSE//GameDev, 17.11.2019: пазл про воду, ерозію й ріст; 60 рівнів униз схилом гори; 12 досягнень, Steam Cloud"}
  - {kind: itch, url: "https://sparsegamedev.itch.io/spring-falls", note: "Unity; миша й тачскрін; без тексту, дружня до дальтоніків; посилання на App Store"}
  - {kind: other, url: "http://www.148apps.com/reviews/spring-falls-review/", note: "огляд: гексагональна сітка схилу, клітини лише опускати й лише ті, що торкаються води; undo без ліміту; дощові ями, каскади, розгалужені джерела"}
  - {kind: other, url: "https://indiegamereviewer.com/?p=39076", note: "огляд: опустити гекс — клік і drag / свайп; вода тече вниз; торкнутий гекс зеленіє; бурий ґрунт від води виростає вгору"}
  - {kind: other, url: "https://www.gamersheroes.com/honest-game-reviews/spring-falls-review/", note: "огляд: паросткам треба вода й трава; водоспади, затоплення; undo, пропуск кількох рівнів, писк квітки при невдачі"}
  - {kind: other, url: "https://apps.apple.com/app/spring-falls/id1477263629", note: "App Store: портрет і ландшафт, браузер рівнів, синхронізація прогресу, дощ і водоспади в пізніх рівнях"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Spring+Falls+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 40
mechanics: [swipe-gestures, cell-transform, undo-redo, undo-unlimited, skip-level, sequential-levels, level-select, save-progress, background-music, sound-effects, gravity-fall, +hex-grid-render, +liquid-flow, +flow-propagation, +watered-soil, +lower-terrain, +water-contact-edit, +rising-soil, +rain-pit, +textless-ui]
proposes: ["+trigger:wet(cell)", "+effect:lower(cell)", "+effect:flow(water)", "+card:water-contact-edit", "+card:rising-soil", "+feature:textless-ui"]
author: opus
date: 2026-11-23
---

# Spring Falls — опускай гекси схилу, щоб вода стекла до зів’ялої квітки; змінювати можна лише те, чого вода вже торкнулась

## Суть
Схил гори розбито на гексагональну сітку; на кожному рівні є вода й щонайменше одна зів’яла квітка (паросток). Гравець **опускає** гекси землі, і вода, що тече донизу, змінює маршрут; кожен гекс, якого торкнулась вода, зеленіє травою, а квітка, до якої дійшла вода, розквітає з мелодією. Головне обмеження — керувати можна лише клітинами, що **стикаються з водою**, і лише вниз, тож рішення будується крок за кроком уздовж потоку.

## Поле і час
- Вид збоку на схил: гексагональна сітка «уступами» (`field: hex`); рівні — послідовно вниз горою.
- Шари: земля (висота гексу) + вода + рослинність (трава, квітка).
- Хід — одне опускання; після нього вода стікає й осідає (анімація), без вводу нічого не змінюється (?).
- Пізні рівні додають дощ, ями, де збирається дощова вода, каскади й водоспади, розгалужені джерела.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Гекс землі | terrain | висота | гравець опускає його, якщо він торкається води |
| Вода | object | обʼєм (?) | тече вниз за гравітацією, розтікається, збирається в ямах |
| Джерело води | source | — | звідси вода входить на рівень; буває кілька (?) |
| Трава | terrain | — | гекс, якого торкнулась вода, зеленіє |
| Бурий ґрунт | terrain | — | від води «вистрибує» вгору — стає вищим і змінює потік |
| Яма для дощу | zone | — | дощова вода в ній накопичується |
| Водоспад / каскад | terrain | — | вода падає з уступу на нижчі гекси |
| Квітка (паросток) | sink | стан: зів’яла / розквітла | вода дійшла → розквітає; гравці згадують, що її можна і «втопити» (?) |
| Камінь | static | — | непорушна перешкода, вода його обтікає (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(drag, cell)` → ЯКЩО `custom: «гекс торкається води»` → ТО `custom: «гекс опускається на рівень»`; інакше `block`.
- КОЛИ `input(drag, cell)` → ЯКЩО `custom: «тягнуть угору»` → ТО `block` (піднімати не можна).
- КОЛИ `after(input)` → ТО `custom: «вода тече вниз і розтікається новим рельєфом»`, `fall(water)`, доки `settled`.
- КОЛИ `contact(water, soil)` → ТО `set_cell(soil, grass)`.
- КОЛИ `contact(water, brown_soil)` → ТО `custom: «ґрунт виростає вгору»`.
- КОЛИ `contact(water, wilted_flower)` → ТО `transform(wilted_flower, flower)`, `sound(melody)`.
- КОЛИ `all_gone(wilted_flower)` → ТО `win`, `next_level`.
- КОЛИ `custom: «вода не може дійти до квітки»` → ТО `custom: «квітка тихо пищить»` — поразки нема, вихід — undo.
- Пізні рівні (за порадою гравців): `custom: «втратити якомога менше води й виростити якомога більше трави»` (?).
- Перемога: усі квітки розквітли · Поразка: нема (лише глухий кут) · Рахунок: нема.

## Керування і ввід
- Миша: клік і drag униз по гексу, що торкається води; на телефоні — свайп пальцем.
- Кнопка undo — скасувати опускання, без ліміту й штрафу.
- Пропуск кількох рівнів наперед, коли застряг.

## Вікна, меню, HUD
- `game-screen`: схил на тлі гірського краєвиду; кнопка `undo-button`; тексту нема зовсім.
- `level-select`: браузер рівнів (покращено у версії 1.24 для iOS).
- `settings-window` (?): звук, мова (8 мов інтерфейсу у Steam).
- `end-screen` (?): після 60-го рівня — фінальна пісня.

## Фічі поза полем
- `levels-sequential` (60 рівнів, ~1–2 год), `skip-level` (кілька рівнів наперед), `undo` без ліміту.
- `cloud-save` (Steam Cloud, синхронізація прогресу між пристроями на iOS), `achievements` (12).
- Подача: без тексту, `colorblind-palette`-дружня палітра, портрет/ландшафт на мобільних, ембієнт-фолк саундтрек (окремий DLC).

## Варіації й родичі
- Клітинна вода: `thinky/lava-and-aqua` (рідина розтікається кроками), Where's My Water? (копати ґрунт, щоб вода дійшла до труби), falling-sand (`dig-gravity`).
- Перебудова рельєфу заради потоку: From Dust (вільне поле), Sprinkle.
- **Осі варіацій:** редагування — лише вниз / вниз і вгору / копати довільно · дозволені клітини — будь-які / лише ті, що торкаються води · вода — нескінченне джерело / обмежений обʼєм (?).

## Цікавинки для курсу
- Симуляція води на гекс-сітці «згори вниз» до осідання (`settled`) — 🥉.
- Обмеження «редагувати лише клітини, сусідні з водою» — 🌳.
- Ґрунт, що росте від води, і трава як слід потоку — ☘️.
- Undo без ліміту як стек знімків поля після кожного опускання — ☘️.
- Розвʼязувач: BFS по висотах із симуляцією потоку на кожному кроці — 🥇.

## Мапа на каталог
- Є: `swipe-gestures` ↔ свайп униз; `cell-transform` ↔ ґрунт → трава; `gravity-fall` ↔ вода тече вниз; `undo-redo` + `undo-unlimited`; `skip-level`; `sequential-levels` + `level-select`; `save-progress`; `background-music` + `sound-effects`.
- **Нема** → пропозиції карток:
  - `+hex-grid-render`, `+liquid-flow`, `+flow-propagation`, `+watered-soil` — уже пропоновані іншими файлами.
  - `+lower-terrain` «Гравець знижує висоту клітини» · entities/interact · ☘️.
  - `+water-contact-edit` «Змінювати можна лише клітини, що торкаються рідини» · entities/legality · 🌳.
  - `+rising-soil` «Ґрунт від води підіймається» · entities/interact · 🌳.
  - `+rain-pit` «Яма, де накопичується дощ» · entities/state · 🌳.
  - `+textless-ui` — гра без жодного тексту.

## Пропозиції до словників
- `+trigger:wet(cell)` — клітини торкнулась вода (трава, ґрунт, квітка).
- `+effect:lower(cell)` — знизити висоту клітини (на відміну від `dig` — не порожнеча, а нижчий рівень).
- `+effect:flow(water)` — крок симуляції рідини (є в кількох файлах як `custom`).
- `+feature:textless-ui` — жодного тексту в грі.
- `+card:water-contact-edit`, `+card:rising-soil` — див. «Мапа на каталог».

## Джерела
- ⭐ [Steam](https://store.steampowered.com/app/1040550/Spring_Falls/) — опис, 60 рівнів, дата, платформи, досягнення, мови.
- [148Apps](http://www.148apps.com/reviews/spring-falls-review/) — гекс-сітка, «only move these spaces downward», «only control spaces that are in direct contact with water», undo, дощові ями, каскади, кілька джерел.
- [Indie Game Reviewer](https://indiegamereviewer.com/?p=39076) — клік і drag / свайп, вода вниз, гекси зеленіють, бурий ґрунт росте вгору.
- [Gamers Heroes](https://www.gamersheroes.com/honest-game-reviews/spring-falls-review/) — паростки, водоспади, затоплення, undo, пропуск рівнів, писк квітки.
- [itch.io](https://sparsegamedev.itch.io/spring-falls) — Unity, миша/тач, без тексту, дальтонізм.
- [App Store](https://apps.apple.com/app/spring-falls/id1477263629) — портрет/ландшафт, браузер рівнів, синхронізація.

## Непевне
- (?) Чи гекс опускається на один рівень за жест, чи до упору; чи можна опустити гекс під самою квіткою.
- (?) Обʼєм води: порада «втратити якомога менше води» з відгуку Steam натякає на обмежений обʼєм, але правила не описано.
- (?) Чи можна квітку «втопити» (згадка в коротких відгуках) і що тоді.
- (?) Камені та ерозія: опис каже «erosion», відгук App Store — «вода розмиває камені»; механіку не підтверджено.
- (?) Android — за коментарем розробника на itch; рік і платформи iOS — з App Store.
- Тека `thinky`: ядро — пазл «змінити рельєф під потік»; `dig-gravity` — у `also` за клітинною рідиною.
