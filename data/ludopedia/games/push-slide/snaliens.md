---
title: Snaliens
slug: snaliens
aka: []
family: push-slide
also: [connect-rotate]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2020
platforms: [Windows, Linux]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/1214850/Snaliens/", best: true, note: "опис, трейлер, скриншоти; 11 досягнень, Steam Cloud, повна підтримка геймпада"}
  - {kind: itch, url: "https://jferreira.itch.io/snaliens", note: "той самий опис; Unity; devlog з хотфіксами"}
  - {kind: other, url: "https://www.gamingonlinux.com/2020/02/snaliens-a-brain-twisting-family-friendly-puzzle-game-is-out-now", note: "огляд на виході: вихід, блоки, перемикачі, undo й рестарт, розгалужене відкриття рівнів"}
  - {kind: other, url: "https://steamcommunity.com/app/1214850/reviews/?browsefilter=toprated&l=english", note: "відгуки гравців: вміння, деталі-«змійка», лід, поршні, лазер, 98 рівнів"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Snaliens+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 30
mechanics: [move-4dir, keyboard-controls, push-object, party-switch, item-pickup, body-queue, button-toggle, beam-tracing, reach-exit, undo-unlimited, restart-level, world-map, level-unlock, save-progress, controls-remap, +power-circuit, +wireless-power, +split-block, +follow-panel, +exit-all-actors, +bonus-levels]
proposes: ["+role:conduit", "+role:source", "+cond:powered", "+effect:power", "+card:power-circuit", "+card:wireless-power", "+card:split-block", "+card:follow-panel", "+feature:decorations-toggle"]
author: opus
date: 2026-11-23
---

# Snaliens — равлики-прибульці на клітинах: блоки, деталі-«хвости» й електричні схеми, щоб усі дійшли до виходу

## Суть
Покрокова сітчаста головоломка в 3D (Unity, JFerreira, 2020): кілька равликів-прибульців розбились на чужій планеті, і в кожному рівні треба довести їх до виходу. Ядро — Sokoban (штовхати блоки й одне одного) плюс **електрика**: кабелі, перемикачі, ворота, поршні, лазер, що передає енергію, і деталі, які равлик підбирає й тягне за собою, як тіло змійки. Равлики мають різні вміння (за відгуками — троє, зелений найпростіший), між ними перемикаються кнопкою. Таймерів нема, undo без ліміту, рівні відкриваються розгалужено на мапі-планеті з пʼяти континентів.

## Поле і час
- Квадратна сітка-острівець у 3D-сцені з видом згори під кутом; навколо — декорації континенту (ліс, пустеля, сніг, вулкан на скриншотах).
- Шари (?): підлога · кабелі й гнізда · блоки, лід, деталі · равлики · промені.
- Хід = крок активного равлика; утримання напрямку повторює кроки (з Hotfix #3). Часу нема.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Snalien (×3, різні кольори) | player | вміння | рух 4 напрямки; штовхає блоки й інших равликів; вміння — (?) |
| Блок | object | — | штовхається; можна кілька в ряд |
| Лід | object | розмір | тане або розбивається на менші шматки; кладуть на перемикач чи під поршень |
| Деталь | pickup | — | підібрана — тягнеться за равликом, як тіло змійки |
| Бездротова деталь | pickup | — | живить сутності поруч, лише коли її несуть |
| Кабель | conduit | напрям | передає енергію між гніздами |
| Перемикач | switch | — | вмикає звʼязане, коли на ньому щось стоїть (?) |
| Ворота / поршень | gate | відкрито / закрито | перекриває прохід залежно від енергії |
| Лазер-передавач | source | напрям | промінь передає енергію; вмикає кабель, навіть не спрямований на нього |
| Панель-супутник | object | напрям | їде за равликом і повертається, коли він повертає |
| Вихід | static | — | туди мають дійти всі равлики |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(active, dir)`.
- КОЛИ `contact(active, block|snalien)` → ЯКЩО `free(cell_behind_row)` → ТО `push` (кілька обʼєктів за раз); інакше `block`.
- КОЛИ `contact(active, block)` → ЯКЩО `custom: «равлик сам усередині іншого обʼєкта»` → ТО `block` (?).
- КОЛИ `contact(active, part)` → ТО `pickup`, `attach(part, active)` — деталь іде слідом, як тіло змійки.
- КОЛИ `custom: «равлик з бездротовою деталлю поруч зі споживачем»` → ТО `custom: «споживач живиться»`; не підібрана деталь не живить (Hotfix #1).
- КОЛИ `custom: «ланцюг кабелів зʼєднує джерело зі споживачем»` → ТО `set_state(device, powered)` — ворота відчиняються, поршень спрацьовує (?).
- КОЛИ `line_of_sight(laser, wire)` → ТО `set_state(wire, powered)`.
- КОЛИ `enter(object, switch)` → ТО `set_state(target, on)` (?).
- КОЛИ `custom: «лід нагріли / розбили»` → ТО `disappear(ice)` або `custom: «розпадається на менші шматки»` (?).
- КОЛИ `input(turn)` → ТО `face(panel, dir)` — панель-супутник повертається разом з равликом.
- КОЛИ `input(swap)` → ТО `custom: «перемкнути активного равлика»`.
- КОЛИ `all_on(snalien, exit)` → ТО `win`, `unlock(next_levels)` — часто кілька рівнів одразу.
- КОЛИ `input(undo)` → ТО `undo(1)`; утримання — багато кроків; КОЛИ `input(restart)` → ТО `restart`.
- Перемога: усі равлики на виході. · Поразки нема. · Рахунку нема.

## Керування і ввід
- Клавіатура, геймпад або миша; розкладку можна змінити.
- Напрямок — крок активного равлика; кнопка ⇄ — перемкнути равлика; ↶ — undo (утримання — серія); рестарт і меню — кнопки в правому куті.

## Вікна, меню, HUD
- `map-window` — планета з пʼятьма континентами; рівні-вузли з розгалуженим відкриттям.
- `game-screen` — острівець рівня; HUD — кнопки undo, swap (лише з кількома равликами), restart, menu.
- `pause-menu` (≡) → `settings-window`: перепризначення керування, альтернативна камера «фокус на рівні при віддаленні», сховати курсор при клавіатурі, вимкнути декорації, масштаб інтерфейсу, мова (?).
- `dialogue-window` — фінальна сцена із субтитрами.
- Переходи: мапа → рівень → (усі на виході) мапа з новими відкритими рівнями → бонус-рівень континенту → фінальний рівень.

## Фічі поза полем
- `world-map` + `level-unlock`: 98 рівнів (92 звичайні, бонусні за кожен континент, фінальний) — за відгуком гравця.
- `undo` без ліміту, `restart-level`; таймерів нема.
- `save-progress` + `cloud-save` (Steam Cloud); 11 досягнень Steam.
- `remap-controls`, `gamepad-support`, `mouse-and-keyboard`; опція вимкнути декорації.
- `localization`: англійська, португальська, спрощена китайська, згодом білоруська, російська, українська (Hotfix #4).

## Варіації й родичі
- Родичі: `sokoban`; кілька аватарів — `kwirk`; деталь-«хвіст» — `body-queue` у змійках (`snakebird`); електрика й промені — `cosmic-express`, `laser-tank`.
- Осі варіацій:
  - **що тягнеться за аватаром**: нічого / підібрана деталь як тіло змійки (Snaliens) / усе тіло (Snakebird);
  - **живлення**: кабель від джерела / бездротово від несеної деталі / лазером;
  - **аватари**: один / кілька з різними вміннями й перемиканням.

## Цікавинки для курсу
- Деталь, що після підбору йде слідом як тіло змійки, — 🌳 (черга позицій).
- Живлення по графу кабелів від джерела до споживачів (BFS по зʼєднаннях) — 🥉.
- Бездротове живлення від несеної деталі в радіусі — 🌳.
- Кілька аватарів з перемиканням і «вийти мають усі» — 🥉.
- Лід, що розпадається на менші шматки, — 🌳.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object` ↔ блоки й равлики; `party-switch` ↔ ⇄; `item-pickup` ↔ деталі; `body-queue` ↔ деталь-«хвіст»; `button-toggle` ↔ перемикачі; `beam-tracing` ↔ лазер-передавач; `reach-exit` ↔ вихід; `undo-unlimited` + `restart-level`; `world-map` + `level-unlock` ↔ планета з розгалуженням; `save-progress` ↔ Steam Cloud; `controls-remap`.
- **Нема** → пропозиції карток:
  - `+power-circuit` «Живлення по кабелях від джерела до пристроїв» · entities/interact · 🥉 · слот {sources, sinks}.
  - `+wireless-power` «Несений предмет живить пристрої поруч» · entities/interact · 🌳.
  - `+split-block` «Блок розпадається на менші шматки» · entities/state · 🌳.
  - `+follow-panel` «Обʼєкт їде за аватаром і повертається разом з ним» · entities/move · 🌳.
  - `+exit-all-actors` (вже пропонована Snakebird) — вийти мають усі аватари.
  - `+bonus-levels` «Бонус-рівень за повну зону» · levels/progression · ☘️.

## Пропозиції до словників
- `+role:conduit` — кабель, що передає енергію; `+role:source` — джерело енергії (лазер-передавач).
- `+cond:powered` — пристрій отримує енергію; поки — через `state`.
- `+effect:power` — подати енергію в мережу.
- `+card:power-circuit` · `+card:wireless-power` · `+card:split-block` · `+card:follow-panel` — див. «Мапа на каталог».
- `+feature:decorations-toggle` — вимкнути декорації довкола поля для читабельності.

## Джерела
- ⭐ [Steam: Snaliens](https://store.steampowered.com/app/1214850/Snaliens/) — опис («Push cubes, pickup parts, connect circuits and manipulate different devices», «Each one with a unique skill», «No timers and unlimited undo», «five continents»), 9 скриншотів, Steam News: хотфікси 1–4 (бездротові деталі, утримання undo й напрямку, камера, курсор, декорації, мови).
- [itch.io: Snaliens](https://jferreira.itch.io/snaliens) — той самий опис, Unity, клавіатура / миша / Xbox-контролер.
- [GamingOnLinux (2020)](https://www.gamingonlinux.com/2020/02/snaliens-a-brain-twisting-family-friendly-puzzle-game-is-out-now) — «direct the Snalien to the exit», «push certain blocks around to make a path, activate switches», один рівень відкриває кілька.
- [Відгуки Steam](https://steamcommunity.com/app/1214850/reviews/?browsefilter=toprated&l=english) — «the 3 snaliens also have different skills. well, not so much the green one», деталь «follows them like the body of a snake», лід і поршні, «panels that follow you and also change direction when you turn», лазер, 98 рівнів.
- YouTube: пошук «Snaliens gameplay».

## Непевне
- (?) Які саме вміння в кожного равлика — жодне джерело не каже; на скриншотах більше кольорів, ніж троє.
- (?) Як працюють перемикачі, ворота й поршні, чим тане лід (на скриншоті є полумʼя) — з відгуків коротко, без деталей.
- (?) «Не можна штовхати, коли равлик усередині чогось» — фраза з відгуку, механіка «всередині» незрозуміла.
- (?) Версія для Android (Google Play) — згадано на itch, не перевірено.
- (?) Кількість рівнів 98 — підрахунок одного гравця; офіційно не названо.
