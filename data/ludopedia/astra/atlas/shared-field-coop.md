---
id: shared-field-coop
written: template
kind: new
name_ua: "Двоє гравців на одному ширшому полі"
zone: game-logic/opponent
games: 11
coin: tin
coin_seen: {"tin": 1, "silver": 1}
---
# Двоє гравців на одному ширшому полі

## Суть
Двоє гравців на одному ширшому полі. Один описаний варіант — «2P одночасно на одному полі з окремими життями». Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як гравці передають або узгоджують свої ходи | 2P одночасно на одному полі з окремими життями · Двоє гравців на одному ширшому полі · Кілька гравців одночасно на одному полі | `maze-arcade/clu-clu-land` · `falling-match/quarth` · `hidden-deduction/minesweeper-together` |

Для чернетки можна взяти вісь «як гравці передають або узгоджують свої ходи».

## Приклади
1. **Clu Clu Land** (`maze-arcade/clu-clu-land`) — 2P одночасно на одному полі з окремими життями. [Джерело](<https://en.wikipedia.org/wiki/Clu_Clu_Land>)
2. **Quarth (Кварт)** (`falling-match/quarth`) — Двоє гравців на одному ширшому полі. [Джерело](<https://en.wikipedia.org/wiki/Quarth>)
3. **Minesweeper Together** (`hidden-deduction/minesweeper-together`) — Час: гравці діють одночасно, без ходів і без таймера ходу («Playable without Timed Input»); versus — гонка. [Джерело](<https://store.steampowered.com/app/3550060/Minesweeper_Together/>)
4. **Death Squared** (`thinky/death-squared`) — Mode-coop: Story 1–2, Party 2–4; local-multiplayer на одному пристрої; онлайн лише через Parsec / Remote Play Together. [Джерело](<https://store.steampowered.com/app/471810/Death_Squared/>)
5. **The Night Cage** · **Для першого прототипу** (`board-digital/the-night-cage`) — Mode-coop — уся гра кооперативна; соло з чотирма вʼязнями. [Джерело](<https://en.wikipedia.org/wiki/The_Night_Cage>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥈 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «як гравці передають або узгоджують свої ходи».

## Сусіди
`local-coop` — Двоє на одному екрані/спліті.

## Непевне
—

## Чернетка картки
```yaml
- shared-field-coop: "🌳 Двоє гравців на одному ширшому полі ✍️ — Двоє гравців на одному ширшому полі."
```
