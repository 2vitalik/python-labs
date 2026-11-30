---
id: paid-hint
written: template
kind: new
name_ua: "Підказка за покупку"
zone: game-logic/economy
games: 7
coin: wood
coin_seen: {"wood": 2}
---
# Підказка за покупку

## Суть
Підказка за покупку. Один описаний варіант — «Підказка коштує очок/прогресу». Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що визначає надходження або витрату ресурсу | Підказка коштує очок/прогресу · Shop-window: вбивці · Підказка за покупку | `falling-match/chuzzle` · `push-slide/slayaway-camp` · `grid-platformer/mekorama` |

Для чернетки можна взяти вісь «що визначає надходження або витрату ресурсу».

## Приклади
1. **Chuzzle** (`falling-match/chuzzle`) — Підказка коштує очок/прогресу. [Джерело](<https://en.wikipedia.org/wiki/Chuzzle>)
2. **Slayaway Camp** (`push-slide/slayaway-camp`) — Shop-window: вбивці (зокрема за мотивами культових хорорів), gore-паки анімацій (дробарка, газонокосарка), підказки й проходження. [Джерело](<https://www.imore.com/slayaway-camp-game-guide>)
3. **Mekorama** (`grid-platformer/mekorama`) — Підказка за покупку. [Джерело](<https://en.wikipedia.org/wiki/Mekorama>)
4. **Wordscapes** (`word-number/wordscapes`) — Shop-window: монети, Piggy Bank, вимкнення реклами. [Джерело](<https://en.wikipedia.org/wiki/Wordscapes>)
5. **Humbug** · **Для першого прототипу** (`push-slide/humbug`) — Модель: безкоштовна гра з рекламою; «No Ads» $2.99, монети пакетами. [Джерело](<https://www.pocketgamer.com/humbug/review/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`hint-sequence` — Підказка — наступний крок розвʼязку.

## Непевне
—

## Чернетка картки
```yaml
- paid-hint: "☘️ Підказка за покупку ✍️ — Підказка за покупку."
```
