---
id: flee-player
written: template
kind: new
name_ua: "Утеча від гравця"
zone: entities/move
games: 10
coin: tin
coin_seen: {"tin": 3}
---
# Утеча від гравця

## Суть
Утеча від гравця. Один описаний варіант — «тут утеча від блоків-монстрів, а не від гравця». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що вказує напрямок наступного кроку | тут утеча від блоків-монстрів, а не від гравця · утікачі біжать від Зека · Сутність тікає від гравця | `thinky/leafs-odyssey` · `maze-arcade/zoo-keeper-taito` · `push-slide/slayaway-camp` |

Для чернетки можна взяти вісь «що вказує напрямок наступного кроку».

## Приклади
1. **Leaf's Odyssey** (`thinky/leafs-odyssey`) — Тут утеча від блоків-монстрів, а не від гравця. [Джерело](<https://store.steampowered.com/app/2880750/Leafs_Odyssey/>)
2. **Zoo Keeper (Taito, аркада)** (`maze-arcade/zoo-keeper-taito`) — Утікачі біжать від Зека. [Джерело](<https://en.wikipedia.org/wiki/Zoo_Keeper_(1983_video_game)>)
3. **Slayaway Camp** (`push-slide/slayaway-camp`) — Сутність тікає від гравця. [Джерело](<https://www.imore.com/slayaway-camp-game-guide>)
4. **Number Munchers / Word Munchers** (`word-number/number-munchers`) — Ворог тікає від гравця. [Джерело](<https://en.wikipedia.org/wiki/Number_Munchers>)
5. **Pâquerette Down the Bunburrows** · **Для першого прототипу** (`push-slide/paquerette-down-the-bunburrows`) — Сутність тікає від джерела (тут — крок від героїні; Slayaway — ковзання від вбивці). [Джерело](<https://store.steampowered.com/app/1628610/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`chase-player` — Сутність щотіку наближається до цілі — ворог до гравця, пес до господаря.

## Непевне
—

## Чернетка картки
```yaml
- flee-player: "🌳 Утеча від гравця ✍️ — Утеча від гравця."
```
