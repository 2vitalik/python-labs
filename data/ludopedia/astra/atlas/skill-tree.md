---
id: skill-tree
written: template
kind: new
name_ua: "Дерево вмінь за валюту"
zone: game-logic/economy
games: 6
coin: tin
coin_seen: {"tin": 3}
---
# Дерево вмінь за валюту

## Суть
Дерево вмінь за валюту. Один описаний варіант — «Дерево навичок з передумовами». Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які властивості дає розвиток персонажа | Дерево навичок з передумовами · Дерево навичок за валюту · Дерево вмінь за валюту | `roguelike/etrian-odyssey` · `dig-gravity/sandustry` · `thinky/islands-of-insight` |

Для чернетки можна взяти вісь «які властивості дає розвиток персонажа».

## Приклади
1. **Etrian Odyssey** (`roguelike/etrian-odyssey`) — Дерево навичок з передумовами й очками за рівень. [Джерело](<https://en.wikipedia.org/wiki/Etrian_Odyssey_(video_game)>)
2. **Sandustry** (`dig-gravity/sandustry`) — Дерево навичок/технологій з гілками й цінами. [Джерело](<https://store.steampowered.com/app/2764460/Sandustry/>)
3. **Islands of Insight** (`thinky/islands-of-insight`) — Дерево вмінь за валюту. [Джерело](<https://freethoughtblogs.com/atrivialknot/2024/03/18/islands-of-insight-teaches-logic-puzzles>)
4. **Death Howl** (`tactics/death-howl`) — Дерево навичок за валюту. [Джерело](<https://www.screenhype.co.uk/how-to-play-death-howl-a-beginners-guide/>)
5. **Persona 5 Tactica** · **Для першого прототипу** (`tactics/persona-5-tactica`) — Custom-window дерево навичок (+window:skill-tree): вузли за GP; ультимативна навичка — після всіх заклять двох рядів вище. [Джерело](<https://samurai-gamers.com/persona-5-tactica/p5t-battle-system-guide/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`tech-tree` — Дерево досліджень.

## Непевне
—

## Чернетка картки
```yaml
- skill-tree: "🌳 Дерево вмінь за валюту ✍️ — Дерево вмінь за валюту."
```
