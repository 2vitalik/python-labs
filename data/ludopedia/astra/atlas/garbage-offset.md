---
id: garbage-offset
written: template
kind: new
name_ua: "Гасіння вхідного сміття"
zone: game-logic/opponent
games: 7
coin: tin
coin_seen: {"tin": 2}
---
# Гасіння вхідного сміття

## Суть
Гасіння вхідного сміття. Один описаний варіант — «тут гасіння магічних фігур». Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як надіслана перешкода змінює поле суперника | Гасіння вхідного сміття · Offset — гасить вхідну чергу, надлишок летить супернику · тут гасіння магічних фігур | `falling-match/tetris` · `falling-match/puyo-puyo` · `falling-match/magical-tetris-challenge` |

Для чернетки можна взяти вісь «як надіслана перешкода змінює поле суперника».

## Приклади
1. **Tetris (Тетрис, Tetris Guideline)** (`falling-match/tetris`) — Гасіння вхідного сміття. [Джерело](<https://tetris.wiki/Tetris_Guideline>)
2. **Puyo Puyo (Пуйо Пуйо)** (`falling-match/puyo-puyo`) — Offset — гасить вхідну чергу, надлишок летить супернику. [Джерело](<https://en.wikipedia.org/wiki/Puyo_Puyo>)
3. **Magical Tetris Challenge** (`falling-match/magical-tetris-challenge`) — Send_garbage — магічні фігури в чергу суперника. [Джерело](<https://en.wikipedia.org/wiki/Magical_Tetris_Challenge>)
4. **Petal Crash** (`falling-match/petal-crash`) — Ланцюги гасять або повертають сміття. [Джерело](<https://store.steampowered.com/app/1211110/Petal_Crash/>)
5. **Pochi and Nyaa** · **Для першого прототипу** (`falling-match/pochi-and-nyaa`) — Offset — вхідне сміття зменшується або гаситься повністю. [Джерело](<https://en.wikipedia.org/wiki/Pochi_and_Nyaa>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`garbage-attack` — У грі на двох полях успіх одного шкодить другому: прибрав кілька рядів чи ланцюг — у суперника знизу виростають рядки сміття з дірою (Tetris, Puyo Puyo).

## Непевне
—

## Чернетка картки
```yaml
- garbage-offset: "🌳 Гасіння вхідного сміття ✍️ — Гасіння вхідного сміття."
```
