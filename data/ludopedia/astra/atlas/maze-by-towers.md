---
id: maze-by-towers
written: template
kind: new
name_ua: "Лабіринт із веж"
zone: levels/solvability
games: 11
coin: gold
coin_seen: {"gold": 1}
---
# Лабіринт із веж

## Суть
Лабіринт із веж. Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які стани і переходи перевіряє розв’язувач | стіни Labyrinth · Лабіринт з веж + заборона перекриття: BFS від обох входів перед кожною посадкою · Ворожий шлях не заданий: гравець викладає тетроміно, і кожна фігура | `tower-lanes/gemcraft` · `tower-lanes/desktop-tower-defense` · `tower-lanes/grid-forge-td` |

Для чернетки можна взяти вісь «які стани і переходи перевіряє розв’язувач».

## Приклади
1. **GemCraft** (`tower-lanes/gemcraft`) — Стіна — непрохідна; змінює шлях (Labyrinth/CS). [Джерело](<https://store.steampowered.com/app/296490/GemCraft_Chasing_Shadows/>)
2. **Desktop Tower Defense** (`tower-lanes/desktop-tower-defense`) — Лабіринт з веж + заборона перекриття: BFS від обох входів перед кожною посадкою (reachability-check у живому часі для двох пар вхід/вихід). [Джерело](<https://en.wikipedia.org/wiki/Desktop_Tower_Defense>)
3. **Grid Forge TD** (`tower-lanes/grid-forge-td`) — Ворожий шлях не заданий: гравець викладає тетроміно, і кожна фігура — стіна, яку вороги мусять обходити, і водночас фундамент для веж. [Джерело](<https://yarrichar.itch.io/grid-forge-td>)
4. **Fieldrunners** (`tower-lanes/fieldrunners`) — Лабіринт із веж. [Джерело](<https://en.wikipedia.org/wiki/Fieldrunners>)
5. **Circuit Maze** · **Для першого прототипу** (`tower-lanes/circuit-maze`) — Телепорт з поверненням Сигналу назад у лабіринт (шлях = сума сегментів). [Джерело](<https://store.steampowered.com/app/3421850/Circuit_Maze/>)

## Ціна
Запропонована ціна — 🥇. У файлах ігор — 🥇 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`reachability-check` — Гра обходом (flood fill чи BFS) перевіряє, що від старту можна дійти до кожної цілі й виходу, і не пускає рівень, де це не так: у редакторі, при завантаженні чи коли гравець ставить обʼєкт.

## Непевне
—

## Чернетка картки
```yaml
- maze-by-towers: "🥇 Лабіринт із веж ✍️ — Лабіринт із веж."
```
