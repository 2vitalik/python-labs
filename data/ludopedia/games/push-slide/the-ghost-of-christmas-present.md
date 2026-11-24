---
title: The Ghost of Christmas Present
slug: the-ghost-of-christmas-present
aka: [Ghost of Christmas Present]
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
year: 2025
platforms: [web]
links:
  - {kind: itch, url: "https://wryandbeary.itch.io/the-ghost-of-christmas-present", best: true, note: "грати в браузері; зроблено для Confounding Calendar 2025 на PuzzleScript Next; лінки на складніший варіант і сирці"}
  - {kind: play, url: "https://puzzlescriptnext.polyomino.com/play.html?p=6afce62ba1f0b0720c88f68bfcf7a4c1", note: "складніший варіант рівня (відрізняється однією клітиною)"}
  - {kind: other, url: "https://puzzlescriptnext.polyomino.com/editor.html?hack=5293d8c85249ff70d3b00225a5e376c8", note: "сирці в редакторі PuzzleScript Next: правила, легенда, рівень"}
  - {kind: other, url: "https://confoundingcalendar.itch.io/", note: "адвент-календар пазлів, для якого зроблено гру"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=The+Ghost+of+Christmas+Present+puzzlescript", note: "пошук; геймплей"}
stage: v1
coverage: 75
mechanics: [move-4dir, keyboard-controls, push-object, body-queue, self-collision, no-reverse-turn, gravity-fall, destructible-blocks, impassable-cells, checkpoint, undo-unlimited, restart-level, level-from-txt, sound-effects, +hollow-body, +tail-crush-grow, +swap-through-body, +pass-through-filter, +pit-destroys-objects, +gift-to-hat-goal, +manual-checkpoint]
proposes: ["+trigger:tail_advance", "+cond:wearing", "+card:hollow-body", "+card:tail-crush-grow", "+card:swap-through-body", "+card:pass-through-filter", "+card:gift-to-hat-goal", "+feature:manual-checkpoint"]
author: opus
date: 2026-11-23
---

# The Ghost of Christmas Present — привид-змійка в розрізі будинку: дотягни подарунок під ялинку й приміряй, що в ньому

## Суть
Один великий рівень-пазл на PuzzleScript Next (Ryan Berry, Confounding Calendar 2025). Привид — тіло-черга (голова, сегменти, хвіст), що літає в чотири боки без гравітації, а ящики, подарунок і капелюхи падають. Тіло привида **порожнисте**: обʼєкти можуть лежати в клітинах сегментів і падати крізь них, а голова й хвіст тверді — на них можна нести ящик. Хвіст, підтягуючись, штовхає обʼєкт усередині тіла; застряглий ящик він розчавлює — і привид стає на клітину довшим. Мета — дотягти подарунок під ялинку: там він стає капелюхом, привид його вдягає й розчиняється.

## Поле і час
- Квадратна сітка 27×27 (вигляд збоку, з гравітацією для обʼєктів); один екран без камери. Складніший варіант відрізняється однією клітиною (ґрати → стіна).
- Шари: тло й ялинка · стіни, ґрати · сегменти тіла · голова, хвіст, ящики, подарунок, капелюхи (один шар — не перетинаються) · яма.
- Хід = крок голови; потім покрокова анімація (`again`): падіння, розпад ящика, фінальне розчинення. Хід, у якому голова не зрушила й нічого не впало, скасовується.
- Випадковість лише косметична: вигляд капелюха з подарунка (6 варіантів) на механіку не впливає.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Голова привида | player | напрям; стан `wearing` | рух 4 напрямки, не назад у шию; штовхає обʼєкти; проходить крізь ґрати |
| Сегмент тіла | segment | форма (пряма / кут) | порожнистий: у ньому може лежати обʼєкт, крізь нього обʼєкти падають |
| Хвіст | segment | напрям | твердий; підтягується за тілом; штовхає обʼєкт у наступному сегменті |
| Ящик (×20) | object | — | падає; штовхається; застряг перед хвостом — розпадається |
| Подарунок | object | — | падає, штовхається; не розпадається, а проходить крізь хвіст назад; не стає на ґрати |
| Капелюх | object | вид (6) | зʼявляється з подарунка; падає, штовхається; вдягається головою знизу |
| Стіна | static | — | непрохідна; опора |
| Ґрати | terrain | — | привид проходить, обʼєкти — ні; опора для обʼєктів |
| Яма | hazard | — | обʼєкт, що впав у неї, зникає |
| Основа ялинки | zone | 2 клітини | подарунок тут стає капелюхом |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `custom: «напрямок — назад, у шию»` → ТО `block`.
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` (нема стіни, обʼєкта, власного тіла; ґрати вільні) → ТО `move(head, dir)`, `custom: «колишня клітина голови стає сегментом, хвіст підтягується на одну»` — довжина стала.
- КОЛИ `contact(head, crate|present|hat)` → ЯКЩО `custom: «увесь ряд обʼєктів попереду може зсунутись — не в стіну, не в ґрати, не в хвіст»` → ТО `push`, `move(head, dir)`; інакше `block`.
- КОЛИ `contact(head, segment)` → ЯКЩО `occupied(segment_cell, crate|present|hat)` → ТО `push` лише обʼєкта, голова лишається; інакше `block`.
- КОЛИ `custom: «хвіст підтягується в сегмент з обʼєктом»` → ЯКЩО `free(cell_beyond)` → ТО `push` (обʼєкт іде далі в напрямку хвоста).
- КОЛИ те саме → ЯКЩО `not free(cell_beyond)` і обʼєкт — ящик → ТО `disappear(crate)` (14 кадрів розпаду), `grow(ghost, 1)` — хвіст лишається на місці.
- КОЛИ те саме → ЯКЩО обʼєкт — подарунок чи капелюх → ТО `swap(tail, object)` — обʼєкт виходить крізь хвіст назад.
- КОЛИ `turn_end` → ЯКЩО `not supported(object)` (опора — стіна, ґрати, голова, хвіст або обʼєкт з опорою; сегмент не тримає) → ТО `fall(object)` по клітині за крок анімації.
- КОЛИ `custom: «рухомий обʼєкт уперся в обʼєкт, що рухається впоперек»` → ТО `block`.
- КОЛИ `enter(crate|present|hat, pit)` → ТО `disappear`.
- КОЛИ `enter(present, tree_base)` → ТО `transform(present, hat)` — випадковий вид капелюха.
- КОЛИ `adjacent(head, hat)` → ЯКЩО `facing(head, up)` і `custom: «голова щойно піднялась, капелюх прямо над нею»` → ТО `set_state(head, wearing)`, `sound(wear)`, `custom: «привид усміхається й розчиняється, стіни й ящики блякнуть»`, `win`.
- КОЛИ `input(action)` → ТО `checkpoint`; КОЛИ `input(restart)` → ТО `restart` до останнього checkpoint.
- КОЛИ `input(undo)` → ТО `undo(1)`.
- Перемога: капелюх з подарунка на голові привида. · Поразки нема, але подарунок у ямі робить рівень нерозвʼязним — undo або checkpoint. · Рахунку нема.

## Керування і ввід
- Стрілки — крок голови; Z — undo; X — поставити checkpoint; R — повернутись до нього (так каже стартове повідомлення).
- Трюк реалізації: невидимий «гравець» PuzzleScript сидить у стіні в куті поля серед чотирьох маркерів напрямку; його крок читається як напрямок для голови, і він повертається на місце.

## Вікна, меню, HUD
- `splash-screen` — титул PuzzleScript Next: назва, автор (?).
- `custom-window` — стартове повідомлення: «Press Z to Undo. Press X to set a checkpoint. Press R to restore. Let the holiday spirit move you!».
- `game-screen` — поле 27×27, HUD нема; палітра з 4 кольорів (Calm and Chloric — обмеження календаря).
- `end-screen` — після анімації розчинення стандартне завершення PuzzleScript (?).
- Переходи: splash → повідомлення → game-screen → (капелюх вдягнуто) анімація → кінець.

## Фічі поза полем
- `undo` без ліміту; `checkpoint`, що ставить сам гравець, і `restart-level` до нього.
- Складніший варіант рівня — окреме посилання на itch.
- Walkthrough — посилання на сторінці itch (адреси не бачив).
- Сирці відкриті: редактор PuzzleScript Next за посиланням `hack`.

## Варіації й родичі
- Родичі: `snakebird` (змійка з гравітацією, сама падає), `ssspicy` (змійка-сокобан), `sokoghost-unfinished-business` (привид у сокобані), `the-snake-is-the-tower`.
- Осі варіацій:
  - **гравітація**: на все (Snakebird) / лише на обʼєкти, тіло літає (тут);
  - **тіло**: суцільне / порожнисте з твердими головою й хвостом (тут);
  - **як змінюється довжина**: їжа (Snake, Snakebird) / розчавлений хвостом ящик (тут);
  - **що робить застряглий в тілі обʼєкт**: блокує / розпадається (ящик) / проходить крізь хвіст (подарунок);
  - **checkpoint**: нема / ставить гравець (тут).

## Цікавинки для курсу
- Тіло-черга з формами сегментів (прямі, кути), хвіст підтягується за головою — 🌳.
- Порожнисте тіло: обʼєкти в клітинах сегментів, падіння крізь сегменти, опора на голові й хвості — 🥉.
- Хвіст штовхає обʼєкт усередині тіла; ящик, що застряг, розпадається й подовжує привида; подарунок міняється з хвостом — 🥉.
- Гравітація з ланцюгом опор («опертий на опертого») і ґрати-фільтр: привид проходить, обʼєкти ні — 🌳.
- Скасування «порожнього» ходу й checkpoint від гравця — ☘️.
- Читання вводу через невидимого гравця з маркерами напрямку — 🌳 (прийом PuzzleScript, коли «гравцем» має бути складне тіло).

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object` ↔ ящики, подарунок, капелюхи; `body-queue` ↔ тіло привида; `self-collision` + `no-reverse-turn` ↔ не в тіло й не назад; `gravity-fall` ↔ падіння обʼєктів; `destructible-blocks` ↔ ящик розпадається; `impassable-cells` ↔ стіни; `checkpoint` ↔ X; `undo-unlimited` + `restart-level`; `level-from-txt` ↔ рівень ASCII; `sound-effects` ↔ крок, розпад, вдягання, розчинення.
- **Нема** → пропозиції карток:
  - `+hollow-body` «Порожнисте тіло: обʼєкти в сегментах, тверді лише голова й хвіст» · entities/move · 🥉.
  - `+tail-crush-grow` «Хвіст розчавлює застряглий обʼєкт і тіло подовжується» · entities/interact · 🥉.
  - `+swap-through-body` «Незламний обʼєкт проходить крізь хвіст назад» · entities/interact · 🌳.
  - `+pass-through-filter` «Клітина пропускає один вид сутностей і тримає інші» · entities/legality · ☘️.
  - `+pit-destroys-objects` «Яма знищує обʼєкт, що впав» · entities/death · ☘️.
  - `+gift-to-hat-goal` «Доставлений обʼєкт перетворюється на інший, з яким треба взаємодіяти» · game-logic/win · 🌳.
  - `+manual-checkpoint` «Checkpoint ставить гравець, рестарт повертає до нього» · levels/progression · ☘️.

## Пропозиції до словників
- `+trigger:tail_advance` — хвіст тіла-черги підтягується в наступний сегмент (точка для правил «що в цьому сегменті»).
- `+cond:wearing` — сутність несе на собі предмет-стан (капелюх на голові); поки — через `state`.
- `+card:hollow-body` · `+card:tail-crush-grow` · `+card:swap-through-body` · `+card:pass-through-filter` · `+card:gift-to-hat-goal` — див. «Мапа на каталог».
- `+feature:manual-checkpoint` — гравець сам фіксує точку відновлення.

## Джерела
- ⭐ [itch.io: The Ghost of Christmas Present](https://wryandbeary.itch.io/the-ghost-of-christmas-present) — гра в браузері, Confounding Calendar 2025, PuzzleScript Next, палітра Calm and Chloric, лінки на складніший варіант і сирці; коментарі («how to get the present out»).
- [Сирці в редакторі PuzzleScript Next](https://puzzlescriptnext.polyomino.com/editor.html?hack=5293d8c85249ff70d3b00225a5e376c8) — повний скрипт (gist від 2025-12-05): обʼєкти, легенда, правила тіла, хвоста, гравітації, ями, ялинки, капелюхів, checkpoint, рівень 27×27.
- [Складніший варіант](https://puzzlescriptnext.polyomino.com/play.html?p=6afce62ba1f0b0720c88f68bfcf7a4c1) — той самий рівень з однією зміненою клітиною.
- [Confounding Calendar](https://confoundingcalendar.itch.io/) — адвент-календар пазлів.
- YouTube: пошук «The Ghost of Christmas Present puzzlescript».

## Непевне
- (?) Правила записано з читання коду, а не з гри; найтонші місця — коли саме хвіст штовхає обʼєкт усередині тіла і чи може привид нести ящик у сегменті без опори.
- (?) Титульний і фінальний екрани — стандарт PuzzleScript Next; у скрипті опція `notitle` закоментована.
- (?) Чи гра має окремий режим для складнішого варіанта, чи це лише інше посилання.
