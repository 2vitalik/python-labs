---
id: auto-walker-guide
written: template
kind: new
name_ua: "Вести автоходців до виходу"
zone: entities/move
games: 10
coin: silver
coin_seen: {"silver": 1}
---
# Вести автоходців до виходу

## Суть
Вести автоходців до виходу. Один описаний варіант — «тут {control: assign-skill, quota: percent}». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що вказує напрямок наступного кроку | тут {control: assign-skill, quota: percent} · ведеш автономного ходока зміною поля · Вести автоходців до виходу | `dig-gravity/lemmings` · `falling-match/tetris-plus` · `grid-platformer/troddlers` |

Для чернетки можна взяти вісь «що вказує напрямок наступного кроку».

## Приклади
1. **Lemmings** (`dig-gravity/lemmings`) — Тут {control: assign-skill, quota: percent}. [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
2. **Tetris Plus** (`falling-match/tetris-plus`) — Ведеш автономного ходока зміною поля. [Джерело](<https://en.wikipedia.org/wiki/Tetris_Plus>)
3. **Troddlers** (`grid-platformer/troddlers`) — Вести автоходців до виходу. [Джерело](<https://en.wikipedia.org/wiki/Troddlers>)
4. **Echochrome** (`thinky/echochrome`) — Тут керують не ходоком, а ракурсом. [Джерело](<https://en.wikipedia.org/wiki/Echochrome>)
5. **Krusty's Fun House** · **Для першого прототипу** (`grid-platformer/krustys-fun-house`) — Вентилятор, що дме автоходців у свій бік; повернутий до стіни — «загін». [Джерело](<https://en.wikipedia.org/wiki/Krusty%27s_Fun_House>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`move-auto` — Сутність щотіку сама йде вперед, а ввід лише змінює напрям (змійка, Pac-Man).

## Непевне
—

## Чернетка картки
```yaml
- auto-walker-guide: "🥈 Вести автоходців до виходу ✍️ — Вести автоходців до виходу."
```
