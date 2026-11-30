---
id: found-words-list
written: template
kind: new
name_ua: "Список знайдених слів з дублюванням-забороною"
zone: interface/hud
games: 8
coin: wood
coin_seen: {"wood": 1}
---
# Список знайдених слів з дублюванням-забороною

## Суть
Список знайдених слів з дублюванням-забороною. Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дії або факти лишаються видимими | Список знайдених слів з дублюванням-забороною · Списки слів кожного гравця · Game-screen: quote-dashes над сіткою, сітка, found-words-list | `word-number/boggle` · `word-number/balda` · `word-number/gridogram` |

Для чернетки можна взяти вісь «які дії або факти лишаються видимими».

## Приклади
1. **Boggle** (`word-number/boggle`) — Список знайдених слів раунду. [Джерело](<https://en.wikipedia.org/wiki/Boggle>)
2. **Балда (Balda)** (`word-number/balda`) — Списки слів кожного гравця. [Джерело](<https://ru.wikipedia.org/wiki/Балда_(игра)>)
3. **Gridogram** (`word-number/gridogram`) — Game-screen: quote-dashes над сіткою, сітка, found-words-list (алфавітний, золоті й сині), заклик «Aim for gold», кнопки 🗑️ / Give Up / Reset. [Джерело](<https://www.gridogram.com/>)
4. **Apple News+ Quartiles** (`word-number/quartiles`) — Скільки очок до наступного рангу. [Джерело](<https://www.cultofmac.com/how-to/quartiles>)
5. **Wordament** · **Для першого прототипу** (`word-number/wordament`) — Знайдене слово — повтор того самого слова не рахується. [Джерело](<https://blogs.windows.com/devices/2012/08/20/challenge-your-mind-and-the-world-with-wordament/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`word-list-checkoff` — Список цілей, що викреслюються.

## Непевне
—

## Чернетка картки
```yaml
- found-words-list: "☘️ Список знайдених слів з дублюванням-забороною ✍️ — Список знайдених слів з дублюванням-забороною."
```
