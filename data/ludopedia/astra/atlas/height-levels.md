---
id: height-levels
written: template
kind: catalog
name_ua: "Клітини з висотою"
zone: entities/legality
games: 87
coin: silver
coin_seen: {"tin": 1, "bronze": 3, "silver": 2}
---
# Клітини з висотою

## Суть
Final Fantasy Tactics, Lightbot, Sausage Roll: стрибок лише на ±1 рівень, падіння з висоти. Відокрем перевірку дозволеного ходу від зміни поля. Для забороненого ходу позиція перед спробою та після неї має збігатися.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що передається між шарами або рівнями висоти | Клітини з висотою, стрибок вгору/вниз · Висоти клітин, уступи, драбини · поверхи замку і стоси королівства | `program-robots/lightbot` · `thinky/stephens-sausage-roll` · `board-digital/dragon-castle` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що передається між шарами або рівнями висоти».

## Приклади
1. **Lightbot (Light-Bot)** (`program-robots/lightbot`) — Стрибок з правилом висот «+1 вгору, будь-скільки вниз». [Джерело](<https://en.wikipedia.org/wiki/Lightbot>)
2. **Stephen's Sausage Roll** (`thinky/stephens-sausage-roll`) — Висоти й опора (падіння з уступу, ковбаска на ковбасці). [Джерело](<https://en.wikipedia.org/wiki/Stephen%27s_Sausage_Roll>)
3. **Dragon Castle** (`board-digital/dragon-castle`) — Поверхи замку і стоси королівства. [Джерело](<https://www.ultraboardgames.com/dragon-castle/game-rules.php>)
4. **Devil Dice (XI)** (`falling-match/devil-dice`) — Кубик, що зринає — виростає з землі; поки росте — сходинка на верх. [Джерело](<https://ja.wikipedia.org/wiki/XI_(ゲーム)>)
5. **Bee Magic** · **Для першого прототипу** (`thinky/bee-magic`) — Ворота за Key і «підйом на воротах» на верх стіни (дві висоти). [Джерело](<https://epicpikaguy.itch.io/bee-magic>)

## Ціна
Каталог — 🥈. У файлах ігор — 🌳 1 · 🥉 3 · 🥈 2. Серед оцінок є така сама монетка.

## Сусіди
`stack-limit` — Ліміт висоти стосу.

## Непевне
Каталог позначає цю картку як архівну.
