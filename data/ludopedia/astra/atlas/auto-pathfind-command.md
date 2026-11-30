---
id: auto-pathfind-command
written: template
kind: new
name_ua: "Команда — ціль-клітина, шлях будує рушій"
zone: entities/move
games: 8
coin: tin
coin_seen: {"tin": 1}
---
# Команда — ціль-клітина, шлях будує рушій

## Суть
Команда — ціль-клітина, шлях будує рушій. Один описаний варіант — «клік по плитці, кіт іде сам». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Коли шукають або перераховують шлях | клік по плитці, кіт іде сам · Команда — ціль-клітина, шлях будує рушій · з codingame-hypersonic | `push-slide/katti` · `program-robots/codingame-hypersonic` · `program-robots/codingame-soak-overflow` |

Для чернетки можна взяти вісь «коли шукають або перераховують шлях».

## Приклади
1. **Katti** (`push-slide/katti`) — На плитці кіт → block (плитка лише здригається, кіт підскакує). [Джерело](<https://kultisti.itch.io/katti>)
2. **CodinGame: Hypersonic** (`program-robots/codingame-hypersonic`) — Бот не керує кроком напряму: ціль-клітина, шлях будує суддя — тому стратегія вирішує «куди», а не «як». [Джерело](<https://www.codingame.com/multiplayer/bot-programming/hypersonic>)
3. **CodinGame Summer Challenge 2025: Soak Overflow** (`program-robots/codingame-soak-overflow`) — З codingame-hypersonic. [Джерело](<https://github.com/CodinGame/SummerChallenge2025-SoakOverflow>)
4. **YENDOR** (`program-robots/yendor`) — Сенсори як API різної сили: 3×3 → радіус → найближчий обʼєкт → шлях → уся мапа (кожен окремо ; pathfind_to з BFS/A* — ). [Джерело](<https://olifog.itch.io/yendor>)
5. **CodinGame: Cellularena (Winter Challenge 2024)** · **Для першого прототипу** (`program-robots/codingame-cellularena`) — Replay будь-якого матчу; local-referee: рушій відкритий (Maven, Java), параметр гри SHOW_WALL_POINTS показує «сайд-квест» — очки за стіни від зіткнень власних ростів. [Джерело](<https://github.com/CodinGame/WinterChallenge2024-Cellularena>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`move-auto` — Сутність щотіку сама йде вперед, а ввід лише змінює напрям (змійка, Pac-Man).

## Непевне
—

## Чернетка картки
```yaml
- auto-pathfind-command: "🌳 Команда — ціль-клітина, шлях будує рушій ✍️ — Команда — ціль-клітина, шлях будує рушій."
```
