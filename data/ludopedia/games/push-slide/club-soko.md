---
title: Club Soko
slug: club-soko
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
platforms: [Windows, macOS, Linux, iOS, Android, web]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/3346410/Club_Soko/", best: true, note: "опис: Мод-графітниця, вишибали й п'яні відвідувачі, 100+ пазлів, 11 видів деталей, 6 розділів, undo, таємні кімнати; трейлер"}
  - {kind: other, url: "https://www.pocketgamer.com/club-soko/review/", note: "огляд: таємні двері на танцполі, вишибали штовхають на 1, «обіймашки» переносять, хтось перекидає крізь ноги, колонки — стіна для зсувів"}
  - {kind: other, url: "https://indiegames.substack.com/p/rave-shuffle-club-soko", note: "огляд демо: мета — люк, вишибали зіштовхують з клітини, рейверки переносять, undo і рестарт"}
  - {kind: other, url: "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3346410&count=30&maxlength=0", note: "новини Steam: патч 1.1.0 (headbanger, goth, oneway-плитки, щупальця), доступність, ланцюги зсувів, undo рестарту"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Club+Soko+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 40
mechanics: [move-4dir, keyboard-controls, swipe-gestures, push-object, impassable-cells, one-way-cell, reach-exit, undo-redo, restart-level, level-select, sequential-levels, move-counter, background-music, +push-chain, +npc-displace-avatar, +jump-over, +undo-through-restart, +secret-area, +story-chapters, +content-toggle]
proposes: ["+card:npc-displace-avatar", "+feature:undo-through-restart", "+feature:content-toggle", "+ui:swipe-indicator"]
author: opus
date: 2026-11-23
---

# Club Soko — Sokoban у нічному клубі: замість ящиків — відвідувачі, а вишибали й «обіймашки» самі зсувають героїню

## Суть
Покроковий Sokoban (Miracle Tea, 2026) про графітницю Мод, що пробирається підземним клубом до люка на нижній поверх, лишаючи теги на стінах. Головна відмінність від класики — **фігури на полі діють на гравця самі**: вишибала відштовхує героїню на клітину, «обіймашка» переносить на сусідню, ще хтось перекидає крізь ноги. Частину відвідувачів можна штовхати, колонки-динаміки поводяться як стіна, а в пізніх пазлах зсуви передаються ланцюгом від персонажа до персонажа.

## Поле і час
- Квадратна сітка танцполу; пазл займає один екран, розділ — поверх клубу, люк веде глибше.
- Шари: підлога (звичайна / одностороння плитка) + персонажі й колонки + люк.
- Покроково: хід = крок Мод і реакції фігур, викликані ним (Steam: «Playable without Timed Input»); фігури анімуються по черзі (патч 1.1.0: headbanger чекає анімації goth).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Мод | player | — | крок 4 напрямки; штовхає частину персонажів і обʼєктів |
| Вишибала | neutral | — | стоїть на місці; відштовхує Мод на 1 клітину (тригер — (?)) |
| «Обіймашка» / рейверка | neutral | — | переносить Мод на сусідню клітину (тригер — (?)) |
| Персонаж з «проходом крізь ноги» | neutral | — | Мод, що ступає на нього, опиняється за ним |
| Пʼяний відвідувач | object | — | штовхається на 1; стоїть як стіна для інших зсувів; може взаємодіяти з іншими рухомими персонажами |
| Колонка-динамік | static | — | стіна для зсувів: Мод не можуть зіштовхнути на її клітину; чи штовхає її сама Мод — (?) |
| Headbanger | object | — | штовхається; має власний рух після інших фігур (?) |
| Goth | neutral | — | дія з анімацією, після якої рушає headbanger (?) |
| Одностороння плитка | terrain | активна / неактивна | прохід в один бік, коли активна (?) |
| Щупальця | hazard | видимі / сховані | стан зберігається через undo й рестарт (патч 1.1.0); поведінка — (?) |
| Люк (таємні двері) | static | — | ціль пазла: Мод ставить тег і спускається нижче |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next)` → ТО `move(maude, dir)`, `counter(steps, +1)`.
- КОЛИ `contact(maude, clubgoer)` → ЯКЩО `free(cell_behind_b)` → ТО `push`; інакше `block`.
- КОЛИ `contact(maude, speaker)` → ТО `block` (?).
- КОЛИ `adjacent(maude, bouncer)` (?) → ТО `move(maude, dir_from_b)` — на 1 від вишибали; ЯКЩО `occupied(target_cell, speaker)` → ТО `block`.
- КОЛИ `adjacent(maude, hugger)` (?) → ТО `move(maude, dir_of_hug)` — на сусідню клітину в обіймах.
- КОЛИ `enter(maude, leg_jumper)` → ТО `teleport(maude, cell_behind_b)`.
- КОЛИ `after(move(maude))` → ЯКЩО `custom: «нова клітина теж поруч зі зсувачем»` → ТО `custom: «зсув передається далі ланцюгом»` (пізні пазли).
- КОЛИ `enter(maude, trapdoor)` → ТО `custom: «тег на стіні»`, `win`, `next_level`.
- КОЛИ `input(undo)` → ТО `undo`; КОЛИ `input(restart)` → ТО `restart`; після рестарту `undo` повертає стан до нього.
- Перемога: Мод на люку. · Поразка: нема; глухий кут — undo або рестарт. · Рахунок: кількість кроків розвʼязку (пазл-меню й досягнення на мінімум ходів).

## Керування і ввід
- Клавіатура: крок 4 напрямки; геймпад — D-pad або будь-який із двох стіків.
- Лише миша: свайп мишею з опційним індикатором свайпу.
- Тач (iOS, Android): свайп; опційно — екранні кнопки.
- Кнопки undo й рестарту; тривале натискання на назву пазла (мобільні) показує його лічильник ходів.

## Вікна, меню, HUD
- `main-menu` → `level-select` → `game-screen`.
- `level-select` — розділи й пазли з номерами й назвами («Bostons», «Venus and Bacchus», «New Years Day»…); у тлі — crowd surfers; відкриті камео-персонажі.
- `game-screen` — поле; HUD: `move-counter` (опційний «Step Counter» з налаштувань доступності).
- `pause-menu` — номер і назва пазла, кількість ходів, за яку його вже розвʼязано.
- `settings-window` / `options-accessibility` — Swipe Indicator, On-Screen Buttons, Step Counter, puke-toggle, chill music mode; перемикачі показують «On» замість «X».
- `dialogue-window` — кат-сцени між розділами.
- `credits-window` — титри з лічильником знайдених секретів.
- Переходи: main-menu → level-select → game-screen → (люк) наступний пазл; кінець розділу → кат-сцена.

## Фічі поза полем
- `levels-sequential`: 100+ пазлів у 6 розділах, кожен зі своєю музикою; `level-select`.
- `undo` без ліміту (?) + `restart-level` + undo рестарту.
- `collectibles`: 2 види таємних кімнат; таємні пазли відкривають 13 камео-персонажів з інших інді-ігор.
- `achievements` (57 у Steam, частина — на мінімум ходів); `cloud-save`, «Save Anytime».
- Доступність: `touch-controls`, режим лише миші, екранні кнопки, лічильник кроків; puke-toggle (блювоту на спрайтах замінено водою — для еметофобії).
- `music-toggle`-подібний «chill music mode»; субтитри кількома мовами; зін.
- Демо на Steam і Newgrounds (у браузері).

## Варіації й родичі
- Родичі: [Sokoban](sokoban.md) (персонажі замість ящиків); [Hermitage](hermitage.md) — нерухомі восьминоги діють на сусіднього героя; [Helltaker](helltaker.md) — Sokoban, де фігури поля — скелети, а мета — дійти до персонажа.
- Осі варіацій:
  - **хто кого рухає**: лише гравець штовхає / фігури поля самі зсувають гравця (вишибала, обійми, прохід крізь ноги);
  - **стіна для зсуву**: стіна блокує все / колонка блокує лише зсуви, яких зазнає гравець;
  - **ланцюг**: зсув одноразовий / передається від персонажа до персонажа.

## Цікавинки для курсу
- Персонажі-зсувачі: таблиця «хто куди переносить гравця» як дані — 🌳.
- Ланцюг зсувів між персонажами з перевіркою, що він не зациклюється — 🥉.
- Undo, що вміє скасувати й сам рестарт (рестарт — теж запис в історії) — 🌳.
- Перемикач вмісту (блювота → вода) як шар скіна поверх тієї самої логіки — ☘️.
- Лічильник кроків і рекорд «розвʼязано за N ходів» у меню пазла — ☘️.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls` ↔ крок; `swipe-gestures` ↔ тач і миша; `push-object` ↔ відвідувачі; `impassable-cells` ↔ колонки; `one-way-cell` ↔ oneway-плитки; `reach-exit` ↔ люк; `undo-redo` + `restart-level` ↔ undo/рестарт; `level-select` + `sequential-levels` ↔ розділи й пазли; `move-counter` ↔ Step Counter; `background-music` ↔ музика розділів.
- **Нема** → пропозиції карток:
  - `+push-chain` (вже пропонована) — тут ланцюг зсувів між персонажами.
  - `+jump-over`, `+undo-through-restart`, `+secret-area`, `+story-chapters` — уже пропоновані корпусом.
  - `+npc-displace-avatar` «Фігура поля сама зсуває аватара» · entities/interact · 🌳 · слот {offset}.
  - `+content-toggle` «Перемикач вмісту для чутливих гравців» · interface/settings · ☘️.

