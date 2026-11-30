---
id: relative-turn-controls
written: template
kind: new
name_ua: "Відносне керування ліво/право"
zone: interface/input
games: 7
coin: wood
coin_seen: {"wood": 2}
---
# Відносне керування ліво/право

## Суть
Відносне керування ліво/право. Один описаний варіант — «Відносні повороти ліво/право». Перетвори дію гравця на команду з потрібними параметрами. Перевір результат на конкретній позиції, зокрема біля краю поля.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як перетворюються команди руху | Відносне керування ліво/право · Відносні повороти ліво/право · Відносне керування (поворот + уперед) і камера за ботом у 3D | `maze-arcade/snake` · `program-robots/block-maze-games` · `grid-platformer/kiki-the-nano-bot` |

Для чернетки можна взяти вісь «як перетворюються команди руху».

## Приклади
1. **Snake (Змійка) / Nibbles / Nokia Snake** (`maze-arcade/snake`) — Відносне керування ліво/право. [Джерело](<https://en.wikipedia.org/wiki/Snake_(video_game_genre)>)
2. **Blockly Games Maze і Code.org Classic Maze** (`program-robots/block-maze-games`) — Відносні повороти ліво/право. [Джерело](<https://blockly.games/maze>)
3. **Kiki the Nano Bot** (`grid-platformer/kiki-the-nano-bot`) — Відносне керування (поворот + уперед) і камера за ботом у 3D. [Джерело](<https://transmutrix.itch.io/kiki-the-nanobot>)
4. **Park It!** (`push-slide/park-it`) — Поворот авто зі зсувом у сусідню клітину одним ходом (тут — custom). [Джерело](<https://store.steampowered.com/app/2989830/Park_It/>)
5. **Achtung, die Kurve! (Увага, поворот!)** · **Для першого прототипу** (`maze-arcade/achtung-die-kurve`) — Керування відносне: «ліво» = проти годинникової стрілки від поточного напряму. [Джерело](<https://en.wikipedia.org/wiki/Achtung,_die_Kurve!>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`keyboard-controls` — Рух, дії, перепризначення клавіш.

## Непевне
—

## Чернетка картки
```yaml
- relative-turn-controls: "☘️ Відносне керування ліво/право ✍️ — Відносне керування ліво/право."
```
