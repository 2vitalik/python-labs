---
id: clear-all-goal
written: template
kind: new
name_ua: "Перемога після очищення поля"
zone: game-logic/win
games: 14
coin: wood
coin_seen: {"wood": 1}
---
# Перемога після очищення поля

## Суть
Перемога після очищення поля. Один описаний варіант — «Прибрати всі плитки рівня». Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що повинно зникнути або заповнити поле | Прибрати всі плитки рівня · знищити всі блоки · Перемога: нема (рекорд дня) / повне очищення в Puzzle | `falling-match/trouballs` · `push-slide/kitten-kaboodle` · `word-number/daves-word-game` |

Для чернетки можна взяти вісь «що повинно зникнути або заповнити поле».

## Приклади
1. **Trouballs** (`falling-match/trouballs`) — Мета рівня — прибрати всі кулі до кінця таймера. [Джерело](<https://en.wikipedia.org/wiki/Trouballs>)
2. **Kitten Kaboodle (Nyan Nyan Panic)** (`push-slide/kitten-kaboodle`) — Дві умови перемоги (двері або всі блоки). [Джерело](<https://en.wikipedia.org/wiki/Kitten_Kaboodle>)
3. **Dave's Word Game** (`word-number/daves-word-game`) — Перемога: нема (рекорд дня) / повне очищення в Puzzle. [Джерело](<https://www.electrondance.com/?p=18599>)
4. **Magical Tetris Challenge** (`falling-match/magical-tetris-challenge`) — Мішені (Target, GBC) — зчистити всі заданою послідовністю фігур. [Джерело](<https://en.wikipedia.org/wiki/Magical_Tetris_Challenge>)
5. **Dissembler** · **Для першого прототипу** (`falling-match/dissembler`) — Мета — прибрати всі плитки; це match-3, перевернутий у детермінований пазл із безкоштовним undo. [Джерело](<https://store.steampowered.com/app/797620/Dissembler/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`n-in-a-row-win` — Після кожного ходу гра перевіряє, чи склалась лінія з N своїх фішок поспіль — по горизонталі, вертикалі й обох діагоналях — і оголошує переможця, підсвітивши лінію (хрестики-нулики — 3, «4 в ряд» — 4, гомоку — 5).

## Непевне
—

## Чернетка картки
```yaml
- clear-all-goal: "☘️ Перемога після очищення поля ✍️ — Перемога після очищення поля."
```