## Пропозиції до словників
- `+card:npc-displace-avatar` — вишибала / обійми / прохід крізь ноги.
- `+feature:undo-through-restart` — рестарт теж можна скасувати.
- `+feature:content-toggle` — заміна неприємних спрайтів (еметофобія).
- `+ui:swipe-indicator` — підказка напряму свайпу для керування мишею.

## Джерела
- ⭐ [Steam: Club Soko](https://store.steampowered.com/app/3346410/Club_Soko/) — опис і фічі (100+ пазлів, 11 видів деталей, 6 розділів, 13 камео, 2 види таємних кімнат, undo, puke-toggle), категорії керування, трейлер.
- [Pocket Gamer: огляд](https://www.pocketgamer.com/club-soko/review/) — таємні двері на танцполі; вишибали, обійми, прохід крізь ноги, колонки як стіна для зсувів; 4.5/5.
- [Indie Games Plus: демо](https://indiegames.substack.com/p/rave-shuffle-club-soko) — люк як мета, поведінка вишибал і рейверок, undo й рестарт.
- [Steam News API](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3346410&count=30&maxlength=0) — патчі 1.1.0/1.1.1, «Accessibility of Club Soko», Next Fest (ланцюги зсувів, undo рестарту).
- [Pocket Gamer: запуск на мобільних](https://www.pocketgamer.com/club-soko/ios-android-launch/) — iOS і Android; вишибали, пʼяниці й міми як перешкоди.

## Непевне
- (?) Точний тригер вишибали й «обіймашки»: поруч, при спробі зайти на їхню клітину чи після проходу повз — джерела не кажуть.
- (?) Поведінка headbanger, goth, щупалець, мімів і «circle pit»; який зі списку — 11 видів деталей.
- (?) Чи Мод сама штовхає колонки (огляд: колонки «треба пересувати», але для зсувів вони — стіна).
- (?) Чи тег — окрема умова пазла, чи лише анімація на люку; чи є ліміт undo.
- (?) Версія для Nintendo Switch — у пошуку є сторінка eShop, не відкривали.
