---
id: trapdoor-fake-floor
written: template
kind: new
name_ua: "Фальшпідлога"
zone: entities/legality
games: 5
coin: wood
coin_seen: {"wood": 2}
---
# Фальшпідлога

## Суть
Фальшпідлога. Відокрем перевірку дозволеного ходу від зміни поля. Для забороненого ходу позиція перед спробою та після неї має збігатися.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан має клітина після взаємодії | Фальшпідлога · Люк (trapdoor) — один стан deadly, другий — безпечний; перемикається струмом · Люк (trap door) — Джим провалюється й гине | `grid-platformer/lode-runner` · `roguelike/castle-doctrine` · `grid-platformer/booty` |

Для чернетки можна взяти вісь «який стан має клітина після взаємодії».

## Приклади
1. **Lode Runner** (`grid-platformer/lode-runner`) — Пастка (trapdoor) — не тримає: усі провалюються крізь неї. [Джерело](<https://en.wikipedia.org/wiki/Lode_Runner>)
2. **The Castle Doctrine** (`roguelike/castle-doctrine`) — Люк (trapdoor) — один стан deadly, другий — безпечний; перемикається струмом. [Джерело](<https://en.wikipedia.org/wiki/The_Castle_Doctrine>)
3. **Lode Runner: The Legend Returns** (`grid-platformer/lode-runner-the-legend-returns`) — Фальш-ґрунт (trapdoor turf) — порожнеча: усі провалюються. [Джерело](<https://en.wikipedia.org/wiki/Lode_Runner:_The_Legend_Returns>)
4. **Booty** (`grid-platformer/booty`) — Люк (trap door) — Джим провалюється й гине. [Джерело](<https://en.wikipedia.org/wiki/Booty_(video_game)>)
5. **Mappy** · **Для першого прототипу** (`grid-platformer/mappy`) — Рахунок: речі × множник пари, оглушення, мікрохвилі, дзвін, люк, відскоки по 10. [Джерело](<https://en.wikipedia.org/wiki/Mappy>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`tile-merge` — Дві однакові плитки, що зʼїхались, стають однією з подвоєним значенням (2 + 2 = 4 у 2048), різні — стоять поруч.

## Непевне
—

## Чернетка картки
```yaml
- trapdoor-fake-floor: "☘️ Фальшпідлога ✍️ — Фальшпідлога."
```
