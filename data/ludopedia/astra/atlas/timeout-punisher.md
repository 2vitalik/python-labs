---
id: timeout-punisher
written: template
kind: catalog
name_ua: "Карателі замість програшу по часу"
zone: game-logic/lose
games: 15
coin: wood
coin_seen: {"wood": 3}
---
# Карателі замість програшу по часу

## Суть
Вичерпаний час рівня не закінчує гру, а випускає сильних ворогів-карателів, від яких треба встигнути до виходу (Pontan у Bomberman). Сам відлік часу — «Вичерпано час».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан завершує участь у грі | Кара за час без смерті · вогняні кулі після 100 с · привид | `maze-arcade/bomberman` · `push-slide/chew-man-fu` · `dig-gravity/spelunky` |

У каталозі слотів немає. Для обговорення можна взяти вісь «який стан завершує участь у грі».

## Приклади
1. **Bomberman** (`maze-arcade/bomberman`) — Кара за час без смерті. [Джерело](<https://en.wikipedia.org/wiki/Super_Bomberman>)
2. **Chew Man Fu (Be Ball)** (`push-slide/chew-man-fu`) — 100 с, після яких вороги стають вогняними кулями (timeout-punisher). [Джерело](<https://en.wikipedia.org/wiki/Chew_Man_Fu>)
3. **Spelunky** (`dig-gravity/spelunky`) — Привид. [Джерело](<https://tinysubversions.com/spelunkyGen/>)
4. **Mappy** (`grid-platformer/mappy`) — Госендзо. [Джерело](<https://en.wikipedia.org/wiki/Mappy>)
5. **Mendel Palace (Quinty)** · **Для першого прототипу** (`push-slide/mendel-palace`) — Прихований таймер: прискорення ворогів і сповільнення гравця замість смерті. [Джерело](<https://en.wikipedia.org/wiki/Mendel_Palace>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`time-out` — Час рівня вийшов (лічильник «час» дійшов до 0) — мінус життя чи поразка (Frogger, Boulder Dash).

## Непевне
—
