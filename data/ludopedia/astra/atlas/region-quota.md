---
id: region-quota
written: template
kind: new
name_ua: "Рівно N обʼєктів у кожній зоні"
zone: game-logic/constraints
games: 13
coin: wood
coin_seen: {"wood": 2}
---
# Рівно N обʼєктів у кожній зоні

## Суть
Рівно N обʼєктів у кожній зоні. Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що рахує підказка і в яких клітинах | Квота чорних у кімнаті (+region-quota) · зі Star Battle · Рівно N обʼєктів у кожній зоні | `pencil-logic/heyawake` · `pencil-logic/dosun-fuwari` · `pencil-logic/star-battle` |

Для чернетки можна взяти вісь «що рахує підказка і в яких клітинах».

## Приклади
1. **Heyawake (Хеявакé, «поділені кімнати»)** (`pencil-logic/heyawake`) — Квота чорних у кімнаті (+region-quota). [Джерело](<https://en.wikipedia.org/wiki/Heyawake>)
2. **Dosun-Fuwari (ドッスンフワリ)** (`pencil-logic/dosun-fuwari`) — Кількість сутностей виду в області = N (повтор зі Star Battle / Tentai Show). [Джерело](<https://www.nikoli.co.jp/en/puzzles/dosun_fuwari/>)
3. **Star Battle (Зоряна битва, Two Not Touch)** (`pencil-logic/star-battle`) — Рівно N обʼєктів у кожній зоні. [Джерело](<https://www.gmpuzzles.com/blog/star-battle-rules-and-info/>)
4. **Kuroclone (クロクローン)** (`pencil-logic/kuroclone`) — Перемога: у кожній області рівно два конгруентні блоки, чорні не сусідять через межі, кожна стрілка вказує на блок свого розміру, клітинки з числами білі. [Джерело](<https://www.janko.at/Raetsel/Kuroclone/index.htm>)
5. **One Room One Door (ワンルームワンドア)** · **Для першого прототипу** (`pencil-logic/one-room-one-door`) — Кімната — рівно N чорних; білі в ній — одна область або нуль білих. [Джерело](<https://www.janko.at/Raetsel/Wanrumuwandoa/index.htm>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`one-clue-per-region` — Кожна ділянка містить рівно одну підказку.

## Непевне
—

## Чернетка картки
```yaml
- region-quota: "☘️ Рівно N обʼєктів у кожній зоні ✍️ — Рівно N обʼєктів у кожній зоні."
```
