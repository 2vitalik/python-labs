---
id: sleeping-enemy
written: template
kind: new
name_ua: "Сплячий ворог прокидається поруч"
zone: entities/state
games: 8
coin: tin
coin_seen: {"tin": 1}
---
# Сплячий ворог прокидається поруч

## Суть
Сплячий ворог прокидається поруч. Один описаний варіант — «гриб присипляє, сплячий усе одно вбиває». Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Хто реагує на присутність або дію іншої сутності | гриб присипляє, сплячий усе одно вбиває · Сплячий ворог прокидається поруч · сфери діють лише після удару | `dig-gravity/flappy` · `maze-arcade/pac-man-championship-edition` · `roguelike/dragon-crystal` |

Для чернетки можна взяти вісь «хто реагує на присутність або дію іншої сутності».

## Приклади
1. **Flappy (フラッピー)** (`dig-gravity/flappy`) — Гриб присипляє, сплячий усе одно вбиває. [Джерело](<https://ja.wikipedia.org/wiki/フラッピー>)
2. **Pac-Man Championship Edition / DX (Пекмен: чемпіонське видання)** (`maze-arcade/pac-man-championship-edition`) — Сплячий привид (DX) — нерухомий, доки Пекмен не проїде поруч; тоді прокидається й іде слідом. [Джерело](<https://en.wikipedia.org/wiki/Pac-Man_Championship_Edition>)
3. **Dragon Crystal (ドラゴンクリスタル ツラニの迷宮)** (`roguelike/dragon-crystal`) — Темп монстрів: 2 ходи за тік / раз на 2 тіки / нерухомі / діють лише після удару / мімік (speed-per-type). [Джерело](<https://shrines.rpgclassics.com/sms/dragoncrystal/manual.shtml>)
4. **Pâquerette Down the Bunburrows** (`push-slide/paquerette-down-the-bunburrows`) — Кролик засинає від зациклення. [Джерело](<https://store.steampowered.com/app/1628610/>)
5. **Wizard's Way Out** · **Для першого прототипу** (`push-slide/wizards-way-out`) — Варта прокидається («They Have Awoken…»). · Рахунок: нема; з 2024 — позначки «пройдено / опановано». [Джерело](<https://kikimora.itch.io/wizards-way-out-free>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`wake-on-event` — Сплячий ворог прокидається.

## Непевне
—

## Чернетка картки
```yaml
- sleeping-enemy: "🌳 Сплячий ворог прокидається поруч ✍️ — Сплячий ворог прокидається поруч."
```
