---
id: single-use-tool
written: template
kind: new
name_ua: "Одноразовий пристрій у руці"
zone: entities/state
games: 8
coin: tin
coin_seen: {"tin": 3}
---
# Одноразовий пристрій у руці

## Суть
Одноразовий пристрій у руці. Один описаний варіант — «меч зникає після одного бою». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що змінюється після підбирання предмета | меч зникає після одного бою · інвертор зникає після використання · Одноразовий пристрій у руці | `maze-arcade/maziacs` · `thinky/strata-gems-2` · `grid-platformer/lode-runner-the-legend-returns` |

Для чернетки можна взяти вісь «що змінюється після підбирання предмета».

## Приклади
1. **Maziacs** (`maze-arcade/maziacs`) — Меч — дає перемогу в бою з маціаком, після бою зникає. [Джерело](<https://en.wikipedia.org/wiki/Maziacs>)
2. **Strata-Gems 2** (`thinky/strata-gems-2`) — Інвертор зникає після використання. [Джерело](<https://ilsilvano.itch.io/strata-gems-2>)
3. **Lode Runner: The Legend Returns** (`grid-platformer/lode-runner-the-legend-returns`) — Одноразовий пристрій у руці. [Джерело](<https://en.wikipedia.org/wiki/Lode_Runner:_The_Legend_Returns>)
4. **Feed the Scorchpot** (`board-digital/feed-the-scorchpot`) — Інструмент — підвищує рівень рецепта, дає двічі вжити рецепт тощо. [Джерело](<https://store.steampowered.com/app/3966510/Feed_the_Scorchpot/>)
5. **Triga** · **Для першого прототипу** (`thinky/triga`) — Лоток інструментів, що лишились, поруч із полем. [Джерело](<https://store.steampowered.com/app/1890550/Triga/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`tool-allotment` — Бюджет інструментів на рівень.

## Непевне
—

## Чернетка картки
```yaml
- single-use-tool: "🌳 Одноразовий пристрій у руці ✍️ — Одноразовий пристрій у руці."
```
