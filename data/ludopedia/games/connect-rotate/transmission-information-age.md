---
title: "Transmission: Information Age"
slug: transmission-information-age
aka: [Transmission, «Передача»]
family: connect-rotate
also: []
klass: puzzle
axes:
  field: graph
  time: static
  opponent: none
  info: full
  random: none
  goal: constraints
year: 2014
platforms: [iOS, Android, web]
links:
  - {kind: official, url: "https://loju.co.uk/transmission.html", best: true, note: "Loju: «Levels are completed by placing signals between the on-screen components», 70 рівнів, 7 світів, 146 зірок, скриншоти й трейлер"}
  - {kind: other, url: "https://jayisgames.com/review/transmission.php", note: "JayIsGames: кола передають, квадрати лише приймають, кубики інформації в потрібній кількості, необовʼязкові цілі; коментарі про петлі й видалення ребер"}
  - {kind: other, url: "https://loju.co.uk/press/transmission.html", note: "пресфакти: жовтень 2014, онлайн/iOS/Android, автори"}
  - {kind: youtube, url: "https://www.youtube.com/watch?v=wX7eJjr-nOE", note: "трейлер (з пресс-сторінки Loju)"}
  - {kind: other, url: "https://apps.apple.com/app/id917778256", note: "App Store: передавачі й приймачі, мапа світів з кількома шляхами, «gadgets and gizmos» кожної мережі, історія версій"}
  - {kind: other, url: "http://play.google.com/store/apps/details?id=com.lojugames.games.transmission", note: "Google Play (сторінка у фетчі не розкрилась)"}
stage: v1
coverage: 30
mechanics: [cell-click, connectivity-check, completion-detection, level-bank, level-unlock, world-map, achievements-window, leaderboard, save-progress, game-screen, +signal-propagation, +optional-objectives, +stars-rating, +min-edges-objective, +directed-edge-draw, +edge-remove-click, +history-factoids]
proposes: ["+effect:draw_edge", "+trigger:delivered", "+axis:signal=cube-flow", "+card:min-edges-objective", "+card:directed-edge-draw"]
author: opus
date: 2026-11-23
---

# Transmission: Information Age — проводь звʼязки між вузлами, щоб кубики інформації дійшли від кіл до квадратів у потрібній кількості

## Суть
Пазл-граф від Loju для галереї Information Age лондонського Science Museum. На екрані — вузли: **кола** можуть передавати, **квадрати** лише приймають; гравець проводить звʼязки між ними, і «кубики» інформації течуть мережею. Рівень пройдено, коли кожен приймач отримав потрібну кількість. Кожен світ — одна мережа історії звʼязку (від телеграфа до broadcast Wi-Fi) зі своїми пристроями. Межа сімʼї: поле — не сітка, а граф з вузлами на екрані; родичі — [Shannon switching](shannon-switching.md) і [Mini Metro](mini-metro.md).

