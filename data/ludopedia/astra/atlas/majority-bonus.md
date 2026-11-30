---
id: majority-bonus
written: template
kind: new
name_ua: "Бонус за перевагу над кожним суперником"
zone: game-logic/score
games: 8
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Бонус за перевагу над кожним суперником

## Суть
Бонус за перевагу над кожним суперником. Один описаний варіант — «Бонус першому й другому акціонеру з правилами нічиїх». Зафіксуй подію, за яку нараховуються очки, та запиши рахунок до і після неї. Повторний показ того самого поля має зберігати суму.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку групу або область оцінюють | Бонус першому й другому акціонеру з правилами нічиїх · королівські милості · храми | `board-digital/acquire` · `board-digital/castles-of-mad-king-ludwig` · `board-digital/cacao` |

Для чернетки можна взяти вісь «яку групу або область оцінюють».

## Приклади
1. **Acquire** (`board-digital/acquire`) — Бонус першому й другому акціонеру з правилами нічиїх. [Джерело](<https://www.ultraboardgames.com/acquire/game-rules.php>)
2. **Castles of Mad King Ludwig (Замки божевільного короля Людвіга)** (`board-digital/castles-of-mad-king-ludwig`) — Наприкінці — таємні бонус-картки й королівські милості за більшість. [Джерело](<https://beziergames.com/collections/all-games/products/castles?yoReviewsPage=2>)
3. **Cacao (Какао)** (`board-digital/cacao`) — Храми. [Джерело](<https://www.ultraboardgames.com/cacao/game-rules.php>)
4. **Five Tribes** (`board-digital/five-tribes`) — Бонус за перевагу над кожним суперником. [Джерело](<https://www.ultraboardgames.com/five-tribes/game-rules.php>)
5. **Through the Desert (Крізь пустелю)** · **Для першого прототипу** (`board-digital/through-the-desert`) — Як в інших іграх сімʼї. [Джерело](<https://www.ultraboardgames.com/through-the-desert/game-rules.php>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «яку групу або область оцінюють».

## Сусіди
`time-bonus` — Наприкінці рівня залишок часу перетворюється на очки — що швидше пройшов, то більше.

## Непевне
—

## Чернетка картки
```yaml
- majority-bonus: "☘️ Бонус за перевагу над кожним суперником ✍️ — Як в інших іграх сімʼї."
```
