---
id: collect-all
written: template
kind: catalog
name_ua: "Зібрати все"
zone: game-logic/win
games: 135
coin: wood
coin_seen: {}
---
# Зібрати все

## Суть
Зібрано все, що лежало на рівні — точки в Pac-Man, золото в Lode Runner, призи, — і далі перемога, наступний рівень або відчиняється вихід (тоді сам вихід — «Дійти до фінішу»). Зібрати лише N — «Зібрати квоту»; не стало ворогів — «Знищити всіх ворогів».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що повинно зникнути або заповнити поле | зібрати всі біпери — частина задач · точки · вивести всі блоки | `program-robots/karel` · `maze-arcade/pac-man` · `push-slide/color-block-jam` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що повинно зникнути або заповнити поле».

## Приклади
1. **Karel the Robot (Reeborg's World)** (`program-robots/karel`) — Зібрати всі біпери — частина задач. [Джерело](<https://reeborg.ca/reeborg.html>)
2. **Pac-Man (Пекмен) і Ms. Pac-Man** (`maze-arcade/pac-man`) — Точки. [Джерело](<https://pacman.holenet.info/>)
3. **Color Block Jam** (`push-slide/color-block-jam`) — Мета — вивести всі блоки до кінця таймера, а порядок ходів вирішує все: блоки заважають один одному. [Джерело](<https://rollic.helpshift.com/hc/en/24-color-block-jam/faq/1234-obstacles-in-color-block-jam/>)
4. **Mycelium Heaven** (`thinky/mycelium-heaven`) — Мета — зʼїсти всіх зомбі рівня, не лишившись без енергії. [Джерело](<https://store.steampowered.com/app/2656520/Mycelium_Heaven/>)
5. **Mystic Balloon (みすてぃっく☆ばる〜ん)** · **Для першого прототипу** (`grid-platformer/mystic-balloon`) — Бар'єр-блок — як блок, зникає, коли зібрано всі магічні кулі. [Джерело](<https://ja.wikipedia.org/wiki/%E3%81%BF%E3%81%99%E3%81%A6%E3%81%83%E3%81%A3%E3%81%8F%E2%98%86%E3%81%B0%E3%82%8B%E3%80%9C%E3%82%93>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`collect-quota` — Зібрав потрібну кількість предметів — меншу, ніж лежить на рівні (12 алмазів у Boulder Dash, де їх більше), — відчиняється вихід чи рівень пройдено.

## Непевне
—