## Поле і час
- Поле — набір вузлів на площині (`field: graph`): кола-передавачі й квадрати-приймачі; ребра малює гравець.
- Час статичний: розстановка звʼязків — хід; потім (?) кубики анімовано біжать ребрами.
- 70 рівнів у 7 світах; мапа світів з кількома шляхами (App Store), кожна серія відкривається фактом з історії звʼязку.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Коло (передавач) | source (⏳) | кубики інформації (?) | може передавати: відсилає кубики по ребрах, що від нього виходять |
| Квадрат (приймач) | sink (⏳) | потрібна кількість кубиків (?) | лише приймає; ребро з нього не почати |
| Звʼязок (ребро) | mark | напрям коло → вузол (?) | малюється мишею/пальцем між вузлами; клік по ньому — прибрати |
| Кубик інформації | resource | — | одиниця сигналу; біжить ребром від кола до вузла |
| Пристрої світу («gadgets and gizmos») | static | за світом | (?) змінюють правила мережі в кожному світі — подробиць у джерелах нема |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(drag, circle → node)` → ТО `custom: «нове ребро коло → вузол»`.
- КОЛИ `input(drag, square → node)` → ТО `block` — квадрат не передає.
- КОЛИ `input(click, edge)` → ТО `disappear(edge)` (зі слів коментатора JIG: «clicking on edges to remove them»).
- КОЛИ `custom: «ребро коло → вузол існує»` → ТО `custom: «кубики інформації течуть ребром»`, `counter(cubes[target], +n)` (?).
- КОЛИ `pattern(loop_closed)` → ТО `custom: «нічого: петля не створює нової інформації»` (коментар: «Sending the information around in a circle does nothing»).
- КОЛИ `all_constraints_met` — кожен квадрат має потрібну кількість кубиків → ТО `win`, `next_level`.
- КОЛИ `win` → ЯКЩО `counter(edges, <=, best)` → ТО `custom: «зірка за найменше звʼязків»`.
- КОЛИ `win` → ЯКЩО `custom: «кубики лишились на потрібному колі»` → ТО `custom: «зірка за додаткову ціль»` (?).
- Перемога: усі приймачі заповнені · Поразка: нема · Рахунок: 146 зірок на 70 рівнів (за необовʼязкові цілі).

## Керування і ввід
- Миша / дотик: тягнути від кола до іншого вузла — ребро; клік по ребру — прибрати.
- Undo нема — у відгуках App Store просять кнопку undo (?).

## Вікна, меню, HUD
- `main-menu` → `map-window` — мапа 7 світів з розгалуженими шляхами; `puzzle-select` (?) — рівні світу зі зірками.
- `custom-window` — факт з історії звʼязку на початку серії; дрібниці між рівнями (JIG).
- `game-screen`: вузли, ребра, (?) лічильники кубиків на вузлах, цілі рівня (зірки).
- `end-screen` (?) — рівень пройдено, зароблені зірки.
- `achievements-window`, `leaderboard` — трофеї гри й Game Center.

## Фічі поза полем
- `world-map` з кількома шляхами, `level-unlock` світів, `stars-rating` (146 зірок), `achievements`, `leaderboard-online` (Game Center), `cloud-save` (iCloud з 1.4.0).
- Освітній шар: факти про мережі (телеграф, телефон, … , Wi-Fi) — гра зроблена для музейної галереї.
- Безкоштовна, без покупок; музика David Kanaga.

## Варіації й родичі
- [Shannon switching / Bridg-It](shannon-switching.md) — гра на графі зʼєднання терміналів; [Mini Metro](mini-metro.md) — лінії між станціями з потоками пасажирів.
- [Electric Box](electric-box.md) — енергія від джерела до цілі через пристрої (сітка).
- Осі варіацій: **напрям ребра: однобічний (коло → квадрат) / двобічний** · **вузол: лише приймає / передає далі** · **оцінка: розвʼязано / мінімум ребер / додаткові цілі**.

## Цікавинки для курсу
- Граф вузлів на площині + малювання ребер drag-ом між вузлами — 🌳.
- Потік «кубиків» по орієнтованих ребрах з перевіркою квот на приймачах — 🥉 (симуляція потоку, петлі без розмноження).
- Зірка «мінімум ребер» — порівняння з найкращим відомим розвʼязком — ☘️.
- Розвʼязувач: мінімальний набір ребер, що задовольняє квоти — 🥇 (пошук по підмножинах ребер / потоки).

## Мапа на каталог
- Є: `cell-click` (клік по ребру) · `connectivity-check` (найближче до доставки по мережі) · `completion-detection` · `level-bank` · `level-unlock` · `world-map` · `achievements-window` · `leaderboard` · `save-progress` · `game-screen`.
- Уже запропоновано: `+signal-propagation` · `+optional-objectives` · `+stars-rating`.
- **Нема** → пропозиції карток:
  - `+min-edges-objective` «Зірка за найменше ребер / зʼєднань» · game-logic/score · ☘️.
  - `+directed-edge-draw` «Ребро тягнеться лише від вузла-передавача» · interface/input · 🌳.
  - `+edge-remove-click` «Клік по ребру прибирає його» · interface/input · ☘️.
  - `+history-factoids` «Факт-картка перед серією рівнів» · interface/menus · ☘️.

## Пропозиції до словників
- `+effect:draw_edge` — провести ребро між двома вузлами (уже пропонували Sprouts і ін.).
- `+trigger:delivered` — сигнал / вантаж дійшов до приймача.
- `+axis:signal=cube-flow` — сигнал як дискретні кубики, що течуть ребрами.

## Джерела
- ⭐ [Loju: Transmission](https://loju.co.uk/transmission.html) — офіційна сторінка: суть, 70 рівнів, 7 світів, 146 зірок, скриншоти.
- [JayIsGames: Transmission](https://jayisgames.com/review/transmission.php) — «Each circle can transmit and each square can only receive», «correct amounts of information, represented with glowing cubes», цілі «fewest connections possible»; коментарі про петлі й видалення ребер.
- [Loju press](https://loju.co.uk/press/transmission.html) — жовтень 2014, платформи, автори (Jon Mallinson, Luke Holland, David Kanaga), трейлер.
- [App Store](https://apps.apple.com/app/id917778256) — «create communication networks», мапа світів з кількома шляхами, трофеї, Game Center, iCloud.

## Непевне
- (?) Чи кола лише відсилають власні кубики, чи й пересилають отримані (черга пошуку записала «круглі — трансивери (транзит)»; JIG каже лише «can transmit»).
- (?) Скільки кубиків передає одне ребро; чи кількість на вузлах показано числом.
- (?) Пристрої світів (супутники, вежі, Wi-Fi-мовлення) — жодне джерело правил не описує.
- (?) «Leaving info cubes on the right circle» як друга зіркова ціль — з огляду JIG, механіку не розписано.
- (?) Чи є undo / рестарт рівня; рік: App Store 1.0 — 15.10.2014.
