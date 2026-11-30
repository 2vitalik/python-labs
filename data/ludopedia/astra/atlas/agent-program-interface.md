---
id: agent-program-interface
written: template
kind: new
name_ua: "Гравець — функція percept → action"
zone: game-logic/program
games: 6
coin: bronze
coin_seen: {"bronze": 1}
---
# Гравець — функція percept → action

## Суть
Гравець — функція percept → action. Один описаний варіант — «з minigrid / wumpus-world». Запиши найменший приклад програми та її очікуваний результат. Після одного кроку має бути видно, яка команда або яке значення змінилися.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан і яку дію передають через інтерфейс | Гравець — функція percept → action · з minigrid / wumpus-world · з wumpus-world, підтвердження | `program-robots/wumpus-world` · `program-robots/pacman-capture-the-flag` · `program-robots/gymnasium-toy-text` |

Для чернетки можна взяти вісь «який стан і яку дію передають через інтерфейс».

## Приклади
1. **Wumpus world («Світ Вампуса»)** (`program-robots/wumpus-world`) — Тут «гравець» — програма-агент: функція percept → action, а розумна гра — це виведення з бази знань («у (1,2) вітер ⇒ яма в (1,3) або (2,2)»). [Джерело](<https://en.wikipedia.org/wiki/Wumpus_world>)
2. **Pac-Man Capture the Flag (UC Berkeley CS188)** (`program-robots/pacman-capture-the-flag`) — З minigrid / wumpus-world. [Джерело](<https://github.com/aig-upf/pacman-contest>)
3. **Gymnasium Toy Text: FrozenLake, Taxi, CliffWalking** (`program-robots/gymnasium-toy-text`) — З wumpus-world, підтвердження. [Джерело](<https://gymnasium.farama.org/environments/toy_text/frozen_lake/>)
4. **GVGAI (General Video Game AI)** (`program-robots/gvgai`) — Агент (Agent.java) — обирає одну дію з getAvailableActions() на тік. [Джерело](<https://github.com/GAIGResearch/GVGAI>)
5. **MiniGrid (з BabyAI)** · **Для першого прототипу** (`program-robots/minigrid`) — Режим rgb_array — кадр для запису; agent_pov=True — рендер лише того, що бачить агент. [Джерело](<https://minigrid.farama.org/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`fsm-program` — Програма гравця — не список команд, а таблиця станів: «у стані A, якщо попереду стіна, — поворот і стан B» (Kara).

## Непевне
—

## Чернетка картки
```yaml
- agent-program-interface: "🥉 Гравець — функція percept → action ✍️ — Гравець — функція percept → action."
```
