---
id: word-list-checkoff
written: template
kind: new
name_ua: "Список цілей, що викреслюються"
zone: interface/hud
games: 5
coin: wood
coin_seen: {"wood": 1}
---
# Список цілей, що викреслюються

## Суть
Список цілей, що викреслюються. Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дії або факти лишаються видимими | Список цілей, що викреслюються · Список слів із пропусками й викресленими · Список для вписування з групами й викресленням | `word-number/word-search` · `word-number/12-word-searches` · `word-number/fill-in` |

Для чернетки можна взяти вісь «які дії або факти лишаються видимими».

## Приклади
1. **Word search (Пошук слів)** (`word-number/word-search`) — Список слів з викресленими. [Джерело](<https://en.wikipedia.org/wiki/Word_search>)
2. **12 Word Searches** (`word-number/12-word-searches`) — Список слів із пропусками й викресленими. [Джерело](<https://playcebo.itch.io/12-word-searches>)
3. **Fill-In (Kriss Kross, Word Fit)** (`word-number/fill-in`) — Список для вписування з групами й викресленням. [Джерело](<https://en.wikipedia.org/wiki/Fill-In_(puzzle)>)
4. **Letter Coins** (`word-number/letter-coins`) — У цифровій версії game-screen: дві сітки поруч (лице і дзеркальний зворот), word-list-panel з викресленням, комірки для олівцевих позначок. [Джерело](<https://noblesteedgames.itch.io/letter-coins>)
5. **Nansuke (Number Skeleton)** · **Для першого прототипу** (`word-number/nansuke`) — Список елементів для вписування з викресленням. [Джерело](<https://www.nikoli.co.jp/en/puzzles/nansuke/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`found-words-list` — Список знайдених слів з дублюванням-забороною.

## Непевне
—

## Чернетка картки
```yaml
- word-list-checkoff: "☘️ Список цілей, що викреслюються ✍️ — Список цілей, що викреслюються."
```
