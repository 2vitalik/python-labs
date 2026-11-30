---
id: named-resource-all-place
written: template
kind: new
name_ua: "Один називає — всі кладуть"
zone: game-logic/opponent
games: 5
coin: tin
coin_seen: {"tin": 1}
---
# Один називає — всі кладуть

## Суть
Один називає — всі кладуть. Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що роблять учасники після спільного відкриття | Один називає — всі кладуть · як Tiny Towns · Хід = одна названа плитка; усі гравці кладуть одночасно | `board-digital/tiny-towns` · `board-digital/nmbr-9` · `board-digital/take-it-easy` |

Для чернетки можна взяти вісь «що роблять учасники після спільного відкриття».

## Приклади
1. **Tiny Towns (Крихітні містечка)** (`board-digital/tiny-towns`) — Один називає — всі кладуть. [Джерело](<https://www.ultraboardgames.com/tiny-towns/game-rules.php>)
2. **NMBR 9** (`board-digital/nmbr-9`) — Як Tiny Towns. [Джерело](<https://www.meeplelikeus.co.uk/nmbr-9-2017/>)
3. **Take It Easy** (`board-digital/take-it-easy`) — Хід = одна названа плитка; усі гравці кладуть одночасно. [Джерело](<https://en.wikipedia.org/wiki/Take_It_Easy_(game)>)
4. **Railroad Ink** (`board-digital/railroad-ink`) — Кнопка «завершити раунд» активна лише коли використано всі 4 грані або решту справді нема куди поставити. [Джерело](<https://www.ultraboardgames.com/railroad-ink/game-rules.php>)
5. **Karuba (Каруба)** · **Для першого прототипу** (`board-digital/karuba`) — Лідер відкриває верхній тайл стосу й називає номер. [Джерело](<https://www.ultraboardgames.com/karuba/game-rules.php>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`swipe-all-shift` — Увесь ряд/стовпець до упору за один ввід.

## Непевне
—

## Чернетка картки
```yaml
- named-resource-all-place: "🌳 Один називає — всі кладуть ✍️ — Один називає — всі кладуть."
```
