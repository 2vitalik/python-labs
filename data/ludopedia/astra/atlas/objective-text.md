---
id: objective-text
written: template
kind: catalog
name_ua: "Поточна ціль словами"
zone: interface/hud
games: 46
coin: wood
coin_seen: {}
---
# Поточна ціль словами

## Суть
Рядок на ігровому екрані каже словами, що зараз треба зробити («Збери 12 алмазів», «Дійди до виходу»), і сам міняється, коли ціль змінилась: за гру щонайменше дві різні цілі. Число «скільки ще лишилось» — «Лічильник цілей», ціль на екрані перед рівнем — «Заставка рівня».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дії або факти лишаються видимими | ), червоні трикутники над неналаштованими машинами (+ui:unconfigured-warning) · ), пояснення функцій предметів у кишенях, мапа ( · постійно оновлюваний список цілей | `build-sim/automachef` · `grid-platformer/monster-max` · `dig-gravity/sandustry` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дії або факти лишаються видимими».

## Приклади
1. **Automachef** (`build-sim/automachef`) — ), червоні трикутники над неналаштованими машинами (+ui:unconfigured-warning). [Джерело](<https://store.steampowered.com/app/984800/Automachef/>)
2. **Monster Max** (`grid-platformer/monster-max`) — Pause-menu: поточна місія (objective-text), пояснення функцій предметів у кишенях, мапа (map-window: де ти й прогрес). [Джерело](<https://en.wikipedia.org/wiki/Monster_Max>)
3. **Sandustry** (`dig-gravity/sandustry`) — Game-screen: піксельний світ, споруди, прибулець; objective-text — постійно оновлюваний список цілей. [Джерело](<https://store.steampowered.com/app/2764460/Sandustry/>)
4. **Bomb Busters** (`hidden-deduction/bomb-busters`) — Mission-briefing (custom-window, цифрова версія): карта місії — склад дротів (зокрема «X із Y»), спорядження, особливі правила. [Джерело](<https://rulespal.com/bomb-busters/rulebook>)
5. **Kotoba no Puzzle: Mojipittan (ことばのパズル もじぴったん)** · **Для першого прототипу** (`word-number/mojipittan`) — Норма етапу — показана внизу екрана; виконання = прохід етапу. [Джерело](<https://en.wikipedia.org/wiki/Kotoba_no_Puzzle:_Mojipittan>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`goal-counter` — Скільки лишилось зібрати, знищити чи знайти: точок, ворогів, мін (міни − прапорці).

## Непевне
—
