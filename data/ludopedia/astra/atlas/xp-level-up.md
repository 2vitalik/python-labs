---
id: xp-level-up
written: template
kind: new
name_ua: "Підвищення рівня за накопичений досвід"
zone: entities/state
games: 12
coin: bronze
coin_seen: {"bronze": 1}
---
# Підвищення рівня за накопичений досвід

## Суть
Підвищення рівня за накопичений досвід. Один описаний варіант — «Досвід і рівень з лікуванням». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які властивості дає розвиток персонажа | Досвід і рівень з лікуванням · Xp-level — 720 рівнів за досвід; rank-tiers — ladder-ранги · Xp-level: герої отримують досвід за бої, рівні → очки навичок у дерево класу | `hidden-deduction/dragonsweeper` · `maze-arcade/crazy-arcade-bnb` · `tower-lanes/defenders-quest` |

Для чернетки можна взяти вісь «які властивості дає розвиток персонажа».

## Приклади
1. **Dragonsweeper** (`hidden-deduction/dragonsweeper`) — HP-бюджет + XP-рівень із лікуванням — порядок атак як оптимізація. [Джерело](<https://danielben.itch.io/dragonsweeper>)
2. **Crazy Arcade BnB (Bomb and Bubbles)** (`maze-arcade/crazy-arcade-bnb`) — Xp-level — 720 рівнів за досвід; rank-tiers — ladder-ранги. [Джерело](<https://en.wikipedia.org/wiki/Crazy_Arcade>)
3. **Defender's Quest: Valley of the Forgotten** (`tower-lanes/defenders-quest`) — Xp-level: герої отримують досвід за бої, рівні → очки навичок у дерево класу (навіть безіменні найманці). [Джерело](<https://store.steampowered.com/app/218410/Defenders_Quest_Valley_of_the_Forgotten_DX_edition/>)
4. **Fidel Dungeon Rescue** (`roguelike/fidel-dungeon-rescue`) — Це сам ігровий рівень: міст до бонусних режимів, тенісний м'яч, хот-доги вибору пса (з'їсти = обрати Zombie/Robot Dog). [Джерело](<https://store.steampowered.com/app/573170/Fidel_Dungeon_Rescue/>)
5. **Myth Bearer** · **Для першого прототипу** (`roguelike/myth-bearer`) — Розвʼязувач маршруту з рівнями, що лікують, (стан = убиті × рівень × HP). [Джерело](<https://store.steampowered.com/app/1453450/Myth_Bearer/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`unit-xp-skills` — Сутність отримує досвід за дії — перемоги, зібране, пройдене — і на порогах досвіду переходить на новий рівень з новим умінням, а не лише з більшими числами.

## Непевне
—

## Чернетка картки
```yaml
- xp-level-up: "🥉 Підвищення рівня за накопичений досвід ✍️ — Підвищення рівня за накопичений досвід."
```
