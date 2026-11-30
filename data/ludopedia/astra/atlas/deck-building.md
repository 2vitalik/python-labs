---
id: deck-building
written: template
kind: new
name_ua: "Збирання колоди між боями"
zone: entities/state
games: 5
coin: tin
coin_seen: {"tin": 1, "bronze": 1}
---
# Збирання колоди між боями

## Суть
Збирання колоди між боями. Один описаний варіант — «Колода росте картами з вітрини». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Звідки беруть карти для поповнення колоди | До партії маг складає книгу заклять з обмеженням у 120 очок · Колода росте картами з вітрини · Збирання колоди між боями | `tactics/mage-wars` · `tactics/mage-knight` · `tactics/children-of-zodiarcs` |

Для чернетки можна взяти вісь «звідки беруть карти для поповнення колоди».

## Приклади
1. **Mage Wars** (`tactics/mage-wars`) — До партії маг складає книгу заклять з обмеженням у 120 очок. Згодом на раунд він готує два закляття з цієї книги. [Джерело](<https://rulespal.com/mage-wars-arena/rulebook>)
2. **Mage Knight Board Game** (`tactics/mage-knight`) — Прогресія в межах партії: слава → рівні до 10, скіли, Advanced Actions, юніти, артефакти, закляття — колода росте (декбілдинг). [Джерело](<https://www.ultraboardgames.com/mage-knight/game-rules.php>)
3. **Children of Zodiarcs** (`tactics/children-of-zodiarcs`) — Deck-editor — склад колоди героя (без ліміту розміру, обмежені копії кожної карти). [Джерело](<https://store.steampowered.com/app/436290/Children_of_Zodiarcs/>)
4. **Summoner Wars** (`tactics/summoner-wars`) — Побудова колоди з правилами складу. [Джерело](<https://www.ultraboardgames.com/summoner-wars/game-rules.php>)
5. **Warhammer Underworlds** · **Для першого прототипу** (`tactics/warhammer-underworlds`) — Власна колода з пулу карт. [Джерело](<https://rulespal.com/warhammer-underworlds/rulebook>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «звідки беруть карти для поповнення колоди».

## Сусіди
`deck-draw` — Коли правило вимагає добору, перенеси карту з колоди до руки гравця.

## Непевне
—

## Чернетка картки
```yaml
- deck-building: "🌳 Збирання колоди між боями ✍️ — Збирання колоди між боями."
```
