---
id: day-tick
written: template
kind: new
name_ua: "Денний тік із фазами"
zone: field/time
games: 7
coin: bronze
coin_seen: {"bronze": 1}
---
# Денний тік із фазами

## Суть
Денний тік із фазами. Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Коли гра фіксує наступний стан | Денний тік · Виробничі лінії: щодня кожна лінія дає продукт, нові продукти вимагають перебалансування · Денний тік із фазами | `build-sim/harvest-moon` · `roguelike/requiem-of-reuinis` · `build-sim/stardew-farm` |

Для чернетки можна взяти вісь «коли гра фіксує наступний стан».

## Приклади
1. **Harvest Moon (SNES)** (`build-sim/harvest-moon`) — Час: ігровий годинник дня; день — тік росту; о 17:00 скупник забирає ящик відвантаження. [Джерело](<https://en.wikipedia.org/wiki/Harvest_Moon_(video_game)>)
2. **Requiem of Reuinis (列乌尼斯的挽歌)** (`roguelike/requiem-of-reuinis`) — Виробничі лінії: щодня кожна лінія дає продукт, нові продукти вимагають перебалансування. [Джерело](<https://store.steampowered.com/app/3371260/Requiem_of_Reuinis/>)
3. **Stardew Valley — фермерська сітка** (`build-sim/stardew-farm`) — Денний тік із фазами. [Джерело](<https://stardewvalleywiki.com/Sprinkler>)
4. **Animal Crossing — New Horizons (схрещування квітів)** (`build-sim/acnh-flowers`) — Тік «ранок нового дня» (тут замінено на timer(day)). [Джерело](<https://joeyparrish.github.io/acnh-flowers/>)
5. **Frostpunk** · **Для першого прототипу** (`build-sim/frostpunk`) — Дослідження в майстерні (тепло, видобуток, їжа, Frostland). [Джерело](<https://en.wikipedia.org/wiki/Frostpunk>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`time-wego` — Кожна сторона потай обирає хід, потім усі ходи виконуються разом, і гра розвʼязує зіткнення.

## Непевне
—

## Чернетка картки
```yaml
- day-tick: "🥉 Денний тік із фазами ✍️ — Денний тік із фазами."
```
