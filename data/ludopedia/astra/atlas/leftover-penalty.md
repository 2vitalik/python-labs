---
id: leftover-penalty
written: template
kind: catalog
name_ua: "Штраф за залишок"
zone: game-logic/score
games: 27
coin: wood
coin_seen: {"wood": 1}
---
# Штраф за залишок

## Суть
Наприкінці партії гравець втрачає очки за все, що не встиг викласти чи заповнити (Blokus, Scrabble, Azul).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані порівнюють наприкінці спроби | жетон за кожну невикладену карту · штраф за незакриті контракти · мінус залишок руки | `board-digital/penguin-party` · `connect-rotate/pipeline-capstone` · `word-number/sumoku` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані порівнюють наприкінці спроби».

## Приклади
1. **Penguin Party** (`board-digital/penguin-party`) — Хто не може покласти карту, скидає руку й бере штрафні жетони за кожну невикладену; хто виклав усі — повертає 2 жетони. [Джерело](<https://www.gumnut.com.au/products/penguin-party>)
2. **Pipeline (Capstone Games)** (`connect-rotate/pipeline-capstone`) — Штраф за незакриті контракти. [Джерело](<https://opinionatedgamers.com/2019/09/23/dale-yu-first-impressions-of-pipeline/>)
3. **Sumoku** (`word-number/sumoku`) — Рахунок: сума плиток ліній, які гравець створив чи продовжив, мінус залишок у руці. [Джерело](<https://www.ultraboardgames.com/sumoku/game-rules.php>)
4. **Cathedral (Собор)** (`chess-abstract/cathedral`) — Клітини невикладеного. [Джерело](<https://en.wikipedia.org/wiki/Cathedral_(board_game)>)
5. **Project L** · **Для першого прототипу** (`board-digital/project-l`) — Наприкінці: очки за розвʼязані пазли мінус вартість недороблених. [Джерело](<https://cdn.svc.asmodee.net/production-asmodeees/uploads/2023/06/BCUPRL01ML2_Reglamento_.pdf>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`public-objectives` — Зроби умови отримання винагороди видимими всім учасникам.

## Непевне
—
