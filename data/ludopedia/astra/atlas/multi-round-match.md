---
id: multi-round-match
written: template
kind: new
name_ua: "Матч з раундів до N очок"
zone: game-logic/score
games: 7
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Матч з раундів до N очок

## Суть
Матч з раундів до N очок. Один описаний варіант — «Партія з кількох раундів». Зафіксуй подію, за яку нараховуються очки, та запиши рахунок до і після неї. Повторний показ того самого поля має зберігати суму.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані порівнюють наприкінці спроби | Матч з раундів до N очок · AI: жадібний «зберегти рідкісні кольори» · Партія з кількох раундів | `chess-abstract/kamisado` · `board-digital/penguin-party` · `connect-rotate/saboteur` |

Для чернетки можна взяти вісь «які дані порівнюють наприкінці спроби».

## Приклади
1. **Kamisado** (`chess-abstract/kamisado`) — End-screen: раунд виграно (яка вежа, скільки очок), матч виграно. [Джерело](<https://www.ultraboardgames.com/kamisado/game-rules.php>)
2. **Penguin Party** (`board-digital/penguin-party`) — AI: жадібний «зберегти рідкісні кольори»; оцінка «скільки гнізд блокую суперникам» — ; повний перебір кінця раунду з прихованими руками. [Джерело](<https://www.gumnut.com.au/products/penguin-party>)
3. **Saboteur (+ Saboteur 2)** (`connect-rotate/saboteur`) — Партія з кількох раундів. [Джерело](<https://en.wikipedia.org/wiki/Saboteur_(card_game)>)
4. **Hanamikoji** (`tower-lanes/hanamikoji`) — Secret-карта — відкривається й рахується в кінці раунду. [Джерело](<https://rulespal.com/hanamikoji/rulebook>)
5. **EinStein würfelt nicht!** · **Для першого прототипу** (`chess-abstract/einstein-wurfelt-nicht`) — Match-setup: суперник, довжина матчу (1 / Best of Five), розстановка вільна / випадкова, варіант 6×6. [Джерело](<https://en.wikipedia.org/wiki/EinStein_w%C3%BCrfelt_nicht!>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які дані порівнюють наприкінці спроби».

## Сусіди
`round-wins-match` — Матч до N виграних раундів.

## Непевне
—

## Чернетка картки
```yaml
- multi-round-match: "☘️ Матч з раундів до N очок ✍️ — Матч з раундів до N очок."
```
