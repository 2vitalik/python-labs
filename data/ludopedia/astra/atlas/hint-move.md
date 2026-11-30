---
id: hint-move
written: template
kind: new
name_ua: "Підказка ходу"
zone: interface/hud
games: 6
coin: wood
coin_seen: {"wood": 1}
---
# Підказка ходу

## Суть
Підказка ходу. Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дії або факти лишаються видимими | Підказка ходу · підказка розстановки · Бездіяльність кілька секунд → анімація-підказка можливого ходу (hint-move) | `falling-match/bejeweled` · `push-slide/paper-mario-the-origami-king` · `falling-match/candy-crush` |

Для чернетки можна взяти вісь «які дії або факти лишаються видимими».

## Приклади
1. **Bejeweled (1–3, Twist)** (`falling-match/bejeweled`) — Підказка ходу. [Джерело](<https://en.wikipedia.org/wiki/Bejeweled_3>)
2. **Paper Mario: The Origami King — бойова кільцева сітка** (`push-slide/paper-mario-the-origami-king`) — Підказка розстановки. [Джерело](<https://www.mariowiki.com/Paper_Mario:_The_Origami_King>)
3. **Candy Crush Saga** (`falling-match/candy-crush`) — Бездіяльність кілька секунд → анімація-підказка можливого ходу (hint-move). [Джерело](<https://en.wikipedia.org/wiki/Candy_Crush_Saga>)
4. **Ice-sliding puzzles (Inertia і жанр «ковзай до упору»)** (`push-slide/ice-sliding-puzzles`) — Стрілка. [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/inertia.html>)
5. **Zoo Keeper** · **Для першого прототипу** (`falling-match/zoo-keeper`) — (спільна з Bejeweled. [Джерело](<https://en.wikipedia.org/wiki/Zoo_Keeper_(2003_video_game)>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`telegraph-marker` — Перед ходом ворога на полі позначено, куди він вдарить чи піде наступного ходу, — гравець встигає відійти (Into the Breach).

## Непевне
—

## Чернетка картки
```yaml
- hint-move: "☘️ Підказка ходу ✍️ — (спільна з Bejeweled."
```
