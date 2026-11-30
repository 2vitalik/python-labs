---
id: dig-hole
written: template
kind: catalog
name_ua: "Копання ями збоку-знизу"
zone: entities/interact
games: 13
coin: tin
coin_seen: {"bronze": 2}
---
# Копання ями збоку-знизу

## Суть
Ввід риє яму в цеглі збоку-знизу від аватара: клітина на час стає порожньою, і ворог у неї провалюється (Lode Runner). Як яма заростає — «Яма заростає і ловить».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан має клітина після взаємодії | шахтар по діагоналі · Копання ями вбік-вниз · копання перед собою | `dig-gravity/lemmings` · `grid-platformer/lode-runner` · `maze-arcade/heiankyo-alien` |

У каталозі слотів немає. Для обговорення можна взяти вісь «який стан має клітина після взаємодії».

## Приклади
1. **Lemmings** (`dig-gravity/lemmings`) — Шахтар по діагоналі. [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
2. **Lode Runner** (`grid-platformer/lode-runner`) — Копання вбік-вниз + таймер заростання з перевіркою «хто всередині» — тимчасова зміна клітини з наслідком. [Джерело](<https://en.wikipedia.org/wiki/Lode_Runner>)
3. **Heiankyo Alien (Digger)** (`maze-arcade/heiankyo-alien`) — Копання перед собою. [Джерело](<https://en.wikipedia.org/wiki/Heiankyo_Alien>)
4. **Kiko's Apple Adventure** (`push-slide/kikos-apple-adventure`) — Бабаки. [Джерело](<https://store.steampowered.com/app/2916300/Kikos_Apple_Adventure/>)
5. **Mole Mania** · **Для першого прототипу** (`dig-gravity/mole-mania`) — Засипати яму бочкою/капустою: обʼєкт зникає, клітина змінює тип. [Джерело](<https://en.wikipedia.org/wiki/Mole_Mania>)

## Ціна
Каталог — 🌳. У файлах ігор — 🥉 2. У знайдених окремих оцінках цієї монетки немає.

## Сусіди
`hole-refill` — Викопана яма за N тіків заростає назад цеглою.

## Непевне
—
