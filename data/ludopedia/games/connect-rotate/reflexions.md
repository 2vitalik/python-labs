---
title: Reflexions (YoYo Games)
slug: reflexions
aka: []
family: connect-rotate
also: []
klass: cursor
axes:
  field: square
  time: realtime
  opponent: none
  info: full
  random: none
  goal: collect
year: 2011
platforms: [iOS, Android, Windows 8 / Windows Phone]
links:
  - {kind: other, url: "https://www.pocketgamer.com/reflexions/review/", best: true, note: "огляд: тап запускає кулю, тап крутить дзеркало, діаманти відкривають вихід, червоні шипи, портали, зірки за ходи/час/рестарти, 40 рівнів"}
  - {kind: other, url: "https://www.androidcentral.com/android-game-review-reflexions", note: "огляд Android: вихід активується після всіх діамантів, 3 зірки за час і ходи, 40 рівнів у 4 світах, досягнення"}
  - {kind: other, url: "https://apps.microsoft.com/detail/9wzdncrdddkq?hl=en-US", note: "Microsoft Store: опис, 40 рівнів × 4 світи, single-touch, 20 досягнень; скріншоти"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Reflexions+YoYo+Games+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 55
mechanics: [cell-click, mirror-reflect, orientation-state, move-auto, teleport-pair, touch-death, collect-all, reach-exit, restart-level, sequential-levels, level-select, level-unlock, move-counter, game-screen, main-menu, settings-window, achievements-window, +realtime-mirror-toggle, +locked-exit-until-collect, +stars-by-moves-time-resets, +mirror-reset-on-fail]
proposes: ["+trigger:input(tap, mirror)", "+effect:reflect", "+effect:launch", "+role:mirror", "+role:ball", "+ui:star-rating", "+card:realtime-mirror-toggle"]
author: opus
date: 2026-11-23
---

# Reflexions — неонова куля світла летить сама, а ти тапами перекидаєш дзеркала на ходу, щоб зібрати діаманти й влучити у вихід

## Суть
Мобільна головоломка YoYo Games (2011): у рівні стоять діагональні дзеркала, діаманти, червоні шипи-міни й вихід. Один тап запускає кулю світла, далі вона летить сама й відбивається від дзеркал; тап по дзеркалу перекидає його між двома діагоналями. Більшість рівнів вимагає перемикати дзеркала **поки куля летить**, тобто це пазл на таймінг. Вихід активується лише після збору всіх діамантів; зіткнення зі шипом — куля розсипається, рівень з початку.

## Поле і час
- Прямокутна кімната; дзеркала стоять у вузлах уявної квадратної ґратки, куля рухається горизонтально й вертикально (видно на скріншотах) — тому `field: square`, хоча рух кулі плавний.
- Real-time: після запуску куля летить безперервно; перемикання дзеркал — у будь-який момент.
- Пізніші рівні додають портали (пари бірюзових кіл) і більше шипів; кілька відсіків поля, звʼязаних порталами.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Куля світла | projectile | швидкість (?) | стартує з точки старту за тапом; летить прямо, відбивається від дзеркал |
| Дзеркало | custom (mirror) | орієнтація 45° / 315° | тап перекидає між двома діагоналями; відбиває кулю на 90° |
| Діамант | pickup | — | збирається кулею |
| Вихід | gate | закритий / відкритий | відкривається, коли зібрано всі діаманти; куля у відкритий вихід → перемога |
| Червоний шип (міна) | hazard | — | дотик кулі → куля зникає, рестарт |
| Портал | terrain | пара | переносить кулю в парний портал (?) |
| Стіна / край відсіку | static | — | (?) відбиває чи знищує кулю |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(tap)` → ЯКЩО `state(ball, idle)` → ТО `custom: «запустити кулю»`, `counter(moves, +1)` (?).
- КОЛИ `input(tap, mirror)` → ТО `rotate(mirror, 90)` (45° ↔ 315°), `counter(moves, +1)`.
- КОЛИ `contact(ball, mirror)` → ТО `bounce(ball)` — поворот на 90° залежно від діагоналі.
- КОЛИ `contact(ball, diamond)` → ТО `pickup`, `disappear_b`.
- КОЛИ `all_gone(diamond)` → ТО `set_state(exit, open)`.
- КОЛИ `contact(ball, exit)` → ЯКЩО `state(exit, open)` → ТО `win`, `window(end-screen)`.
- КОЛИ `contact(ball, spindle)` → ТО `disappear_a`, `restart` — дзеркала повертаються в початкові положення, `counter(resets, +1)`.
- КОЛИ `contact(ball, portal)` → ТО `teleport(ball, pair)` (?).
- Перемога: куля у відкритому виході. · Поразка: шип (рестарт без ліміту). · Рахунок: 1–3 зірки за кількість ходів, час і кількість рестартів; центральна зірка — лише коли виконано всі три умови (?).

## Керування і ввід
- Single-touch: тап по полю — запуск кулі; тап по дзеркалу — перекинути. Частину дзеркал виставляють до запуску, решту — на льоту.
- Тісно поставлені дзеркала легко сплутати пальцем (скарга огляду).

## Вікна, меню, HUD
- `main-menu`: великий «start», шестерня → `settings-window`, зірка → `achievements-window` (досягнення всередині гри, напр. «20 зірок у світі 1»).
- `level-select`: 4 світи по 10 рівнів, відкриття по черзі (?).
- `game-screen`: поле; HUD — `move-counter` у лівому верхньому куті, лічильник праворуч угорі (час чи зірки (?)).
- `end-screen`: зірки за рівень.
- Переходи: main-menu → level-select → game-screen → (вихід) end-screen → наступний рівень; шип → той самий рівень.

## Фічі поза полем
- `levels-sequential` 4 × 10, `stars-rating` за ходи/час/рестарти, 20 `achievements` (Windows-версія).
- `restart-level` автоматичний після шипа; undo нема.
- Туторіал на перших рівнях (досягнення «пройти туторіал»).

## Варіації й родичі
- Сімʼя «промінь/куля і дзеркала»: [deflektor](deflektor.md) (промінь, дзеркала обертаються, міни перегріву), [laser-tank](laser-tank.md), [lasergoose](lasergoose.md), [self-reflection](self-reflection.md); Pocket Gamer порівнює з Deflex Джеффа Мінтера.
- [khet](khet.md) — інша гра з дзеркалами (двоє гравців, промінь миттєвий), не родичка за ядром.
- Осі варіацій:
  - **що летить**: миттєвий промінь (Deflektor, Khet) / тіло, що летить у часі (Reflexions, Deflex);
  - **коли можна крутити**: лише до пострілу / на льоту (Reflexions);
  - **стани дзеркала**: 2 діагоналі (Reflexions) / 4–16 кутів (Deflektor);
  - **мета**: влучити в ціль / зібрати все, потім вихід (Reflexions).

## Цікавинки для курсу
- Рух кулі з відбиттям від дзеркал `/` і `\` (таблиця напрям × діагональ → новий напрям) — ☘️.
- Перемикання дзеркал під час польоту: стан поля змінюється між тіками руху — 🌳.
- Вихід, закритий до збору всіх діамантів, — ☘️.
- Рестарт зі скиданням дзеркал і лічильником рестартів — ☘️.
- Зірки за трьома метриками (ходи, час, рестарти) — 🌳.
- Розвʼязувач з таймінгом: пошук послідовності «у такт t перемкнути дзеркало m» — 🥈.

## Мапа на каталог
- Є: `cell-click` (тап по дзеркалу) · `mirror-reflect` · `orientation-state` (дві діагоналі) · `move-auto` (куля летить сама) · `teleport-pair` (портали) · `touch-death` (шип) · `collect-all` + `reach-exit` · `restart-level` · `sequential-levels`, `level-select`, `level-unlock` · `move-counter` · `game-screen`, `main-menu`, `settings-window`, `achievements-window`.
- **Нема** → пропозиції карток:
  - `+realtime-mirror-toggle` «Перемикати дзеркала, поки обʼєкт летить» · entities/interact · 🌳.
  - `+locked-exit-until-collect` «Вихід відкривається після збору всього» · game-logic/win · ☘️ (родич `collect-quota`).
  - `+stars-by-moves-time-resets` «Зірки за кількома метриками» · interface/results · 🌳.
  - `+mirror-reset-on-fail` «Поле скидається після провалу» · levels · ☘️.

## Пропозиції до словників
- `+trigger:input(tap, mirror)` — тап по конкретній сутності як дія (варіант `input`).
- `+effect:reflect` — відбиття під кутом від дзеркала (з Khet/Deflektor; інше, ніж `bounce` «назад»); `+effect:launch` — запустити снаряд гравцем.
- `+role:mirror` — дзеркало з орієнтацією; `+role:ball` — підконтрольний непрямо снаряд-«гравець».
- `+ui:star-rating` — 1–3 зірки за рівень.
- `+card:realtime-mirror-toggle` — картка «крутити дзеркала на льоту».

## Джерела
- ⭐ [Pocket Gamer: огляд Reflexions](https://www.pocketgamer.com/reflexions/review/) — тап-запуск, тап-поворот дзеркала між 45° і 315°, діаманти → вихід, червоні шипи, скидання дзеркал після провалу, портали, зірки за ходи/час/рестарти, 40 рівнів; 18.10.2011.
- [Android Central](https://www.androidcentral.com/android-game-review-reflexions) — вихід після всіх діамантів, червоні «міни», 3 зірки за час і ходи, 40 рівнів у 4 світах, внутрішні досягнення.
- [Microsoft Store](https://apps.microsoft.com/detail/9wzdncrdddkq?hl=en-US) — опис від YoYo Games, single-touch, 20 досягнень, реліз Windows 4.10.2012; скріншоти (діагональні дзеркала у ґратці, шипи, діаманти, портали, лічильник ходів).
- YouTube: пошук «Reflexions YoYo Games gameplay».

## Непевне
- (?) Що відбувається, коли куля вдаряється в стіну без дзеркала: відбивається назад чи зникає.
- (?) Значення лічильника в правому верхньому куті (час, зірки чи рестарти).
- (?) Чи рахується запуск кулі як хід; точні пороги зірок.
- (?) Чи портал — пара з фіксованим виходом, і чи зберігає напрям руху.
- (?) Швидкість кулі стала чи зростає.
