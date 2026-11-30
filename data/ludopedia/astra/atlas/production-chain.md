---
id: production-chain
written: template
kind: new
name_ua: "Будівля перетворює входи на вихід"
zone: game-logic/economy
games: 6
coin: tin
coin_seen: {"tin": 1, "bronze": 1, "silver": 1}
---
# Будівля перетворює входи на вихід

## Суть
Будівля перетворює входи на вихід. Один описаний варіант — «Ланцюжок виробництва: вузол працює, коли зʼєднані всі входи». Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які складники потрібні для результату | Ланцюжок виробництва: вузол працює, коли зʼєднані всі входи · Зерно → хліб → шахта → залізо → інструменти · Будівля перетворює входи на вихід | `connect-rotate/station-to-station` · `program-robots/kingdom-py` · `build-sim/settlers-2` |

Для чернетки можна взяти вісь «які складники потрібні для результату».

## Приклади
1. **Station to Station** (`connect-rotate/station-to-station`) — Ланцюжок виробництва: вузол працює, коли зʼєднані всі входи. [Джерело](<https://store.steampowered.com/app/2272400/Station_to_Station/>)
2. **Kingdom.py** (`program-robots/kingdom-py`) — Зерно → хліб → шахта → залізо → інструменти. [Джерело](<https://store.steampowered.com/app/5430920/Kingdompy/>)
3. **The Settlers II (Die Siedler II)** (`build-sim/settlers-2`) — Будівля перетворює входи на вихід. [Джерело](<https://en.wikipedia.org/wiki/The_Settlers_II>)
4. **Offworld Trading Company** (`build-sim/offworld-trading-company`) — Ланцюги переробки (13 ресурсів, входи → вихід, енергія без складу). [Джерело](<https://en.wikipedia.org/wiki/Offworld_Trading_Company>)
5. **SteamWorld Build** · **Для першого прототипу** (`build-sim/steamworld-build`) — Виробництво (Forester, Lumbermill, Cactus Farm + поля, Charcoal Kiln, Toolmaker…) — перетворює ресурси (колоди → дошки); без дороги не працює. [Джерело](<https://en.wikipedia.org/wiki/SteamWorld_Build>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1 · 🥈 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які складники потрібні для результату».

## Сусіди
`worker-assignment` — Призначення людей у будівлі.

## Непевне
—

## Чернетка картки
```yaml
- production-chain: "🌳 Будівля перетворює входи на вихід ✍️ — Будівля перетворює входи на вихід."
```
