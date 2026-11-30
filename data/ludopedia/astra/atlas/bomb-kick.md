---
id: bomb-kick
written: template
kind: new
name_ua: "Штовхнути бомбу ногою"
zone: entities/legality
games: 5
coin: tin
coin_seen: {"tin": 2}
---
# Штовхнути бомбу ногою

## Суть
Штовхнути бомбу ногою. Один описаний варіант — «Штовхнути ногою, ковзає до упору». Відокрем перевірку дозволеного ходу від зміни поля. Для забороненого ходу позиція перед спробою та після неї має збігатися.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що дозволяє рух через клітину або над нею | Штовхнути бомбу ногою · Штовхнути ногою, ковзає до упору · Вибух зачепив бомбу чи бочку | `maze-arcade/bomberman` · `grid-platformer/kickle-cubicle` · `dig-gravity/mine-bombers` |

Для чернетки можна взяти вісь «що дозволяє рух через клітину або над нею».

## Приклади
1. **Bomberman** (`maze-arcade/bomberman`) — Kick / Power Glove / Skull (Super-серія) — штовхнути бомбу ногою / підняти й кинути / прокляття. [Джерело](<https://en.wikipedia.org/wiki/Super_Bomberman>)
2. **Kickle Cubicle (迷宮島)** (`grid-platformer/kickle-cubicle`) — Штовхнути ногою, ковзає до упору. [Джерело](<https://en.wikipedia.org/wiki/Kickle_Cubicle>)
3. **Mine Bombers** (`dig-gravity/mine-bombers`) — Вибух зачепив бомбу чи бочку. [Джерело](<https://www.dosgames.com/game/mine-bombers>)
4. **Bomberman — battle mode (Super Bomberman, Super Bomberman R / R Online / R 2)** (`maze-arcade/bomberman-battle-mode`) — Kick / Punch / Throw — штовхнути бомбу ногою, вдарити кулаком, підняти й кинути. [Джерело](<https://en.wikipedia.org/wiki/Super_Bomberman>)
5. **Crazy Arcade BnB (Bomb and Bubbles)** · **Для першого прототипу** (`maze-arcade/crazy-arcade-bnb`) — Hot potato «Time Bomb»: носій має передати бомбу дотиком за 5 с, інакше пастка і новий носій. [Джерело](<https://en.wikipedia.org/wiki/Crazy_Arcade>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`bomb-fuse` — Ввід кладе бомбу на клітину під гравцем, і за N тіків вона вибухає (сам вибух — «Вибух заданої форми»).

## Непевне
—

## Чернетка картки
```yaml
- bomb-kick: "🌳 Штовхнути бомбу ногою ✍️ — Штовхнути бомбу ногою."
```
