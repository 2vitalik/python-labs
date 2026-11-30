---
id: spawn-animation
written: template
kind: catalog
name_ua: "Поява з анімацією"
zone: interface/graphics
games: 5
coin: tin
coin_seen: {}
---
# Поява з анімацією

## Суть
Нова сутність не виникає миттєво: кілька кадрів мерехтить чи проступає (зірочка появи танка в Battle City), і лише потім рушає. Де й коли вона зʼявляється — картки «Поява» в «Сутностях».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка подія запускає зміну зображення | нори, що тріснули · Появі ворогів Pyonshi та Rock Roll передує дим. · тремтіння перед вилупленням | `tactics/into-the-breach` · `grid-platformer/kings-valley-2` · `dig-gravity/dot-valley` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яка подія запускає зміну зображення».

## Приклади
1. **Into the Breach** (`tactics/into-the-breach`) — Інформація часткова: наміри ворогів, наступні точки появи й ефекти середовища видно; нові Vek, що зʼявляться пізніше, — ні. [Джерело](<https://www.ludo.guide/guide/into-the-breach/game-mechanics>)
2. **King's Valley II: The Seal of El Giza** (`grid-platformer/kings-valley-2`) — Появі ворогів Pyonshi та Rock Roll передує дим. [Джерело](<https://ja.wikipedia.org/wiki/王家の谷_エルギーザの封印>)
3. **Dot Valley** (`dig-gravity/dot-valley`) — Яйце: поява у випадковій порожній клітині → таймер → тремтіння → монстр. [Джерело](<http://www.onlinespiele.de/ANLEIT3.HTM>)
4. **Battle City (Танчики) і Tank Battalion** (`maze-arcade/battle-city`) — Ворожі хвилі: резерв 20, ≤ 4 на полі, точки появи, блимаючі 4/11/18 з бонусом (спавн за розкладом + стан носія бонуса). [Джерело](<https://en.wikipedia.org/wiki/Battle_City>)
5. **I am Two** · **Для першого прототипу** (`thinky/i-am-two`) — За 3 тіки анімації появи. [Джерело](<https://nebu-soku.itch.io/i-am-two>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`movement-animation` — Сутності не перескакують з клітини в клітину, а плавно їдуть через проміжні положення — щонайменше чотири кадри на крок (плитки 2048, ящик у Sokoban, танк).

## Непевне
—
