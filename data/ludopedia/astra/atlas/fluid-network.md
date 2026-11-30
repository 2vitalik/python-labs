---
id: fluid-network
written: template
kind: new
name_ua: "Мережа труб"
zone: entities/interact
games: 9
coin: silver
coin_seen: {"silver": 2}
---
# Мережа труб

## Суть
Мережа труб. Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як зв’язано джерело й приймач | Мережі струму й води: звʼязність від джерела, ліміт потужності, вимикачі (з +fluid-network) · Мережа енергії як граф: компоненти зʼєднаності, активні/неактивні вузли · рідини | `build-sim/prison-architect-rooms` · `tower-lanes/creeper-world` · `build-sim/mindustry` |

Для чернетки можна взяти вісь «як зв’язано джерело й приймач».

## Приклади
1. **Prison Architect — шар кімнат і зон** (`build-sim/prison-architect-rooms`) — Мережі струму й води: звʼязність від джерела, ліміт потужності, вимикачі (з +fluid-network). [Джерело](<https://store.steampowered.com/app/233450/Prison_Architect/>)
2. **Creeper World** (`tower-lanes/creeper-world`) — Мережа енергії як граф: компоненти зʼєднаності, активні/неактивні вузли. [Джерело](<https://en.wikipedia.org/wiki/Creeper_World>)
3. **Mindustry — клітинна логістика й оборона** (`build-sim/mindustry`) — Рідини. [Джерело](<https://mindustrygame.github.io/wiki/>)
4. **Factory Town** (`build-sim/factory-town`) — Труби: рідина, мана, пара — рідини й кристали мани на відстань, під землею. [Джерело](<https://store.steampowered.com/app/860890/Factory_Town/>)
5. **Space Haven** · **Для першого прототипу** (`build-sim/space-haven`) — Кілька шляхів — розрив одного не гасить мережу. [Джерело](<https://store.steampowered.com/app/979110>)

## Ціна
Запропонована ціна — 🥈. У файлах ігор — 🥈 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`splitter-balance` — Розгалужувач 1:1 з пріоритетом/фільтром.

## Непевне
—

## Чернетка картки
```yaml
- fluid-network: "🥈 Мережа труб ✍️ — Мережа труб."
```
