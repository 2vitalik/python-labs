---
id: team-play
written: template
kind: new
name_ua: "Команди з партнерів навпроти"
zone: game-logic/opponent
games: 16
coin: tin
coin_seen: {"wood": 1, "tin": 2}
---
# Команди з партнерів навпроти

## Суть
Команди з партнерів навпроти. Один описаний варіант — «Команди зі спільними фігурами». Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що визначає доступну дію кожного учасника | Команди у FFA · Команди зі спільними фігурами · Team-play 2 або 3 команди з чергуванням місць; заборона підказок зі штрафом | `falling-match/tetrinet` · `chess-abstract/santorini` · `board-digital/sequence` |

Для чернетки можна взяти вісь «що визначає доступну дію кожного учасника».

## Приклади
1. **TetriNET** (`falling-match/tetrinet`) — Правила партії задає сервер; +feature:team-play — команди. [Джерело](<https://en.wikipedia.org/wiki/TetriNET>)
2. **Santorini (Санторіні)** (`chess-abstract/santorini`) — Останній — win. 4 гравці: команди спільно виграють/програють. [Джерело](<https://en.wikipedia.org/wiki/Santorini_(game)>)
3. **Sequence** (`board-digital/sequence`) — Team-play 2 або 3 команди з чергуванням місць; заборона підказок зі штрафом. [Джерело](<https://www.ultraboardgames.com/sequence/game-rules.php>)
4. **Wordscapes** (`word-number/wordscapes`) — Team-window (custom-window): склад команди, запити хінтів. [Джерело](<https://en.wikipedia.org/wiki/Wordscapes>)
5. **Bombergirl (ボンバーガール)** · **Для першого прототипу** (`maze-arcade/bombergirl`) — Аркада Konami (2018): дві команди по 4 гравці на одній сітковій мапі. [Джерело](<https://en.wikipedia.org/wiki/Bombergirl>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 2. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що визначає доступну дію кожного учасника».

## Сусіди
`pass-turn` — Сторона, якій нема куди ходити, пропускає хід — і хід переходить до суперника, гра не зависає (Reversi, Ataxx, го).

## Непевне
—

## Чернетка картки
```yaml
- team-play: "🌳 Команди з партнерів навпроти ✍️ — Команди з партнерів навпроти."
```
