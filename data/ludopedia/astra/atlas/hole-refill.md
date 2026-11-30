---
id: hole-refill
written: template
kind: catalog
name_ua: "Яма заростає і ловить"
zone: entities/interact
games: 7
coin: tin
coin_seen: {"tin": 2}
---
# Яма заростає і ловить

## Суть
Викопана яма за N тіків заростає назад цеглою; хто в цю мить у ній — гине (Lode Runner). Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Скільки часу минає до спрацьовування | інший варіант: яма зникає, коли ворог вилазить · Яма відновлюється за таймером · Яма заростає за таймером | `maze-arcade/heiankyo-alien` · `grid-platformer/lode-runner-the-legend-returns` · `grid-platformer/lode-runner` |

У каталозі слотів немає. Для обговорення можна взяти вісь «скільки часу минає до спрацьовування».

## Приклади
1. **Heiankyo Alien (Digger)** (`maze-arcade/heiankyo-alien`) — Інший варіант: яма зникає, коли ворог вилазить. [Джерело](<https://en.wikipedia.org/wiki/Heiankyo_Alien>)
2. **Lode Runner: The Legend Returns** (`grid-platformer/lode-runner-the-legend-returns`) — Яма відновлюється через N тіків. [Джерело](<https://en.wikipedia.org/wiki/Lode_Runner:_The_Legend_Returns>)
3. **Lode Runner** (`grid-platformer/lode-runner`) — Яма заростає за таймером. [Джерело](<https://en.wikipedia.org/wiki/Lode_Runner>)
4. **Battle Lode Runner** (`grid-platformer/battle-lode-runner`) — Battle поверх Lode Runner: яма як єдина зброя, заростання вбиває того, хто всередині, (той самий двіжок, n бігунів). [Джерело](<https://en.wikipedia.org/wiki/Battle_Lode_Runner>)
5. **Space Panic** · **Для першого прототипу** (`grid-platformer/space-panic`) — Космонавт — ходить уліво/вправо, лазить драбинами; копає й засипає ями; не стрибає. [Джерело](<https://en.wikipedia.org/wiki/Space_Panic>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`dig-hole` — Ввід риє яму в цеглі збоку-знизу від аватара: клітина на час стає порожньою, і ворог у неї провалюється (Lode Runner).

## Непевне
—
