---
title: Booty
slug: booty
aka: [Jolly Roger]
family: grid-platformer
also: [maze-arcade]
klass: avatar
axes:
  field: square
  time: realtime
  opponent: none
  info: full
  random: none
  goal: collect
year: 1984
platforms: [ZX Spectrum, C64, Amstrad CPC, C16]
links:
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/Booty_(video_game)", best: true, note: "20 екранів-трюмів, двері з номером і ключ з тим самим номером, пірати, папуги, скарби-пастки, 3 життя, 45 с на фінальний ключ"}
  - {kind: other, url: "https://spectrumcomputing.co.uk/zxsr.php?id=633", note: "тексти оглядів 1984–85: лише один ключ у руках, ліфти й драбини, люки, підлога, що зникає, односторонні двері"}
  - {kind: other, url: "https://spectrumcomputing.co.uk/entry/633/ZX-Spectrum/Booty", note: "картка ZX: автор John F. Cain, перевизначення клавіш, прихована міні-гра з водолазом, мапа, список оглядів"}
  - {kind: other, url: "https://www.c64-wiki.com/wiki/Booty", note: "C64: керування, бронзовий/срібний/золотий ключі, люки, смерть від падіння, чіт, пауза й музика"}
  - {kind: other, url: "https://worldofspectrum.org/pub/sinclair/games-info/b/Booty.txt", note: "інструкція ZX: Jim the Cabin Boy, ключі, 45 секунд, скарби-пастки"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Booty+ZX+Spectrum+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 50
mechanics: [move-by-input, keyboard-controls, controls-remap, gravity-fall, ladder-climb, carrier-platform, key-and-door, item-pickup, collect-all, enemy-patrol, touch-death, environment-death, player-death, time-out, progress-acceleration, event-points, game-pause, music-toggle, cheat-codes, game-screen, +flip-screen-rooms, +numbered-key-door, +single-key-carry, +booby-trapped-pickup, +trapdoor-fake-floor, +crumbling-floor, +door-to-room-landing, +final-key-countdown, +hidden-minigame]
proposes: ["+trigger:picked_timer", "+card:numbered-key-door", "+card:single-key-carry", "+card:booby-trapped-pickup", "+card:door-to-room-landing", "+card:final-key-countdown"]
author: opus
date: 2026-11-23
---

# Booty — юнга Джим обходить 20 трюмів піратського корабля: ключ із номером відчиняє лише двері з тим самим номером

## Суть
Однокористувацький платформер-«екран» Firebird (1984): корабель складається з 20 трюмів-екранів, у кожному скарби, драбини, ліфти, пірати й двері. Головна головоломка — **логістика ключів**: двері пронумеровані, відчиняє їх лише ключ із тим самим номером, а нести можна **лише один ключ** за раз. Частина скарбів заміновані й вибухають за мить після взяття, частина дверей веде в повітря чи в море. Коли зібрано все, лишається 45 с, щоб знайти бронзовий ключ, і цикл починається знову, швидше й небезпечніше.

## Поле і час
- Корабель — 20 нескролених екранів-трюмів (flip-screen), вид збоку; екран зібраний з тайлів: палуби, драбини, ліфти, двері (за оглядами — кілька ярусів-кімнат на трюм; Crash каже «8 кімнат», PCN — «4 рівні»).
- Перехід між трюмами — через двері: Джим зʼявляється в іншому трюмі, і від того, куди саме він потрапив, залежить подальший маршрут; частина дверей односторонні (Sinclair Programs).
- Real-time: вороги, ліфти й горизонтальні платформи рухаються самі, кожен ліфт зі своєю швидкістю.
- Після трьох проходів набору скарбів (бронзовий → срібний → золотий ключ) зростає швидкість і кількість небезпек (C64-wiki).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Джим (юнга) | player | 3 життя; несе 0/1 ключ | ходить ліво/право, лізе драбинами; не стрибає й не має зброї (C64-wiki) |
| Скарб (booty) | pickup | тип → очки | береться проходом повз; зменшує залишок скарбів |
| Скарб-пастка | hazard | ~1 с запалу | після взяття вибухає; хто поруч — втрачає життя |
| Ключ з номером | pickup | номер n | береться проходом; лише один у руках |
| Двері з номером | gate | номер n | відчиняються лише ключем n |
| Двері в інший трюм | gate | ціль; одно-/двосторонні | вхід кнопкою Fire; переносять Джима в інший трюм, іноді в повітря чи в море |
| Драбина | terrain | — | вертикальний рух вгору/вниз |
| Ліфт | platform | швидкість | рухається вертикально, везе того, хто стоїть |
| Горизонтальна платформа | platform | — | рухається туди-сюди, везе Джима |
| Люк (trap door) | hazard | — | Джим провалюється й гине |
| Підлога, що зникає | terrain | ~1–2 с | зникає за мить після того, як на неї стали |
| Пірат-привид | enemy | з шаблею | патрулює свою кімнату; може перекрити доступ до скарбу |
| Корабельний щур | enemy | — | бігає палубою; дотик — смерть |
| Папуга капітана | enemy | — | літає кораблем; дотик — смерть |
| Бронзовий / срібний / золотий ключ | pickup | 45 с | зʼявляється після збору всіх скарбів; відкриває наступний, складніший набір |
| Палуба / стіна | static | — | опора й перешкода |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(left|right)` → ЯКЩО `free(next_cell)` → ТО `move(jim, dir)`.
- КОЛИ `input(up|down)` → ЯКЩО `cell(here, ladder)` → ТО `move(jim, up|down)`.
- КОЛИ `tick` → ЯКЩО `not supported(jim)` → ТО `fall(jim)`.
- КОЛИ `contact(jim, booty)` → ТО `pickup`, `score(by_type)`, `counter(booty_left, -1)`.
- КОЛИ `picked(jim, trapped_booty)` → ТО `timer(start, ~1 s)`, потім `explode(area)`; КОЛИ `contact(jim, explosion)` → ТО `lives(-1)`.
- КОЛИ `contact(jim, key[n])` → ЯКЩО `not has(jim, key)` → ТО `pickup`; інакше `custom: «другий ключ не взяти — лише один у руках»`.
- КОЛИ `contact(jim, door[n])` → ЯКЩО `has(jim, key[n])` → ТО `disappear(door[n])`; інакше `block`.
- КОЛИ `input(fire)` → ЯКЩО `cell(here, hold_door)` → ТО `teleport(jim, target_hold)`.
- КОЛИ `custom: «двері вивели в повітря або в море»` → ТО `lives(-1)`.
- КОЛИ `enter(jim, platform)` → ТО `custom: «платформа/ліфт везе Джима»`.
- КОЛИ `enter(jim, vanishing_floor)` → ТО `timer(start, ~1–2 s)`, потім `disappear(vanishing_floor)`.
- КОЛИ `enter(jim, trap_door)` → ТО `lives(-1)`.
- КОЛИ `contact(jim, pirate|rat|parrot)` → ТО `lives(-1)`, `respawn(jim, first_hold)`.
- Пірати: `custom: «патруль у межах своєї кімнати»`; щур — палубою; папуга — у польоті кораблем.
- КОЛИ `all_gone(booty)` → ТО `timer(start, 45 s)`, `spawn_at(bronze_key, hidden_place)`.
- КОЛИ `picked(jim, bronze_key)` → ТО `custom: «новий набір скарбів»`, `speed(all_enemies, +)` (далі — срібний, золотий ключ).
- КОЛИ `counter(lives, ==, 0)` → ТО `game_over`.
- Перемога: зібрати всі скарби й знайти фінальний ключ за 45 с; гра йде циклом із наростанням. · Поразка: 3 життя вичерпано. · Рахунок: очки за скарби за типом.

## Керування і ввід
- Ліво/право — хода; вгору/вниз — драбини; Fire — пройти задніми дверима в інший трюм (і взяти ключ на C64).
- ZX: Cursor, Kempston, Interface 2, клавіші перевизначаються.
- C64: джойстик; F3 — музика, F5 — пауза, Space — продовжити.
- Стрибка нема: висота долається лише драбинами й ліфтами (за C64-wiki).

## Вікна, меню, HUD
- `splash-screen` — титул (Firebird).
- `help-window` — екран інструкцій у грі (є знімок «Booty-RUN-2» на Spectrum Computing) (?).
- `settings-window` (`options-controls`) — перевизначення клавіш / вибір джойстика (ZX).
- `game-screen`: поточний трюм; HUD — `score`, `lives`, номер трюму (?), ключ у руках (?), `timer-countdown` під час 45 с (?).
- `pause-menu` — пауза F5 (C64).
- `end-screen` — кінець гри (?).
- Прихований `custom-window`: міні-гра водолаза (20 золотих рибок, не торкатись інших істот, повітря).
- Переходи: титул → (інструкції) → гра; двері → інший трюм; 0 життів → кінець гри.

## Фічі поза полем
- `music-toggle` і `pause` (C64).
- `remap-controls` (ZX: перевизначення клавіш, кілька інтерфейсів джойстика).
- `cheat-codes`: K+E+V+I+N — нескінченні життя (C64).
- Прихована міні-гра водолаза під кораблем: на ZX — лише з Currah MicroSpeech або через POKE 52796,24 і POKE 52797,03.
- Одна складність; прогресія — цикл бронзовий → срібний → золотий ключ зі зростанням швидкості.
- Збережень, паролів, вибору рівня нема (?).

## Варіації й родичі
- Порти: C64 і C16 (Kevin Moughtin), Amstrad CPC (Paul Johnston, Melvyn Wright); фанатський «Booty — The Remake» (ZX 128K, salvaKantero, 2019).
- Родичі: [manic-miner](manic-miner.md) (екрани, предмети → вихід), [jet-set-willy](jet-set-willy.md) (корабель як мережа кімнат), [montezumas-revenge](montezumas-revenge.md) (ключі й двері кольорів), [lode-runner](lode-runner.md) (зібрати все → вихід), [mappy](mappy.md) (двері як основна механіка).
- Осі варіацій:
  - **ключ ↔ двері**: колір (Montezuma) / номер (Booty) / один ключ на всі;
  - **скільки ключів несеш**: інвентар (Chip's Challenge) / лише один (Booty);
  - **двері між екранами**: край екрана (Manic Miner, JSW) / двері-телепорт з «приземленням» не туди (Booty);
  - **скарб**: завжди безпечний / частина — пастки із запалом.

## Цікавинки для курсу
- Граф кімнат з нумерованими дверима й ключами + «лише один ключ у руках» — 🥉 (стан = кімната + ключ; гарне завдання на BFS по станах).
- Розвʼязувач порядку збору ключів: досяжність з обмеженням «один ключ» і односторонніми дверима — 🥇.
- Скарб-пастка: підбір запускає таймер вибуху — 🌳.
- Двері-телепорт, що можуть вивести в повітря чи в море — 🌳.
- Підлога, що зникає, і люк — ☘️ кожна.
- Фінальний відлік 45 с після «зібрано все» + цикл з прискоренням — 🌳.

## Мапа на каталог
- Є: `move-by-input` · `keyboard-controls` · `controls-remap` · `gravity-fall` · `ladder-climb` · `carrier-platform` (ліфти, платформи) · `key-and-door` · `item-pickup` · `collect-all` · `enemy-patrol` · `touch-death` · `environment-death` (море, люк, вибух) · `player-death` (3 життя) · `time-out` (45 с) · `progress-acceleration` · `event-points` · `game-pause` · `music-toggle` · `cheat-codes` · `game-screen`.
- **Нема** → пропозиції карток:
  - `+flip-screen-rooms` — уже пропонована в корпусі (Manic Miner, JSW).
  - `+numbered-key-door` «Двері з номером, ключ із тим самим номером» · entities/interact · ☘️ · дитина `key-and-door`, слот {match: color|number}.
  - `+single-key-carry` «У руках лише один ключ» · entities/state · 🌳 · родич `inventory-limit` з місткістю 1.
  - `+booby-trapped-pickup` «Предмет-пастка вибухає після взяття» · entities/interact · 🌳 · слот {fuse}.
  - `+door-to-room-landing` «Двері переносять в іншу кімнату, місце приземлення може вбити» · entities/move · 🌳.
  - `+final-key-countdown` «Після збору всього — таймер на фінальний предмет» · game-logic/win · ☘️.
  - `+trapdoor-fake-floor`, `+crumbling-floor` — уже пропоновані в корпусі.
  - `+hidden-minigame` «Прихована міні-гра» · interface/menus · ☘️.

## Пропозиції до словників
- `+trigger:picked_timer` — відкладений наслідок взяття предмета (скарб-пастка вибухає за ~1 с); зараз — `picked` + `timer`.
- `+card:numbered-key-door`, `+card:single-key-carry`, `+card:booby-trapped-pickup`, `+card:door-to-room-landing`, `+card:final-key-countdown` — див. «Мапу на каталог».

## Джерела
- ⭐ [Wikipedia: Booty (video game)](https://en.wikipedia.org/wiki/Booty_(video_game)) — 20 екранів, нумеровані ключі й двері, пірати, папуги, скарби-пастки, 3 життя, 45 с на фінальний ключ, прихований рівень водолаза.
- [ZX Spectrum Reviews: Booty](https://spectrumcomputing.co.uk/zxsr.php?id=633) — огляди Crash, PCN, Your Spectrum, Sinclair Programs: один ключ у руках, ліфти й драбини, люки й підлога, що зникає, односторонні двері, повернення в перший трюм.
- [Spectrum Computing: Booty](https://spectrumcomputing.co.uk/entry/633/ZX-Spectrum/Booty) — автор, керування, POKE міні-гри, мапа, огляди.
- [C64-Wiki: Booty](https://www.c64-wiki.com/wiki/Booty) — версія C64: керування, бронзовий/срібний/золотий ключі, люки, утоплення, чіт, F3/F5.
- [World of Spectrum: Booty.txt](https://worldofspectrum.org/pub/sinclair/games-info/b/Booty.txt) — інструкція ZX.
- YouTube: пошук «Booty ZX Spectrum gameplay».

## Непевне
- (?) C64-wiki пише про кольорові ключі каюти й ключі бронза/срібло/золото; Crash і Wikipedia — про номери на дверях і ключах (ZX). Можливо, версії відрізняються.
- (?) Що стається з ключем у руках, коли береш інший, і чи витрачається ключ на дверях; C64-wiki: ключ «лишається в кімнаті», вийшов з ним — втратив.
- (?) Вороги: Crash — пірати зберігають позиції, коли виходиш і вертаєшся; C64-wiki — вороги скидаються. Рух папуги й щура — детермінований чи випадковий — не перевірено (`random: none` — припущення).
- (?) Смерть → повернення в перший трюм — лише Your Spectrum; чи так у всіх версіях.
- (?) Падіння: C64-wiki згадує смерть навіть від малого падіння; на ZX — не перевірено.
- (?) Що стається, якщо 45 с вичерпано; таблиця очок за типи скарбів; склад HUD і наявність таблиці рекордів.
