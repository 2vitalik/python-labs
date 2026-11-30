---
id: bomb-fuse
written: template
kind: catalog
name_ua: "Бомба із запалом"
zone: entities/combat
games: 28
coin: bronze
coin_seen: {"tin": 1, "bronze": 1}
---
# Бомба із запалом

## Суть
Ввід кладе бомбу на клітину під гравцем, і за N тіків вона вибухає (сам вибух — «Вибух заданої форми»). Одночасно на полі не більше бомб, ніж дозволяє ліміт: запал — параметр «Тривалість» бомби, ліміт — «Патрони» гравця; бомба, взята з інвентаря, — теж ця картка, а не «Застосування предмета».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Скільки часу минає до спрацьовування | Бомба із запалом · Bakuhatsu-kun (випадковий запал) · динаміт/бомби | `maze-arcade/bomberman` · `dig-gravity/gussun-oyoyo` · `connect-rotate/oxyd` |

У каталозі слотів немає. Для обговорення можна взяти вісь «скільки часу минає до спрацьовування».

## Приклади
1. **Bomberman** (`maze-arcade/bomberman`) — Бомба — непрохідна (без Bomb Pass); за запалом → вибух. [Джерело](<https://en.wikipedia.org/wiki/Super_Bomberman>)
2. **Gussun Oyoyo (ぐっすんおよよ)** (`dig-gravity/gussun-oyoyo`) — Bakuhatsu-kun (випадковий запал). [Джерело](<https://ja.wikipedia.org/wiki/ぐっすんおよよ>)
3. **Oxyd (+ Enigma)** (`connect-rotate/oxyd`) — Динаміт — кинутий горить і вибухає; руйнує деякі камені, підпалює бомби. [Джерело](<https://en.wikipedia.org/wiki/Oxyd>)
4. **Beyond Words** (`word-number/beyond-words`) — Стікер Bomb. [Джерело](<https://store.steampowered.com/app/3823370/Beyond_Words/>)
5. **RoboSport** · **Для першого прототипу** (`tactics/robosport`) — Time Bomb — ставиться за 60 тіків; вибух радіусом 4. [Джерело](<https://en.wikipedia.org/wiki/RoboSport>)

## Ціна
Каталог — 🥉. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка.

## Сусіди
`blast-wave` — Вибух накриває клітини хрестом, квадратом чи радіусом, гасне на непробивному й лишає продукт (вогонь, алмази, порожнечу).

## Непевне
—
