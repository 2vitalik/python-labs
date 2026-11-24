---
title: Cats Love Boxes
slug: cats-love-boxes
aka: []
family: push-slide
also: []
klass: avatar
axes:
  field: square
  time: turn
  opponent: coop
  info: full
  random: none
  goal: state
year: 2024
platforms: [Windows, Linux]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/1961160/Cats_Love_Boxes/", best: true, note: "опис: Fofiño і Lily, 3 світи, 60+ рівнів, соло або кооп (shared/split screen, Remote Play Together), кастомізація; теги Sokoban, Grid-Based Movement; 26 досягнень"}
  - {kind: other, url: "https://www.gog.com/en/game/cats_love_boxes", note: "відгуки: один кіт штовхає лише легкі ящики, інший — легкі й важкі; соло — перемикання як у Lost Vikings; бонус-рівні з костюмами"}
  - {kind: official, url: "https://www.devcatsgames.com/", note: "студія Devcats"}
  - {kind: itch, url: "https://devcats.itch.io/cats-love-boxes", note: "сторінка на itch: опис і теги"}
  - {kind: other, url: "https://gamebrain.co/game/cats-love-boxes", note: "добірка відгуків: «swap cat», «weight dynamics», нема підказок і окремої кнопки рестарту"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Cats+Love+Boxes+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 40
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, party-switch, world-map, sequential-levels, difficulty-levels, achievements-window, avatar-picker, +strength-classes, +local-coop, +shared-screen-coop, +bonus-stage, +skin-unlock-progression, +solo-character-mode]
proposes: ["+cond:strength", "+card:strength-classes", "+card:solo-character-mode", "+feature:remote-play-coop"]
author: opus
date: 2026-11-23
---

# Cats Love Boxes — два коти штовхають ящики: один сильний, другий слабкий, грають удвох або по черзі

## Суть
Затишний Sokoban на сітці (Devcats, 2024) з двома котами — Fofiño і Lily. Коти мають різну силу: один штовхає лише легкі ящики, другий — і легкі, і важкі, тож рівні вимагають, щоб вони працювали разом. Гра проходиться соло з перемиканням котів (як у The Lost Vikings) або в кооперативі на одному екрані, де кожен гравець веде свого кота. 3 світи з власними «родзинками», 60+ рівнів, бонус-рівні з костюмами для котів.

## Поле і час
- Квадратна сітка (тег Grid-Based Movement), рівні-кімнати на мапі світу.
- Шари: підлога + стіни + ящики (легкі / важкі) + коти; особливі елементи світів — (?).
- Хід — крок кота на клітину (?); часу й ворогів не згадано. У коопі обидва гравці рухаються одночасно, кожен своїм котом (?).
- 3 світи; третій — Beach (з патч-нотаток).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Кіт Fofiño / кіт Lily | player | сила: слабкий / сильний (хто який — ?) | рух 4 напрямки; штовхає ящики своєї ваги |
| Легкий ящик | object | вага: light | штовхає будь-який кіт |
| Важкий ящик | object | вага: heavy | штовхає лише сильний кіт |
| Стіна | static | — | непрохідна |
| Ціль рівня | zone | — | «план котів» — куди мають стати ящики (?) |
| Judy | player | соло-режим | героїня окремого режиму «Cats Love Lasers» |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(active_cat, dir)`.
- КОЛИ `contact(cat, light_box)` → ЯКЩО `free(cell_behind)` → ТО `push`; інакше `block`.
- КОЛИ `contact(cat, heavy_box)` → ЯКЩО `custom: «кіт сильний»` і `free(cell_behind)` → ТО `push`; інакше `block`.
- КОЛИ `input(swap)` → ЯКЩО `mode(solo)` → ТО `custom: «перемкнути активного кота»`.
- Кооп: КОЛИ `input(dir, player2)` → ТО `move(cat2, dir)` — кожен гравець веде свого кота.
- Чи кіт — перешкода для іншого кота і чи кіт штовхає кота — (?).
- КОЛИ `custom: «ящики стоять за планом рівня»` → ТО `win`, `next_level` (?).
- КОЛИ `custom: «бонус-рівень пройдено»` → ТО `give(cat, costume)`.
- Режим Judy: КОЛИ `level_end` → ТО `custom: «на мапі світу відкривається літера»`.
- Перемога: виконати «план» рівня. · Поразки не згадано; глухий кут — рестарт (?). · Рахунку не згадано.

## Керування і ввід
- Клавіатура; часткова підтримка контролера (Steam).
- Соло: кнопка «swap cat» перемикає кота; відгук скаржиться, що перемикання працює ненадійно (?).
- Кооп: shared/split screen на одному ПК або Remote Play Together; жартівлива мова «Meowish» — «щоб грати з котом як з напарником».

## Вікна, меню, HUD
- `main-menu` (?) → `mode-select` (соло / кооп) (?).
- `difficulty-select`: Casual / Normal (Casual додано в червні 2024).
- `map-window` — мапа світу з назвами етапів (оновлення березня 2024); у режимі Judy на ній відкриваються літери.
- `game-screen`: кімната, два коти, ящики.
- `skin-select` — кастомізація котів, костюми з бонус-рівнів.
- `achievements-window` (Steam, 26).
- `settings-window` — мова (14 мов + Meowish).

## Фічі поза полем
- `mode-coop` (shared/split screen, Remote Play Together) і соло з перемиканням.
- `difficulty-presets`: Casual — розвʼязки прямолінійніші; Normal — рівні переглянуто в червні 2024.
- `world-map`, `levels-sequential` (3 світи, 60+ рівнів), бонус-рівні.
- `unlockables` — костюми; `custom-skins` — кастомізація котів.
- `cloud-save` (Steam Cloud), `achievements`, Trading Cards.
- Оновлення листопада 2025 «Cats Love Lasers»: соло-режим за Judy, складніші рівні без досягнень (механіку лазерів не знайшов).
- Нема редактора рівнів (відгук GOG), нема підказок (відгук).

## Варіації й родичі
- Родичі: `sokoboxes-duo` (два працівники, кооп або перемикання), Fish Fillets (`thinky/fish-fillets`: велика рибка рухає сталь, мала — ні), The Lost Vikings (перемикання героїв з різними вміннями), `sokoban`.
- Осі варіацій «кілька аватарів у Sokoban»:
  - **вміння**: однакові (`sokoboxes-duo`) / різна сила — легкі й важкі ящики (Cats Love Boxes, Fish Fillets);
  - **керування**: перемикання одним гравцем / кооп, кожен свій аватар / обидва одночасно;
  - **кількість гравців**: соло / кооп на одному екрані / віддалено (Remote Play).

## Цікавинки для курсу
- Sokoban з двома аватарами й перемиканням активного — 🌳 (картка `party-switch`).
- Класи сили: кіт × вага ящика як таблиця дозволів — ☘️.
- Кооп на одному екрані: два набори клавіш, одночасний ввід, конфлікт «обидва в одну клітину» — 🥉.
- Розвʼязувач BFS зі станом «два коти + ящики» — стан росте квадратично від позицій котів — 🥈.
- Бонус-рівень → костюм як нагорода поза механікою — ☘️.
- Два набори рівнів за складністю (Casual / Normal) для одного світу — ☘️.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object`; `impassable-cells`; `party-switch` ↔ swap cat; `world-map`; `sequential-levels`; `difficulty-levels` ↔ Casual/Normal; `achievements-window`; `avatar-picker` ↔ кастомізація котів.
- **Нема** → пропозиції карток:
  - `+strength-classes` (уже пропонована, Fish Fillets) «Клас сили аватара: що він може рухати» · entities/legality · 🌳 · слот {classes: light|heavy}.
  - `+local-coop`, `+shared-screen-coop` (уже пропоновані) — двоє на одному полі й екрані.
  - `+bonus-stage` (уже пропонована) — бонус-рівні з костюмами.
  - `+skin-unlock-progression` (уже пропонована) — костюми за проходження.
  - `+solo-character-mode` «Окремий набір рівнів за одного персонажа з власною метою на мапі» · levels/progression · ☘️ — режим Judy.

