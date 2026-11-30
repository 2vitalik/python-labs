---
id: reinforcements
written: template
kind: catalog
name_ua: "Підкріплення"
zone: game-logic/waves
games: 21
coin: wood
coin_seen: {}
---
# Підкріплення

## Суть
Знищив ворога — з точки появи виходить наступний, доки не скінчиться запас (Battle City). Поява за годинником — «Спавн за розкладом», «ворогів лишилось» на екрані — «Лічильник цілей».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що виникає після події і де саме | блипи на входах, блукаючий монстр · яйця в блоках, поповнення · FOE доходить у бій | `tactics/heroquest-space-hulk` · `push-slide/pengo` · `roguelike/etrian-odyssey` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що виникає після події і де саме».

## Приклади
1. **HeroQuest + Space Hulk (настільні данжен-кроулери на сітці)** (`tactics/heroquest-space-hulk`) — Блипи на входах, блукаючий монстр. [Джерело](<https://en.wikipedia.org/wiki/HeroQuest>)
2. **Pengo** (`push-slide/pengo`) — Яйця в блоках: прихований спавн з поповненням до ліміту. [Джерело](<https://en.wikipedia.org/wiki/Pengo_(video_game)>)
3. **Etrian Odyssey** (`roguelike/etrian-odyssey`) — FOE: патруль по маршруту, на кожен крок гравця; помітив — переслідує; інший FOE може дійти в бій. [Джерело](<https://en.wikipedia.org/wiki/Etrian_Odyssey_(video_game)>)
4. **Heiankyo Alien (Digger)** (`maze-arcade/heiankyo-alien`) — Рій замість програшу за часом. [Джерело](<https://en.wikipedia.org/wiki/Heiankyo_Alien>)
5. **XCOM: Chimera Squad** · **Для першого прототипу** (`tactics/xcom-chimera-squad`) — Точка підкріплення — сюди виходять вороги після попередження в таймлайні. [Джерело](<https://en.wikipedia.org/wiki/XCOM:_Chimera_Squad>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`spawn-schedule` — Нові вороги чи предмети зʼявляються кожні N тіків, доки на полі менше ліміту (ворожі танки в Battle City, кажани з гнізда).

## Непевне
—
