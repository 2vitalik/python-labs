---
id: freeze-all-enemies
written: template
kind: new
name_ua: "Заморозка всіх ворогів предметом"
zone: entities/state
games: 5
coin: tin
coin_seen: {"tin": 1}
---
# Заморозка всіх ворогів предметом

## Суть
Заморозка всіх ворогів предметом. Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| На які сутності діє модифікатор | Заморозка всіх ворогів предметом · заморозка ворогів · годинник | `maze-arcade/qbert` · `push-slide/tomb-of-the-mask` · `dig-gravity/dig-dug-digging-strike` |

Для чернетки можна взяти вісь «на які сутності діє модифікатор».

## Приклади
1. **Q*bert** (`maze-arcade/qbert`) — Заморозка всіх ворогів предметом. [Джерело](<https://en.wikipedia.org/wiki/Q*bert>)
2. **Tomb of the Mask** (`push-slide/tomb-of-the-mask`) — Power-up-и з тривалістю (магніт — притягання в радіусі, заморозка — пауза ворогів) — кожен. [Джерело](<https://en.wikipedia.org/wiki/Tomb_of_the_Mask>)
3. **Dig Dug: Digging Strike** (`dig-gravity/dig-dug-digging-strike`) — Годинник. [Джерело](<https://en.wikipedia.org/wiki/Dig_Dug:_Digging_Strike>)
4. **Kitten Kaboodle (Nyan Nyan Panic)** (`push-slide/kitten-kaboodle`) — Переможені вороги іноді лишають ключ; чотири ключі відчиняють двері, і вхід у них (або руйнування всіх блоків) завершує етап. [Джерело](<https://en.wikipedia.org/wiki/Kitten_Kaboodle>)
5. **Hopping Mappy** · **Для першого прототипу** (`maze-arcade/hopping-mappy`) — ?BOX з 8 ефектами (заморозка, слот, невразливість, сповільнення, пусто) — як таблиця предметів. [Джерело](<https://en.wikipedia.org/wiki/Hopping_Mappy>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`destroy-all-enemies` — Коли не лишилось жодного ворога — ні на полі, ні серед тих, що мали ще зʼявитись (усі 20 танків етапу в Battle City), — рівень пройдено або відчиняється вихід (Bomberman.

## Непевне
—

## Чернетка картки
```yaml
- freeze-all-enemies: "🌳 Заморозка всіх ворогів предметом ✍️ — Заморозка всіх ворогів предметом."
```
