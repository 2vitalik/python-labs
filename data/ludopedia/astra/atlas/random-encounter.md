---
id: random-encounter
written: template
kind: new
name_ua: "Випадковий бій на кроці"
zone: entities/spawn
games: 10
coin: wood
coin_seen: {"wood": 2}
---
# Випадковий бій на кроці

## Суть
Випадковий бій на кроці. Один описаний варіант — «Бій як випадкова зустріч на кроці». Визнач момент появи й дозволені позиції нової сутності. Оброби випадок, коли всі відповідні клітини вже зайняті.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які умови запускають зустріч або змінюють її частоту | Бій як випадкова зустріч на кроці · Випадковий бій на кроці · Автоатака після руху: зібрати ворогів у зоні дальності й обрати одного випадково | `tower-lanes/mega-man-battle-network` · `roguelike/etrian-odyssey` · `tactics/pit-people` |

Для чернетки можна взяти вісь «які умови запускають зустріч або змінюють її частоту».

## Приклади
1. **Mega Man Battle Network (Rockman.EXE)** (`tower-lanes/mega-man-battle-network`) — Випадкова зустріч → бій. [Джерело](<https://en.wikipedia.org/wiki/Mega_Man_Battle_Network>)
2. **Etrian Odyssey** (`roguelike/etrian-odyssey`) — Випадковий бій на кроці. [Джерело](<https://en.wikipedia.org/wiki/Etrian_Odyssey_(video_game)>)
3. **Pit People** (`tactics/pit-people`) — Автоатака після руху: зібрати ворогів у зоні дальності й обрати одного випадково (in_range + random.choice). [Джерело](<https://worthplaying.com/article/2018/4/11/reviews/108196-pc-review-pit-people/>)
4. **Mega Man Star Force (Ryuusei no Rockman)** (`tower-lanes/mega-man-star-force`) — Бій закінчується з випадковою картою. [Джерело](<https://en.wikipedia.org/wiki/Mega_Man_Star_Force>)
5. **Wizardry: Proving Grounds of the Mad Overlord** · **Для першого прототипу** (`roguelike/wizardry`) — Почалась зустріч (випадкова або фіксована) з групою монстрів. [Джерело](<https://en.wikipedia.org/wiki/Wizardry:_Proving_Grounds_of_the_Mad_Overlord>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`spawn-random-cell` — Одна сутність зʼявляється у випадковій вільній клітині за правилом гри — після кожного ходу (нова плитка в 2048) чи коли попередню зʼїли (їжа в Snake).

## Непевне
—

## Чернетка картки
```yaml
- random-encounter: "☘️ Випадковий бій на кроці ✍️ — Випадковий бій на кроці."
```
