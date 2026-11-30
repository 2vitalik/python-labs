---
id: death-animation
written: template
kind: catalog
name_ua: "Анімація смерті"
zone: interface/graphics
games: 12
coin: tin
coin_seen: {}
---
# Анімація смерті

## Суть
Загиблий не зникає миттєво: кілька кадрів вибуху, падіння чи згасання (Pac-Man згортається), і лише потім прибирається з поля. Сама загибель — картки «Зникнення і смерть» у «Сутностях».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка подія запускає зміну зображення | червоний спалах перед зникненням · мертве обличчя · загибель жертви | `thinky/mad-queens` · `push-slide/reduce-yourself` · `chess-abstract/battle-chess` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яка подія запускає зміну зображення».

## Приклади
1. **Mad Queens** (`thinky/mad-queens`) — Після руху пізні правила наново рахують клітини під боєм; загибель — у повторному проході again (0.1 с): спершу червоний спалах, потім зникнення. [Джерело](<https://crabscout.com/app/discovery-mad-queens/>)
2. **Reduce Yourself** (`push-slide/reduce-yourself`) — Мертве обличчя. [Джерело](<https://late-nine.itch.io/reduce-yourself>)
3. **Battle Chess** (`chess-abstract/battle-chess`) — Загибель жертви. [Джерело](<https://en.wikipedia.org/wiki/Battle_Chess>)
4. **Prince of Persia** (`grid-platformer/prince-of-persia`) — Рух — ротоскопічна анімація, але логіка клітинна: кімната — 10×3 тайли, крок, стрибок і падіння вимірюються клітинами й поверхами. [Джерело](<https://en.wikipedia.org/wiki/Prince_of_Persia_(1989_video_game)>)
5. **Prince of Darkness Jr.** · **Для першого прототипу** (`push-slide/prince-of-darkness-jr`) — Перевірка «ступив у світло» і «тінь поїхала з-під ніг» як дві різні причини смерті. [Джерело](<https://store.steampowered.com/app/3716870/>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`movement-animation` — Сутності не перескакують з клітини в клітину, а плавно їдуть через проміжні положення — щонайменше чотири кадри на крок (плитки 2048, ящик у Sokoban, танк).

## Непевне
—
