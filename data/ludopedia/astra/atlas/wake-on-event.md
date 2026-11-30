---
id: wake-on-event
written: template
kind: new
name_ua: "Сплячий ворог прокидається"
zone: entities/state
games: 5
coin: tin
coin_seen: {"tin": 2}
---
# Сплячий ворог прокидається

## Суть
Сплячий ворог прокидається. Один описаний варіант — «сплячий кіт прокидається». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Хто реагує на присутність або дію іншої сутності | сплячий кіт прокидається · Сплячий ворог прокидається · Ворог прокидається від події | `maze-arcade/maze-mice` · `thinky/drod` · `push-slide/adventures-of-lolo` |

Для чернетки можна взяти вісь «хто реагує на присутність або дію іншої сутності».

## Приклади
1. **Maze Mice** (`maze-arcade/maze-mice`) — Сплячий кіт — спить; прокидається, коли мишка пробігає повз. [Джерело](<https://store.steampowered.com/app/3385370/Maze_Mice/>)
2. **Deadly Rooms of Death (DROD: King Dugan's Dungeon)** (`thinky/drod`) — Сплячий ворог прокидається. [Джерело](<https://en.wikipedia.org/wiki/Deadly_Rooms_of_Death>)
3. **Adventures of Lolo (Eggerland)** (`push-slide/adventures-of-lolo`) — Ворог прокидається від події. [Джерело](<https://en.wikipedia.org/wiki/Adventures_of_Lolo>)
4. **Leaf's Odyssey** (`thinky/leafs-odyssey`) — Статуї. [Джерело](<https://store.steampowered.com/app/2880750/Leafs_Odyssey/>)
5. **Wizard's Way Out** · **Для першого прототипу** (`push-slide/wizards-way-out`) — Варта прокидається («They Have Awoken…»). · Рахунок: нема; з 2024 — позначки «пройдено / опановано». [Джерело](<https://kikimora.itch.io/wizards-way-out-free>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`sleeping-enemy` — Сплячий ворог прокидається поруч.

## Непевне
—

## Чернетка картки
```yaml
- wake-on-event: "🌳 Сплячий ворог прокидається ✍️ — Сплячий ворог прокидається."
```
