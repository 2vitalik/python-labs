---
id: skip-level
written: template
kind: catalog
name_ua: "Пропуск рівня з лімітом"
zone: game-logic/difficulty
games: 36
coin: wood
coin_seen: {"wood": 1}
---
# Пропуск рівня з лімітом

## Суть
Застряглий рівень можна пропустити, але пропусків на гру обмежена кількість, і лічильник видно (Supaplex, Helltaker).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Умова або наслідок правила | без ліміту, але для просування світом треба розвʼязати певну кількість · важкі рівні можна оминути, але частина обовʼязкова для проходу · без ліміту: будь-який пазл можна пропустити й повернутись | `connect-rotate/blobun` · `grid-platformer/ligo` · `push-slide/kikos-apple-adventure` |

У картці вже є `skips` (Пропусків на гру).

## Приклади
1. **Blobun** (`connect-rotate/blobun`) — Undo (утримання — багато кроків), restart-level, skip-level без ліміту, але для просування світом треба розвʼязати певну кількість. [Джерело](<https://store.steampowered.com/app/3284270/Blobun/>)
2. **Ligo** (`grid-platformer/ligo`) — Skip-level: важкі рівні можна оминути, але частина обовʼязкова для проходу. [Джерело](<https://store.steampowered.com/app/2462810/Ligo/>)
3. **Kiko's Apple Adventure** (`push-slide/kikos-apple-adventure`) — Skip-level без ліміту: будь-який пазл можна пропустити й повернутись. [Джерело](<https://store.steampowered.com/app/2916300/Kikos_Apple_Adventure/>)
4. **A Little to the Left** (`build-sim/a-little-to-the-left`) — Skip-level ≈ +feature:let-it-be (без ліміту, без штрафу). [Джерело](<https://store.steampowered.com/app/1629520/>)
5. **Please Fix The Road** · **Для першого прототипу** (`connect-rotate/please-fix-the-road`) — Main-menu — «чисте» меню з простою навігацією (огляд Gameluster). [Джерело](<https://store.steampowered.com/app/1383250/Please_Fix_The_Road/>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`level-exchange` — Чужий рівень-файл завантажується через меню гри — вибором файла, а не копіюванням у теку гри, — і зʼявляється у списку рівнів.

## Непевне
—
