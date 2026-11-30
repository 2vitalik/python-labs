---
id: season-cycle
written: template
kind: new
name_ua: "Сезони змінюють світ"
zone: levels/progression
games: 6
coin: tin
coin_seen: {"tin": 2}
---
# Сезони змінюють світ

## Суть
Сезони змінюють світ. Один описаний варіант — «Сезони з випадковою тривалістю й попередженням». Збережи умову переходу та дані, що переходять у наступний етап. Перевір стан на останньому ході одного етапу й першому ході наступного.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що зберігається після зміни рівня або сезону | Сезони з випадковою тривалістю й попередженням · Сезони змінюють світ · Real-time; день і ніч, сезони, вітер і погода змінюють банку | `build-sim/timberborn` · `roguelike/cataclysm-dark-days-ahead` · `dig-gravity/grain` |

Для чернетки можна взяти вісь «що зберігається після зміни рівня або сезону».

## Приклади
1. **Timberborn** (`build-sim/timberborn`) — Сезони з випадковою тривалістю й попередженням. [Джерело](<https://en.wikipedia.org/wiki/Timberborn>)
2. **Cataclysm: Dark Days Ahead** (`roguelike/cataclysm-dark-days-ahead`) — Сезони змінюють світ. [Джерело](<https://en.wikipedia.org/wiki/Cataclysm:_Dark_Days_Ahead>)
3. **Grain** (`dig-gravity/grain`) — Real-time; день і ніч, сезони, вітер і погода змінюють банку. [Джерело](<https://frizzle3.itch.io/grain>)
4. **Feed the Scorchpot** (`board-digital/feed-the-scorchpot`) — Календар сезонів року з позначками майбутніх подій і слотів. [Джерело](<https://store.steampowered.com/app/3966510/Feed_the_Scorchpot/>)
5. **Against the Storm** · **Для першого прототипу** (`build-sim/against-the-storm`) — Сезонний цикл з різними правилами в кожному сезоні. [Джерело](<https://store.steampowered.com/app/1336490>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`world-map` — Рівні складаються в граф (світи, гілки): пройдений відкриває сусідні, порядок можна обирати.

## Непевне
—

## Чернетка картки
```yaml
- season-cycle: "🌳 Сезони змінюють світ ✍️ — Сезони змінюють світ."
```
