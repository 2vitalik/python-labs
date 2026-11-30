---
id: goal-state-check
written: template
kind: new
name_ua: "Кінцевий стан проти цілі"
zone: game-logic/win
games: 6
coin: tin
coin_seen: {"tin": 2}
---
# Кінцевий стан проти цілі

## Суть
Кінцевий стан проти цілі. Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку кінцеву конфігурацію перевіряють | Кінцевий стан проти цілі · Розвʼязувач BFS по станах поля (хід = прямокутник × напрям — гілкування велике) · Розвʼязувач: BFS по ходах гравця з Life-динамікою, стан = поле + позиція | `program-robots/karel` · `connect-rotate/clockwiser` · `thinky/changes` |

Для чернетки можна взяти вісь «яку кінцеву конфігурацію перевіряють».

## Приклади
1. **Karel the Robot (Reeborg's World)** (`program-robots/karel`) — Кінцевий стан проти цілі. [Джерело](<https://reeborg.ca/reeborg.html>)
2. **Clockwiser** (`connect-rotate/clockwiser`) — Розвʼязувач BFS по станах поля (хід = прямокутник × напрям — гілкування велике). [Джерело](<https://en.wikipedia.org/wiki/Clockwiser>)
3. **Changes** (`thinky/changes`) — Розвʼязувач: BFS по ходах гравця з Life-динамікою, стан = поле + позиція (хаос: малий зсув → інший результат). [Джерело](<https://store.steampowered.com/app/1654920/Changes/>)
4. **Robot Karol** (`program-robots/robot-karol`) — Goal-check в Online-задачах. [Джерело](<https://karol.arrrg.de/>)
5. **Lights Out** · **Для першого прототипу** (`connect-rotate/lights-out`) — Перевірка розвʼязності за парністю тихих патернів. [Джерело](<https://en.wikipedia.org/wiki/Lights_Out_(game)>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`carry-goal-object` — Донести обʼєкт до цілі.

## Непевне
—

## Чернетка картки
```yaml
- goal-state-check: "🌳 Кінцевий стан проти цілі ✍️ — Кінцевий стан проти цілі."
```
