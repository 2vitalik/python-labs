---
id: secret-objective
written: template
kind: new
name_ua: "Таємна ціль гравця з карти"
zone: game-logic/win
games: 11
coin: wood
coin_seen: {"wood": 2}
---
# Таємна ціль гравця з карти

## Суть
Зберігай ціль разом з її власником. Відображення чужої позиції повинно приховувати цю ціль до передбаченого правилами моменту.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Коли стає відомою персональна ціль | Плюс 1 особистий монумент (таємний) · Картка цілі (Objective) — 3 у руці; таємна до виконання · Таємна ціль гравця з карти | `board-digital/tiny-towns` · `tactics/warhammer-underworlds` · `hidden-deduction/nuns-on-the-run` |

Для чернетки можна взяти вісь «коли стає відомою персональна ціль».

## Приклади
1. **Tiny Towns (Крихітні містечка)** (`board-digital/tiny-towns`) — Плюс 1 особистий монумент (таємний). [Джерело](<https://www.ultraboardgames.com/tiny-towns/game-rules.php>)
2. **Warhammer Underworlds** (`tactics/warhammer-underworlds`) — Картка цілі (Objective) — 3 у руці; таємна до виконання. [Джерело](<https://rulespal.com/warhammer-underworlds/rulebook>)
3. **Nuns on the Run** (`hidden-deduction/nuns-on-the-run`) — Таємна ціль гравця з карти. [Джерело](<https://mind-maze.uk/nuns-on-the-run/rules/notr-rules.pdf>)
4. **Torres** (`board-digital/torres`) — Карта майстра — одна відкрита: таємна необовʼязкова ціль з бонусом. [Джерело](<https://en.wikipedia.org/wiki/Torres_(board_game)>)
5. **Combat Commander: Europe** · **Для першого прототипу** (`tactics/combat-commander-europe`) — Ціль (Objective) — контролює той, хто останнім одноосібно зайняв гекс. [Джерело](<https://www.gmtgames.com/p-1028-combat-commander-europemed-20th-anniversary-edition.aspx>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`public-objectives` — Зроби умови отримання винагороди видимими всім учасникам.

## Непевне
—

## Чернетка картки
```yaml
- secret-objective: "☘️ Таємна ціль гравця з карти ✍️ — Зберігай ціль разом з її власником."
```
