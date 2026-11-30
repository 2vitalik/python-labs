---
id: interest-economy
written: template
kind: new
name_ua: "Відсотки на накопичене"
zone: game-logic/economy
games: 7
coin: tin
coin_seen: {"tin": 1}
---
# Відсотки на накопичене

## Суть
Відсотки на накопичене. Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що визначає надходження або витрату ресурсу | Відсотки на накопичене · Дві валюти: золото щохвилі і деревина за боса — вибір «стихія / відсотки / життя» · Відсотки на банк зі ставкою, що росте з банком (дилема «будувати зараз чи копити») | `tower-lanes/teamfight-tactics` · `tower-lanes/flash-element-td` · `tower-lanes/defense-grid` |

Для чернетки можна взяти вісь «що визначає надходження або витрату ресурсу».

## Приклади
1. **Teamfight Tactics (TFT)** (`tower-lanes/teamfight-tactics`) — Економіка: дохід + відсотки з капом + серії (формула, але вчить точкам рішень). [Джерело](<https://en.wikipedia.org/wiki/Teamfight_Tactics>)
2. **Flash Element TD** (`tower-lanes/flash-element-td`) — Дві валюти: золото щохвилі і деревина за боса — вибір «стихія / відсотки / життя». [Джерело](<https://en.wikipedia.org/wiki/Flash_Element_TD>)
3. **Defense Grid: The Awakening** (`tower-lanes/defense-grid`) — Відсотки на банк зі ставкою, що росте з банком (дилема «будувати зараз чи копити»). [Джерело](<https://en.wikipedia.org/wiki/Defense_Grid:_The_Awakening>)
4. **Dota Auto Chess** (`tower-lanes/dota-auto-chess`) — Економіка: відсотки з капом + стріки + бонус за перерваний стрік. [Джерело](<https://en.wikipedia.org/wiki/Dota_Auto_Chess>)
5. **Element TD 2** · **Для першого прототипу** (`tower-lanes/element-td-2`) — Real-time: 55 хвиль, далі нескінченні боси (Doom Lords), що врешті вбивають; відсотки нараховуються кожні 15 с. [Джерело](<https://store.steampowered.com/app/1018830>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`worker-economy` — Робітники генерують другу валюту.

## Непевне
—

## Чернетка картки
```yaml
- interest-economy: "🌳 Відсотки на накопичене ✍️ — Відсотки на накопичене."
```
