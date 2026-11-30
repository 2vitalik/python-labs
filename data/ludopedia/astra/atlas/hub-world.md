---
id: hub-world
written: template
kind: new
name_ua: "Хаб із постійним станом"
zone: levels/progression
games: 12
coin: tin
coin_seen: {"tin": 1}
---
# Хаб із постійним станом

## Суть
Хаб із постійним станом. Збережи умову переходу та дані, що переходять у наступний етап. Перевір стан на останньому ході одного етапу й першому ході наступного.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що відкриває або блокує доступ до частини світу | Хаб із постійним станом · Branching-campaign + hub-world: хаб із кількох лотків і спільним запасом, гілки, повернення на хаб · ходячий хаб | `thinky/starseed-pilgrim` · `pencil-logic/cert` · `push-slide/remote-planets` |

Для чернетки можна взяти вісь «що відкриває або блокує доступ до частини світу».

## Приклади
1. **Starseed Pilgrim** (`thinky/starseed-pilgrim`) — Хаб з постійним станом між забігами. [Джерело](<https://en.wikipedia.org/wiki/Starseed_Pilgrim>)
2. **CERT** (`pencil-logic/cert`) — Branching-campaign + hub-world: хаб із кількох лотків і спільним запасом, гілки, повернення на хаб. [Джерело](<https://tjm35.itch.io/cert>)
3. **Remote Planets** (`push-slide/remote-planets`) — Ходячий хаб. [Джерело](<https://store.steampowered.com/app/2197020/>)
4. **Star Stuff** (`program-robots/star-stuff`) — Хаб фабрики з входами в кімнати («рівні мають входи», патчі про The Core і Goo Dam); credits-window — титри. [Джерело](<https://store.steampowered.com/app/1955110/Star_Stuff/>)
5. **Hiding Spot** · **Для першого прототипу** (`push-slide/hiding-spot`) — Хаб як прохідна кімната/коридор з дверима-рівнями замість меню. [Джерело](<https://store.steampowered.com/app/950140/Hiding_Spot/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`world-map` — Рівні складаються в граф (світи, гілки): пройдений відкриває сусідні, порядок можна обирати.

## Непевне
—

## Чернетка картки
```yaml
- hub-world: "🌳 Хаб із постійним станом ✍️ — Хаб із постійним станом."
```
