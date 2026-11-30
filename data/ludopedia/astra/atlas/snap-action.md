---
id: snap-action
written: template
kind: new
name_ua: "Дія без руху"
zone: interface/input
games: 5
coin: wood
coin_seen: {"wood": 1}
---
# Дія без руху

## Суть
Дія без руху. Перетвори дію гравця на команду з потрібними параметрами. Перевір результат на конкретній позиції, зокрема біля краю поля.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яким жестом чи командою змінюють клітину | Дія без руху · Команда дії разом із напрямком дозволяє копнути землю або зсунути Glook у сусідній клітині,… · RockRush Ctrl+стрілка | `dig-gravity/boulder-dash` · `dig-gravity/bone-cruncher` · `dig-gravity/boulder-dash-dos-clones` |

Для чернетки можна взяти вісь «яким жестом чи командою змінюють клітину».

## Приклади
1. **Boulder Dash** (`dig-gravity/boulder-dash`) — Fire + напрямок: дія на сусідній клітині без руху («snap»: підхопити алмаз, прибрати землю), щоб не підставитись під камінь. [Джерело](<https://en.wikipedia.org/wiki/Boulder_Dash_(video_game)>)
2. **Bone Cruncher** (`dig-gravity/bone-cruncher`) — Команда дії разом із напрямком дозволяє копнути землю або зсунути Glook у сусідній клітині, залишаючись на місці. [Джерело](<https://en.wikipedia.org/wiki/Bone_Cruncher>)
3. **Boulder Dash — DOS-клони (bd-fans)** (`dig-gravity/boulder-dash-dos-clones`) — RockRush: Ctrl + стрілка — копати / брати алмаз у напрямку без руху (snap, як fire+напрямок у C64-оригіналі). [Джерело](<https://www.artsoft.org/rocksndiamonds/levels/martijnmooij/2010-03-16/www.bd-fans.com/FreewareMSDOS.html>)
4. **Rocks'n'Diamonds** (`dig-gravity/rocks-n-diamonds`) — Пісок / трава / база (SP) / fake grass — гравець проходить → порожньо; snap — прибрати без руху. [Джерело](<https://www.artsoft.org/rocksndiamonds/manual/reference.html>)
5. **Supaplex** · **Для першого прототипу** (`dig-gravity/supaplex`) — Стрілки — рух; пробіл + стрілка — snap (дія без руху); утримати пробіл — покласти червону дискету. [Джерело](<https://elmerproductions.com/sp/cast.html>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`swipe-gestures` — Хід жестом: тягнеш у бік — гра визначає напрям за порогом.

## Непевне
—

## Чернетка картки
```yaml
- snap-action: "☘️ Дія без руху ✍️ — Дія без руху."
```
