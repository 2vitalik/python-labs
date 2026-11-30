---
id: retaliation
written: template
kind: new
name_ua: "Удар у відповідь на атаку"
zone: entities/combat
games: 26
coin: tin
coin_seen: {"tin": 3}
---
# Удар у відповідь на атаку

## Суть
Після влучання ціль може відповісти нападнику. Перевір, чи вона ще здатна атакувати, і відокрем відповідь від первісного удару, щоб не виник нескінченний обмін.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що запускає удар у відповідь | Юніти рухаються й атакують сусідів, ціль бʼє у відповідь (контратака) · Riposte — контратака у відповідь на кожен удар (Duelist's Advance, Retribution) · Відповідь бʼє всіх сусідів, і ворогів теж | `tactics/duelyst` · `tower-lanes/darkest-dungeon` · `tactics/dog-in-the-machine` |

Для чернетки можна взяти вісь «що запускає удар у відповідь».

## Приклади
1. **Duelyst** (`tactics/duelyst`) — Юніти рухаються й атакують сусідів, ціль бʼє у відповідь (контратака); ключові слова (Provoke, Zeal, Flying, Ranged, Backstab…) змінюють правила руху й атаки. [Джерело](<https://en.wikipedia.org/wiki/Duelyst>)
2. **Darkest Dungeon** (`tower-lanes/darkest-dungeon`) — Riposte — контратака у відповідь на кожен удар (Duelist's Advance, Retribution). [Джерело](<https://en.wikipedia.org/wiki/Darkest_Dungeon>)
3. **Dog in the Machine** (`tactics/dog-in-the-machine`) — Відповідь бʼє всіх сусідів, і ворогів теж. [Джерело](<https://store.steampowered.com/app/4613180/Dog_in_the_Machine/>)
4. **The Battle of Polytopia** (`tactics/polytopia`) — Відповідь вцілілого. [Джерело](<https://en.wikipedia.org/wiki/The_Battle_of_Polytopia>)
5. **Master of Monsters** · **Для першого прототипу** (`tactics/master-of-monsters`) — Атака як серія ударів «сила × кількість», кожен зі своїм шансом за місцевістю. [Джерело](<https://en.wikipedia.org/wiki/Master_of_Monsters>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`melee-vs-ranged` — Сутність бʼє ціль на сусідній клітині й знімає їй HP, а не вбиває з першого дотику: ворог — гравця, зомбі — рослину перед собою (PvZ), гравець — ворога, в якого вперся (роглайки).

## Непевне
—

## Чернетка картки
```yaml
- retaliation: "🌳 Удар у відповідь на атаку ✍️ — Після влучання ціль може відповісти нападнику."
```
