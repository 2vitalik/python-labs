---
id: fall-height-death
written: template
kind: new
name_ua: "Смерть від висоти падіння"
zone: entities/death
games: 6
coin: wood
coin_seen: {"wood": 1}
---
# Смерть від висоти падіння

## Суть
Смерть від висоти падіння. Один описаний варіант — «поріг для яйця, лінія на екрані». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що потрібно для переходу на іншу висоту | поріг висоти · Смерть від висоти падіння · Висота щойно завершеного падіння порівняно з N | `dig-gravity/lemmings` · `thinky/leap-year` · `grid-platformer/mousecraft` |

Для чернетки можна взяти вісь «що потрібно для переходу на іншу висоту».

## Приклади
1. **Lemmings** (`dig-gravity/lemmings`) — Поріг висоти. [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
2. **Leap Year** (`thinky/leap-year`) — Смерть від висоти падіння: пам'ятати висоту піку, рахувати різницю при приземленні. [Джерело](<https://en.wikipedia.org/wiki/Leap_Year_(video_game)>)
3. **MouseCraft** (`grid-platformer/mousecraft`) — Висота щойно завершеного падіння порівняно з N. [Джерело](<https://store.steampowered.com/app/252750/MouseCraft/>)
4. **Doki Doki Penguin Land (ドキドキペンギンランド)** (`dig-gravity/doki-doki-penguin-land`) — «Лінія падіння»: на екрані показано межу на три поверхи нижче яйця — далі воно не переживе падіння (SMS: «більше 3 блоків»). [Джерело](<https://en.wikipedia.org/wiki/Doki_Doki_Penguin_Land>)
5. **Lemmings 2: The Tribes** · **Для першого прототипу** (`dig-gravity/lemmings-2-the-tribes`) — Приземлення після падіння (тут з двома порогами); повтор з Lemmings, Troddlers, Leap Year. [Джерело](<https://en.wikipedia.org/wiki/Lemmings_2:_The_Tribes>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`fall-height-kill` — Ворог гине від падіння на ≥ N поверхів.

## Непевне
—

## Чернетка картки
```yaml
- fall-height-death: "☘️ Смерть від висоти падіння ✍️ — Тут два пороги: stun / splat."
```
