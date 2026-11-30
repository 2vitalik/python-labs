---
id: fill-all-cells
written: template
kind: new
name_ua: "Покрити все поле"
zone: game-logic/win
games: 8
coin: wood
coin_seen: {"wood": 4}
---
# Покрити все поле

## Суть
Покрити все поле. Один описаний варіант — «зайняти кожну клітину рівно раз». Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що повинно зникнути або заповнити поле | зайняти кожну клітину рівно раз · Перемога: одна петля (Loop Special · Покрити всі клітини шляхами | `connect-rotate/the-machines-garden` · `pencil-logic/pipelink` · `connect-rotate/crossing-chains` |

Для чернетки можна взяти вісь «що повинно зникнути або заповнити поле».

## Приклади
1. **The Machine's Garden** (`connect-rotate/the-machines-garden`) — Вільна клітина — має бути зайнята рівно раз. [Джерело](<https://store.steampowered.com/app/1317310/The_Machines_Garden/>)
2. **Pipelink** (`pencil-logic/pipelink`) — Перемога: одна петля (Loop Special — кілька петель за числами) через усі клітинки, з усіма даними трубами, з перетинами лише прямо. Поразки й рахунку нема. [Джерело](<https://www.janko.at/Raetsel/Pipelink/index.htm>)
3. **Crossing Chains** (`connect-rotate/crossing-chains`) — Покрити всі клітини шляхами. [Джерело](<https://store.steampowered.com/app/3565250/Crossing_Chains/>)
4. **Blobun** (`connect-rotate/blobun`) — Покрити всі клітини. [Джерело](<https://store.steampowered.com/app/3284270/Blobun/>)
5. **LYNE** · **Для першого прототипу** (`connect-rotate/lyne`) — Покрити все поле. [Джерело](<https://store.steampowered.com/app/266010/LYNE/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 4. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`collect-all` — Зібрано все, що лежало на рівні — точки в Pac-Man, золото в Lode Runner, призи, — і далі перемога, наступний рівень або відчиняється вихід (тоді сам вихід — «Дійти до фінішу»).

## Непевне
—

## Чернетка картки
```yaml
- fill-all-cells: "☘️ Покрити все поле ✍️ — Покрити все поле."
```
