---
id: tile-exchange
written: template
kind: new
name_ua: "Обмін плиток замість ходу"
zone: game-logic/opponent
games: 16
coin: wood
coin_seen: {"wood": 1}
---
# Обмін плиток замість ходу

## Суть
Обмін плиток замість ходу. Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка позиція чи дія змінює права учасників | Обмін плиток замість ходу · Кнопки: «Підтвердити хід», «Обмін» (вибір плиток), «Скасувати» в межах ходу · скидання | `word-number/scrabble` · `board-digital/qwirkle-ingenious` · `word-number/watchword` |

Для чернетки можна взяти вісь «яка позиція чи дія змінює права учасників».

## Приклади
1. **Scrabble (цифрові версії; Words With Friends)** (`word-number/scrabble`) — Кнопки: Play/Submit, Shuffle (перемішати руку), Recall (повернути всі плитки цього ходу в руку), Swap/Exchange (вибір плиток для обміну), Pass, Resign. [Джерело](<https://en.wikipedia.org/wiki/Scrabble>)
2. **Qwirkle + Ingenious (Квіркл, Genial)** (`board-digital/qwirkle-ingenious`) — Кнопки: «Підтвердити хід», «Обмін» (вибір плиток), «Скасувати» в межах ходу. [Джерело](<https://en.wikipedia.org/wiki/Qwirkle>)
3. **Watchword** (`word-number/watchword`) — Скидання. [Джерело](<https://store.steampowered.com/app/2906730/Watchword/>)
4. **Equate** (`word-number/equate`) — У цифровій версії (якби була): drag плиток на поле, кнопки Play / Exchange / Pass, живий score-preview, підсвітка помилки в рівності. [Джерело](<https://en.wikipedia.org/wiki/Equate_(game)>)
5. **Beacon Patrol** · **Для першого прототипу** (`board-digital/beacon-patrol`) — Стос плиток — добір наприкінці ходу; кінець стосу й рук — кінець гри. [Джерело](<https://store.steampowered.com/app/2273850/Beacon_Patrol/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`tile-bag-draw` — Зберігай запас плиток як мішок.

## Непевне
—

## Чернетка картки
```yaml
- tile-exchange: "☘️ Обмін плиток замість ходу ✍️ — Обмін плиток замість ходу."
```
