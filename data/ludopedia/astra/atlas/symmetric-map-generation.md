---
id: symmetric-map-generation
written: template
kind: new
name_ua: "Симетрична карта для чесного старту"
zone: levels/generation
games: 12
coin: bronze
coin_seen: {"bronze": 1}
---
# Симетрична карта для чесного старту

## Суть
Симетрична карта для чесного старту. Один описаний варіант — «з bot-arenas, підтвердження». Відокрем побудову початкового поля від подальших ходів. Кожен створений приклад має пройти ту саму перевірку допустимості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що обирає генератор і які межі має цей вибір | з bot-arenas, підтвердження · боти-арени · з bot-arenas | `program-robots/codingame-exotec` · `maze-arcade/entombed` · `program-robots/codingame-keep-off-the-grass` |

Для чернетки можна взяти вісь «що обирає генератор і які межі має цей вибір».

## Приклади
1. **CodinGame: Exotec (Winter Challenge 2026)** (`program-robots/codingame-exotec`) — Arena-ide (рамка — bot-arenas): умова, редактор, консоль, Play testing / Submit. [Джерело](<https://github.com/CodinGame/WinterChallenge2026-Exotec>)
2. **Entombed** (`maze-arcade/entombed`) — Боти-арени. [Джерело](<https://en.wikipedia.org/wiki/Entombed_(1983_video_game)>)
3. **CodinGame: Keep Off the Grass (Fall Challenge 2022)** (`program-robots/codingame-keep-off-the-grass`) — Arena-ide і league-ladder — рамка в bot-arenas. [Джерело](<https://github.com/CodinGame/FallChallenge2022-KeepOffTheGrass>)
4. **CodinGame Summer Challenge 2025: Soak Overflow** (`program-robots/codingame-soak-overflow`) — Arena-ide (рамка — bot-arenas): умова з лігами, редактор, консоль, Play testing / Submit. [Джерело](<https://github.com/CodinGame/SummerChallenge2025-SoakOverflow>)
5. **Google AI Challenge — Ants** · **Для першого прототипу** (`program-robots/ai-challenge-ants`) — Карта — текстовий файл; генератор робить карти симетричними для чесного старту. [Джерело](<https://www.csee.umbc.edu/news-events/recent-news/post/9649/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`maze-generation` — Гра сама будує лабіринт із коридорів у клітину, де з кожної клітини можна дійти до будь-якої іншої, — щоразу інший.

## Непевне
—

## Чернетка картки
```yaml
- symmetric-map-generation: "🥉 Симетрична карта для чесного старту ✍️ — Симетрична карта для чесного старту."
```
