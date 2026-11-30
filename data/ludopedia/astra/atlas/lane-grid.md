---
id: lane-grid
written: template
kind: new
name_ua: "Поділ поля на смуги руху"
zone: field/grid
games: 36
coin: bronze
coin_seen: {"bronze": 1}
---
# Поділ поля на смуги руху

## Суть
Познач смугу кожної клітини. Під час руху або вибору цілі перевіряй, чи дозволяє правило перейти в іншу смугу або діяти через межу.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дії залежать від смуги | Смугове поле · Ворожа атака (сірий Striker, череп) — їде ліворуч · Варіанти: Character Teams, Tag Teams, Arenas, мультиплеєр 3–4 (WoI | `tower-lanes/plants-vs-zombies` · `falling-match/dungeon-hearts` · `tactics/battlecon` |

Для чернетки можна взяти вісь «які дії залежать від смуги».

## Приклади
1. **Plants vs. Zombies (Рослини проти зомбі)** (`tower-lanes/plants-vs-zombies`) — Смугове поле. [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_(video_game)>)
2. **Dungeon Hearts** (`falling-match/dungeon-hearts`) — Ворожа атака (сірий Striker, череп) — їде ліворуч; доїхала до краю → шкода герою цієї смуги; знищується Striker-ом у тому ж рядку/стовпці. [Джерело](<https://store.steampowered.com/app/229520/Dungeon_Hearts/>)
3. **BattleCON** (`tactics/battlecon`) — Варіанти: Character Teams, Tag Teams, Arenas, мультиплеєр 3–4 (WoI — дві смуги, v4 — 9 клітин, спільний пул Force), Tournament Mode, EX Duel (30 життя), Almighty Duel (40), боси 2v1 / 3v1 (Super/Ultra). [Джерело](<https://rulespal.com/battlecon-war-of-indines/rulebook>)
4. **Marvel Snap** (`tower-lanes/marvel-snap`) — Два гравці з колодами по 12 карт за 6 ходів викладають карти на три локації; у кожної локації є власне правило-модифікатор. [Джерело](<https://en.wikipedia.org/wiki/Marvel_Snap>)
5. **Plants vs. Zombies Heroes** · **Для першого прототипу** (`tower-lanes/plants-vs-zombies-heroes`) — Бій зліва направо, зомбі першим у смузі; удар у порожню смугу — по героєві. [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_Heroes>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`grid-hex` — Клітини-шестикутники: у кожної 6 сусідів на однаковій відстані, діагоналей нема.

## Непевне
—

## Чернетка картки
```yaml
- lane-grid: "🥉 Поділ поля на смуги руху ✍️ — Познач смугу кожної клітини."
```
