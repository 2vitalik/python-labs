---
title: Tiny Connections
slug: tiny-connections
aka: [«Крихітні зʼєднання»]
family: connect-rotate
also: [build-sim]
klass: cursor
axes:
  field: square
  time: realtime
  opponent: none
  info: full
  random: both
  goal: score
year: 2023
platforms: [iOS, Android, PC (Windows), macOS]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2736650/Tiny_Connections/", best: true, note: "сітка, будинки й ресурсні будівлі за кольором, ліміт частин, тунелі, без перетинів, ліміт точок підʼєднання, daily/weekly, трейлер"}
  - {kind: other, url: "https://apps.apple.com/app/id6464590876", note: "App Store: тунелі, розвилки, поворот і обмін будинків; історія версій (endless, ємність станцій, revive зі штрафом, нічний режим)"}
  - {kind: other, url: "https://www.pocketgamer.com/tiny-connections/upcoming/", note: "анонс запуску 9.11.2023: мапи-країни, челенджі, дальтонічний режим"}
  - {kind: other, url: "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1796631172374332", note: "новина Steam «The Big Update & Rework»: спільний запас, малювання лише від станції/будинку/лінії, прибрано ротатори"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Tiny+Connections+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 45
mechanics: [path-drawing, path-cut, spawn-random-cell, impassable-cells, game-pause, leaderboard, daily-puzzle, level-select, mode-select, achievements-window, theme-select, game-settings, tutorial-window, shop-window, game-over-continue, game-screen, end-screen, main-menu, save-progress, +track-budget, +color-matched-delivery, +span-crossing-tool, +no-crossing-edges, +vertex-degree-cap, +face-on-connect, +refund-building, +power-up-tools, +speed-control, +network-highlight]
proposes: ["+trigger:connected", "+effect:extend_path", "+effect:refund", "+ui:clock-button", "+feature:revive-penalty", "+card:face-on-connect", "+card:refund-building", "+card:power-up-tools"]
author: opus
date: 2026-11-23
---

# Tiny Connections — тягни труби й дроти по сітці від будинків до станції свого кольору, поки запас частин не скінчився

## Суть
На карті-сітці (мапи за мотивами реальних країн) випадково зʼявляються кольорові будинки й ресурсні будівлі — водонапірні вежі, електростанції. Гравець малює лінії (труби, дроти) від будинку до будівлі того самого кольору; лінії не можуть перетинатись, а в будівлі обмежене число точок підʼєднання. Частини ліній — спільний обмежений запас, тож ядро — економія: найкоротші маршрути, тунелі під перешкодами й вчасне перепланування. Родич [Mini Motorways](../build-sim/mini-motorways.md) без машин і трафіку: тут зʼєднання — одразу «доставка».

## Поле і час
- Квадратна сітка; карта генерується випадково (Steam: «randomly generated grids»), мапи названо за країнами (Японія, Австралія, Нова Зеландія, Гренландія / Північний полюс).
- Шари: земля (клітини) + будівлі (будинки 1 клітина ?, станції) + лінії по клітинах + тунелі.
- Real-time: будинки зʼявляються з часом; кнопка-годинник ставить паузу (лише на «normal»), утримання — прискорює час (зі слів розробника в App Store).
- Після «The Big Update & Rework» камера — згори (top-down); до того — інший ракурс (?).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Будинок | sink (⏳) | колір, вхід-орієнтація; рівень апгрейду (з 1.1.6) | зʼявляється у випадковій клітині; потребує лінії до будівлі свого кольору; повертається входом до лінії, яку до нього провели |
| Ресурсна будівля (вежа води, електростанція) | source (⏳) | колір, точки підʼєднання, ємність (з 1.1.6) | джерело ліній; більше ліній, ніж точок, не прийме; можна знести з поверненням вартості (з 1.1.8) |
| Лінія (труба, дріт) | conduit (⏳) | колір мережі, довжина в клітинах | малюється від будівлі, будинку або наявної лінії; не перетинає інші лінії |
| Запас частин | supply (⏳) | лічильник | спільний для труб і дротів (після Rework); кожна клітина лінії витрачає частину |
| Тунель | terrain | пара кінців | лінія йде під землею між кінцями, економить частини й обходить перешкоди |
| Розвилка (junction) | conduit (⏳) | — | (?) розгалужує лінію до кількох будинків |
| Поворот будинку · обмін будинків | supply (⏳) | кількість | інструменти-підсилення: повернути будинок, поміняти два будинки місцями (до Rework — окремий «ротатор») |
| Перешкоди мапи | static | — | (?) клітини, крізь які лінію не провести без тунелю |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `timer(every)` → ТО `spawn_at(house, random_free_cell)`; колір і місце — випадкові.
- КОЛИ `input(drag, cell)` → ЯКЩО `custom: «початок — будівля, будинок або наявна лінія»` and `free(cell)` and `counter(parts, >, 0)` → ТО `place(player, line)`, `counter(parts, -1)`.
- КОЛИ `input(drag, cell)` → ЯКЩО `occupied(cell, line)` → ТО `block` — лінії не перетинаються.
- КОЛИ `input(drag, station)` → ЯКЩО `counter(station_ports, ==, max)` → ТО `block` — у будівлі скінчились точки підʼєднання.
- КОЛИ `input(drag, house)` → ТО `face(house, line_dir)` — будинок розвертається входом до лінії (після Rework замість ротатора).
- КОЛИ `custom: «лінія замкнула шлях будинок → будівля»` → ЯКЩО `same(house, station, color)` → ТО `set_state(house, supplied)`, `score(+1)` (?); інший колір — `block` (?).
- КОЛИ `input(use, tunnel)` → ТО `place(player, tunnel)`; лінія між кінцями тунелю не витрачає частин і `custom: «проходить під перешкодами й лініями»` (?).
- КОЛИ `input(use, swap)` → ТО `swap(house_a, house_b)`, `take(player, swap)`; поворот — `rotate(house, 90)`, `take(player, rotate)`.
- КОЛИ `input(erase, station)` → ТО `disappear(station)`, `give(player, refund)` (з 1.1.8).
- КОЛИ `counter(station_load, >, capacity)` → ТО `custom: «станція перевантажена»` (?) — «capacity demand» з 1.1.6.
- КОЛИ `custom: «будинок не вдається підʼєднати: нема частин, шляху чи точок»` → ТО `lose` (?); далі `choose(revive)` зі штрафом (з 1.0.9).
- КОЛИ `input(tap, clock)` → ЯКЩО `mode(normal)` → ТО `custom: «пауза»`; утримання → `speed(world, ×k)`.
- Перемога: нема (нескінченне виживання на мапі, з 1.1.6 ще й endless) (?) · Поразка: непідʼєднаний будинок (?) · Рахунок: у таблицю лідерів, формула невідома (?).

## Керування і ввід
- Drag пальцем/мишею від станції, будинку або кінця наявної лінії — лінія тягнеться по клітинах; drag назад по своїй лінії — стерти (?).
- Тап по годиннику — пауза; утримання — прискорення часу.
- Інструменти (тунель, розвилка, поворот, обмін) — з панелі запасу, потім клік по полю (?).
- Steam: клавіатура з мишею, частково геймпад (DualShock/DualSense).

## Вікна, меню, HUD
- `main-menu` → вибір мапи (`level-select`: країни; на мобільному перші три безкоштовні — зі слів відгуку, ?) з позначкою складності «normal» (?); `mode-select` — кампанія / endless / daily / weekly.
- `game-screen`: сітка, `remaining-counter` частин (?), панель інструментів (`inventory-bar`), годинник (`custom: «clock-button»` — тап/утримання), `score` (?).
- `tutorial-window` — переписаний після Rework; підказки на перших мапах (з 1.0.9).
- `end-screen` + `game-over-continue` (revive зі штрафом) (?).
- `shop-window` / `custom-window` «trade and exchange» — обмін ресурсів (з 1.0.9; спрощено в 1.3.0).
- `leaderboard` (Steam, Game Center), `achievements-window`, `settings-window` (дальтонічні палітри, нічний режим).

## Фічі поза полем
- `mode-daily` і щотижневий челендж (timed, з нагородами), `mode-endless` (з 1.1.6), `leaderboard-online`, `achievements`.
- `colorblind-palette` (кілька варіантів), `theme-select` — Night Mode (1.1.1), `high-contrast` (Whoopsie Update: контраст UI).
- `continue` — revive зі штрафом; `hint` / onboarding-підказки (1.0.9); `speed-control` годинником.
- Мобільна версія: безкоштовна з рекламою, покупки — повна гра, паки мап (Lands Down Under).

## Варіації й родичі
- [Mini Motorways](../build-sim/mini-motorways.md) — той самий каркас (випадкові будинки, будівлі за кольором, бюджет плиток, тунелі), але з машинами й таймером переповнення; [Mini Metro](mini-metro.md) — лінії між станціями.
- [Flow Free](flow-free.md) — зʼєднати пари кольору без перетинів, але статично й без бюджету.
- Teeny Tiny Town — попередня гра тієї самої студії.
- Осі варіацій: **хто рухається мережею: ніхто (миттєва доставка) / машини (Motorways) / поїзди (Metro)** · **бюджет: спільний запас / окремий на тип** · **перетин: заборонено / тунель / міст** · **ліміт підʼєднань до вузла: нема / N точок**.

## Цікавинки для курсу
- Малювання лінії по клітинах з бюджетом частин і забороною перетину — 🌳 (path-drawing + лічильник).
- Ліміт точок підʼєднання у вузла (ступінь вершини) — ☘️.
- Перевірка «будинок зʼєднано зі станцією свого кольору» BFS по лініях з урахуванням тунелів — 🥉.
- Будинок сам повертається входом до лінії — ☘️, але гарне правило «стан від дії гравця».
- Випадковий спавн будинків у вільних клітинах з наростанням темпу + кнопка-годинник пауза/прискорення — 🌳.
- Повернення вартості при зносі будівлі — ☘️.

## Мапа на каталог
- Є: `path-drawing` · `path-cut` (стирання лінії, ?) · `spawn-random-cell` (будинки) · `impassable-cells` (перешкоди, ?) · `game-pause` · `leaderboard` · `daily-puzzle` · `level-select` (мапи) · `mode-select` · `achievements-window` · `theme-select` · `game-settings` · `tutorial-window` · `shop-window` · `game-over-continue` · `game-screen` · `end-screen` · `main-menu` · `save-progress`.
- Уже запропоновані іншими файлами: `+track-budget` (Mini Motorways, Railbound) · `+color-matched-delivery` · `+span-crossing-tool` (тунель) · `+no-crossing-edges` (Sprouts) · `+vertex-degree-cap` (Sprouts: ліміт ліній у точки) · `+speed-control`.
- **Нема** → пропозиції карток:
  - `+face-on-connect` «Будинок повертається входом до проведеної лінії» · entities/state · ☘️.
  - `+refund-building` «Знести будівлю з поверненням вартості» · game-logic · ☘️.
  - `+power-up-tools` «Штучні інструменти: тунель, розвилка, поворот, обмін» · entities/interact · 🌳 · слоти {tools: list}.
  - `+network-highlight` «Підсвітка мережі під курсором» (1.1.6) · interface/hud · ☘️.

## Пропозиції до словників
- `+trigger:connected` — лінія замкнула шлях між двома вузлами (будинок ↔ станція); уже пропонували інші файли.
- `+effect:extend_path` — подовжити лінію на клітину (тут записано як `place(line)`).
- `+effect:refund` — повернути вартість знесеного (поки `give`).
- `+ui:clock-button` — годинник: тап — пауза, утримання — прискорення.
- `+feature:revive-penalty` — продовжити після поразки ціною штрафу.

## Джерела
- ⭐ [Steam: Tiny Connections](https://store.steampowered.com/app/2736650/Tiny_Connections/) — опис правил: сітка, кольори, обмежені частини, тунелі, без перетинів, ліміт точок підʼєднання, daily/weekly, лідерборди.
- [App Store](https://apps.apple.com/app/id6464590876) — інструменти (tunnels, junctions, house rotations, swaps), історія версій 1.0.0 (08.11.2023) … 1.3.4, відгук із відповіддю розробника про годинник.
- [Steam News: The Big Update & Rework](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1796631172374332): «Pipes and grids now share a single resource pool», «You can only draw from stations, cities, or existing lines», ротатори прибрано; Patch 1.1.8 — знесення станцій з поверненням.
- [Pocket Gamer](https://www.pocketgamer.com/tiny-connections/upcoming/) — запуск 9.11.2023, мапи-країни, челенджі, дальтонічний режим.
- YouTube: пошук «Tiny Connections gameplay».

## Непевне
- (?) Умова поразки й формула рахунку: джерела кажуть лише «racing the clock», лідерборди і revive; «будинок без досяжного підʼєднання = програш» — з підсумку пошуку, сторінки не бачила.
- (?) Як саме працює розвилка (junction) і чи тунель проходить під іншими лініями.
- (?) Розміри будинків і станцій у клітинах, частота появи будинків, скільки точок підʼєднання в станції.
- (?) Чи стирається лінія drag-ом назад; чи лінія іншого кольору до станції блокується.
- (?) Рік: перший реліз — iOS 8.11.2023; Steam — 11.04.2024.
