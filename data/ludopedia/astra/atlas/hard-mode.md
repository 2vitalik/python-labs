---
id: hard-mode
written: template
kind: new
name_ua: "Hard mode: спроба мусить враховувати підказки"
zone: game-logic/difficulty
games: 7
coin: tin
coin_seen: {"tin": 1}
---
# Hard mode: спроба мусить враховувати підказки

## Суть
Hard mode: спроба мусить враховувати підказки. Один описаний варіант — «важчі рівні-гілки в кожній зоні». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку умову або правило змінює режим | Hard mode: спроба мусить враховувати підказки · важчі рівні-гілки в кожній зоні · NC-17-версії рівнів | `word-number/wordle` · `push-slide/room-to-grow` · `push-slide/slayaway-camp` |

Для чернетки можна взяти вісь «яку умову або правило змінює режим».

## Приклади
1. **Wordle** (`word-number/wordle`) — Hard mode: кожна наступна спроба мусить містити всі відкриті підказки — green-літери на тих самих позиціях, yellow-літери будь-де в слові. Сірі літери повторно вживати дозволено (обмеження лише позитивне). [Джерело](<https://en.wikipedia.org/wiki/Wordle>)
2. **Room to Grow** (`push-slide/room-to-grow`) — World-map з трьома світами й важчими «вторинними» рівнями в кожній зоні (Cubed3) — +hard-mode. [Джерело](<https://store.steampowered.com/app/1471960/>)
3. **Slayaway Camp** (`push-slide/slayaway-camp`) — Level-select: полиця з 10 відеокасетами (плюс deleted scenes), всередині — список рівнів зі статусом; NC-17-версії відкриваються після проходження (Steam). [Джерело](<https://www.imore.com/slayaway-camp-game-guide>)
4. **Absurdle** (`word-number/absurdle`) — Опційне посилення правил спроби. [Джерело](<https://en.wikipedia.org/wiki/Absurdle>)
5. **Crosswordle** · **Для першого прототипу** (`word-number/crosswordle`) — Спроба не суперечить попереднім відгукам (hard mode Wordle, Crosswordle). [Джерело](<https://nerdschalk.com/how-to-play-crosswordle-rules-and-gameplay-explained/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`sandbox-mode` — Пісочниця для вільних експериментів.

## Непевне
—

## Чернетка картки
```yaml
- hard-mode: "🌳 Hard mode: спроба мусить враховувати підказки ✍️ — Hard mode: спроба мусить враховувати підказки."
```