## Пропозиції до словників
- `+cond:strength` — сила аватара ≥ вага обʼєкта (уже пропонувалась Fish Fillets; у `vocab/*.md` нема).
- `+card:strength-classes` · `+card:solo-character-mode` — див. «Мапа на каталог».
- `+feature:remote-play-coop` — локальний кооп, переданий онлайн (Steam Remote Play Together).

## Джерела
- ⭐ [Steam: Cats Love Boxes](https://store.steampowered.com/app/1961160/Cats_Love_Boxes/) — опис, 3 світи, 60+ рівнів, соло/кооп, категорії (Shared/Split Screen Co-op, Remote Play Together, Partial Controller Support, Steam Cloud), 14 мов, теги.
- [GOG: Cats Love Boxes](https://www.gog.com/en/game/cats_love_boxes) — відгуки: «one cat can only push the "light" boxes, while the other can push the light and heavy ones», соло — «switch cats like in Lost Vikings», кооп — кіт на гравця, бонус-рівні з костюмами, нема редактора.
- Steam News (`ISteamNews/GetNewsForApp`, appid 1961160) — 3 світи й 60+ рівнів, світ 3 Beach, мапа з назвами етапів, Casual Mode (червень 2024), Meowish, режим Judy «Cats Love Lasers» (листопад 2025).
- [Game Brain](https://gamebrain.co/game/cats-love-boxes) — відгуки: «meaningful mechanics for each cat», «weight dynamics», «swap cat», нема підказок і кнопки рестарту.
- [Devcats](https://www.devcatsgames.com/) · [itch.io](https://devcats.itch.io/cats-love-boxes) — опис студії.
- YouTube: пошук «Cats Love Boxes gameplay».

## Непевне
- (?) Хто з котів сильний — Fofiño чи Lily; чи є в них інші відмінності, крім сили.
- (?) «Родзинки» трьох світів: назви досягнень (Learning Math / Good at Math / Math Master, Water's going on?, Sun of the Beach, Looks like fall, Don't "leave") натякають на числа, воду, падіння й листя — механік не бачив.
- (?) Мета рівня: ящики на мітки чи інша фігура «плану» — не знайшов.
- (?) Undo і рестарт: один відгук каже, що окремої кнопки рестарту нема.
- (?) Механіка лазерів у режимі Judy — не описана в новинах.
- (?) Чи хід покроковий, чи коти рухаються плавно в реальному часі — тег Grid-Based Movement, решта не перевірена.
