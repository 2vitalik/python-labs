---
id: summon-creature
written: template
kind: new
name_ua: "Виклик сутності закляттям"
zone: entities/spawn
games: 16
coin: tin
coin_seen: {"tin": 3}
---
# Виклик сутності закляттям

## Суть
Виклик сутності закляттям. Один описаний варіант — «Призвана істота з автоматичною поведінкою». Визнач момент появи й дозволені позиції нової сутності. Оброби випадок, коли всі відповідні клітини вже зайняті.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що виникає після події і де саме | Призвана істота з автоматичною поведінкою · Виклик героя з резерву за валюту; +effect:recall — відкликання з поверненням частини ціни · Виклик істоти поруч із лідером | `tactics/gloomhaven` · `tower-lanes/defenders-quest` · `tactics/chaos-battle-of-wizards` |

Для чернетки можна взяти вісь «що виникає після події і де саме».

## Приклади
1. **Gloomhaven** (`tactics/gloomhaven`) — Призвана істота з автоматичною поведінкою. [Джерело](<https://www.orderofgamers.com/downloads/Gloomhaven_v1.1.pdf>)
2. **Defender's Quest: Valley of the Forgotten** (`tower-lanes/defenders-quest`) — Виклик героя з резерву за валюту; +effect:recall — відкликання з поверненням частини ціни. [Джерело](<https://store.steampowered.com/app/218410/Defenders_Quest_Valley_of_the_Forgotten_DX_edition/>)
3. **Chaos: The Battle of Wizards (+ Chaos Reborn)** (`tactics/chaos-battle-of-wizards`) — До восьми чарівників на одному полі: кожен хід маг обирає одне закляття з випадкового набору — найчастіше виклик істоти поруч із собою — і воно спрацьовує з певним шансом. [Джерело](<https://en.wikipedia.org/wiki/Chaos:_The_Battle_of_Wizards>)
4. **Archon: The Light and the Dark** (`tactics/archon`) — Виклик сутності закляттям. [Джерело](<https://en.wikipedia.org/wiki/Archon:_The_Light_and_the_Dark>)
5. **Dreamblade** · **Для першого прототипу** (`tactics/dreamblade`) — Клітина ряду призову — призов, якщо в стовпчику є твоя мініатюра й у клітині не було твоїх істот на початку фази. [Джерело](<https://en.wikipedia.org/wiki/Dreamblade>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`summon-adjacent` — Виклик карти на клітину поруч зі своїми.

## Непевне
—

## Чернетка картки
```yaml
- summon-creature: "🌳 Виклик сутності закляттям ✍️ — Виклик сутності закляттям."
```
