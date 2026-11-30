---
id: split-on-death
written: template
kind: new
name_ua: "Розпад при смерті"
zone: entities/spawn
games: 6
coin: tin
coin_seen: {"wood": 1, "tin": 2}
---
# Розпад при смерті

## Суть
Розпад при смерті. Один описаний варіант — «Знищений ворог розпадається на кількох». Визнач момент появи й дозволені позиції нової сутності. Оброби випадок, коли всі відповідні клітини вже зайняті.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що виникає після події і де саме | Знищений ворог розпадається на кількох · Ворог ділиться на менших при смерті · Прихований таймер: прискорення ворогів і сповільнення гравця замість смерті | `tower-lanes/rift-of-the-necrodancer` · `roguelike/sproggiwood` · `push-slide/mendel-palace` |

Для чернетки можна взяти вісь «що виникає після події і де саме».

## Приклади
1. **Rift of the NecroDancer** (`tower-lanes/rift-of-the-necrodancer`) — Знищений ворог розпадається на кількох. [Джерело](<https://en.wikipedia.org/wiki/Rift_of_the_NecroDancer>)
2. **Sproggiwood** (`roguelike/sproggiwood`) — Ворог ділиться на менших при смерті. [Джерело](<https://steamcommunity.com/sharedfiles/filedetails/?id=2569875660>)
3. **Mendel Palace (Quinty)** (`push-slide/mendel-palace`) — Прихований таймер: прискорення ворогів і сповільнення гравця замість смерті. [Джерело](<https://en.wikipedia.org/wiki/Mendel_Palace>)
4. **Desktop Tower Defense** (`tower-lanes/desktop-tower-defense`) — Розпад при смерті. [Джерело](<https://en.wikipedia.org/wiki/Desktop_Tower_Defense>)
5. **Сучасні mazing-TD (Electromaze, Tower Maze Defense, Thornline TD, Maul Tactics, Back to the Roots 2)** · **Для першого прототипу** (`tower-lanes/mazing-td-modern`) — Knight (Thornline) — при смерті розпадається на жуків. [Джерело](<https://store.steampowered.com/app/5300580/Thornline_TD_Maze_Tower_Defense/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — ☘️ 1 · 🌳 2. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що виникає після події і де саме».

## Сусіди
`drop-on-death` — Знищений ворог лишає по собі предмет — завжди чи з шансом (бонус з «червоного» танка в Battle City, лут у роглайках).

## Непевне
—

## Чернетка картки
```yaml
- split-on-death: "🌳 Розпад при смерті ✍️ — Розпад при смерті."
```
