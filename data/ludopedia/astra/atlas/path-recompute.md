---
id: path-recompute
written: template
kind: new
name_ua: "Перерахунок шляху після зміни поля"
zone: entities/move
games: 7
coin: silver
coin_seen: {"silver": 1}
---
# Перерахунок шляху після зміни поля

## Суть
Перерахунок шляху після зміни поля. Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Коли шукають або перераховують шлях | Перерахунок шляху після зміни поля · Effect recompute_path для наземних · Effect recompute_path для всіх наземних | `tower-lanes/fieldrunners` · `tower-lanes/defense-grid` · `tower-lanes/desktop-tower-defense` |

Для чернетки можна взяти вісь «коли шукають або перераховують шлях».

## Приклади
1. **Fieldrunners** (`tower-lanes/fieldrunners`) — Перерахунок шляху BFS на сітці після кожної вежі для кожного ворога з його клітини (класичний алгоритм у живій грі). [Джерело](<https://en.wikipedia.org/wiki/Fieldrunners>)
2. **Defense Grid: The Awakening** (`tower-lanes/defense-grid`) — Effect recompute_path для наземних. [Джерело](<https://en.wikipedia.org/wiki/Defense_Grid:_The_Awakening>)
3. **Desktop Tower Defense** (`tower-lanes/desktop-tower-defense`) — Effect recompute_path для всіх наземних. [Джерело](<https://en.wikipedia.org/wiki/Desktop_Tower_Defense>)
4. **Emberward** (`tower-lanes/emberward`) — Після кожного блоку видно новий шлях монстрів (path-preview). [Джерело](<https://store.steampowered.com/app/2459550/Emberward/>)
5. **Grid Forge TD** · **Для першого прототипу** (`tower-lanes/grid-forge-td`) — Перерахунок шляху з «інерцією»: ворог іде ще кілька клітин старим шляхом. [Джерело](<https://yarrichar.itch.io/grid-forge-td>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`chase-bfs` — Сутність іде до цілі найкоротшим шляхом в обхід стін — пошуком у ширину (BFS), A* чи Дейкстрою: ворог женеться за гравцем, аватар іде до клікнутої клітини.

## Непевне
—

## Чернетка картки
```yaml
- path-recompute: "🥈 Перерахунок шляху після зміни поля ✍️ — Перерахунок шляху після зміни поля."
```
