---
id: hit-chance
written: template
kind: new
name_ua: "Перевірка ймовірності влучання"
zone: entities/combat
games: 22
coin: tin
coin_seen: {"tin": 2}
---
# Перевірка ймовірності влучання

## Суть
Перед завданням шкоди обчисли шанс влучання та виконай одну випадкову перевірку. Збережи її результат, щоб анімація й підрахунок шкоди описували ту саму атаку.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що визначає ймовірність влучання | Shot-panel: hit-chance %, крит %, розкладка модифікаторів · Шанс влучання кидком проти точності · Death's Door — стан на 0 HP: штрафи, кожен новий удар — шанс смерті | `tactics/xcom` · `roguelike/doomrl` · `tower-lanes/darkest-dungeon` |

Для чернетки можна взяти вісь «що визначає ймовірність влучання».

## Приклади
1. **XCOM: Enemy Unknown / XCOM 2** (`tactics/xcom`) — Shot-panel: hit-chance %, крит %, розкладка модифікаторів (Aim, дальність, укриття, висота, фланг), прогноз шкоди на полосці HP цілі (damage-forecast). [Джерело](<https://en.wikipedia.org/wiki/XCOM:_Enemy_Unknown>)
2. **DoomRL / DRL → Jupiter Hell** (`roguelike/doomrl`) — Шанс влучання кидком проти точності. [Джерело](<https://en.wikipedia.org/wiki/DoomRL>)
3. **Darkest Dungeon** (`tower-lanes/darkest-dungeon`) — Death's Door — стан на 0 HP: штрафи, кожен новий удар — шанс смерті. [Джерело](<https://en.wikipedia.org/wiki/Darkest_Dungeon>)
4. **The Battle for Wesnoth (Битва за Веснот)** (`tactics/battle-for-wesnoth`) — Шанс влучання від місцевості цілі + раунди ударів + прогноз розподілу HP (Damage Calculations) — точна ймовірність результату бою динамічним програмуванням. [Джерело](<https://en.wikipedia.org/wiki/The_Battle_for_Wesnoth>)
5. **XCOM: Chimera Squad** · **Для першого прототипу** (`tactics/xcom-chimera-squad`) — Панель пострілу: шанс влучання, крит, модифікатори (як у xcom). [Джерело](<https://en.wikipedia.org/wiki/XCOM:_Chimera_Squad>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`deterministic-combat` — Однакові позиції та параметри учасників дають однаковий результат бою.

## Непевне
—

## Чернетка картки
```yaml
- hit-chance: "🌳 Перевірка ймовірності влучання ✍️ — Перед завданням шкоди обчисли шанс влучання та виконай одну випадкову перевірку."
```
