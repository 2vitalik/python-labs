---
id: crush-by-slide
written: template
kind: catalog
name_ua: "Розчавити рухомим обʼєктом"
zone: entities/interact
games: 8
coin: tin
coin_seen: {"tin": 2}
---
# Розчавити рухомим обʼєктом

## Суть
Обʼєкт, що рухається, — ковзає чи падає, — знищує ворога, на якого наїхав (Pengo, Kickle Cubicle; камінь на світлячка в Boulder Dash); нерухомий обʼєкт ворогові не шкодить. Гравець, якого накрив камінь, — «Смерть від середовища».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| За якої умови контакт завдає шкоди | меч, наїжджаючи, вбиває монстра · Розчавити ковзним обʼєктом · ковзний ящик | `thinky/arranger` · `grid-platformer/kickle-cubicle` · `push-slide/robbo` |

У каталозі слотів немає. Для обговорення можна взяти вісь «за якої умови контакт завдає шкоди».

## Приклади
1. **Arranger: A Role-Puzzling Adventure** (`thinky/arranger`) — Меч, що вбиває при наїзді, і кнопка, що тримається, поки на ній обʼєкт (взаємодії після зсуву). [Джерело](<https://store.steampowered.com/app/2596420/Arranger_A_RolePuzzling_Adventure/>)
2. **Kickle Cubicle (迷宮島)** (`grid-platformer/kickle-cubicle`) — Ковзний кубик як снаряд: збиває ворогів і гравця на шляху (родич +crush-by-slide). [Джерело](<https://en.wikipedia.org/wiki/Kickle_Cubicle>)
3. **Robbo** (`push-slide/robbo`) — Ковзний ящик (push box) — після поштовху їде до упору; знищує на шляху все знищуване (ворогів). [Джерело](<https://en.wikipedia.org/wiki/Robbo_(video_game)>)
4. **Make Trax (Crush Roller)** (`maze-arcade/make-trax`) — Валик. [Джерело](<https://en.wikipedia.org/wiki/Make_Trax>)
5. **Euclidean Skies** · **Для першого прототипу** (`thinky/euclidean-skies`) — Обертання ставить ворога на шипи. [Джерело](<https://store.steampowered.com/app/983980/Euclidean_Skies/>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`environment-death` — Гравець гине не від ворога, а від поля: вʼїхав у стіну (Snake), став на лаву чи міну, стрибнув у воду без колоди (Frogger), його накрив вогонь вибуху чи камінь згори (Boulder Dash).

## Непевне
—
