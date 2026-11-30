---
id: extra-life-threshold
written: template
kind: catalog
name_ua: "Життя за пороги очок"
zone: game-logic/score
games: 52
coin: wood
coin_seen: {"wood": 5}
---
# Життя за пороги очок

## Суть
Кожні N очок гравець отримує додаткове життя, і лічильник життів помітно зростає (Pac-Man, Frogger); слот — поріг.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Умова або наслідок правила | Додаткове життя за очки · 100 монет · Життя за пороги очок | `maze-arcade/pac-man` · `grid-platformer/captain-toad-treasure-tracker` · `connect-rotate/zenji` |

У картці вже є `every` (Кожні N очок).

## Приклади
1. **Pac-Man (Пекмен) і Ms. Pac-Man** (`maze-arcade/pac-man`) — Додаткове життя за очки. [Джерело](<https://pacman.holenet.info/>)
2. **Captain Toad: Treasure Tracker** (`grid-platformer/captain-toad-treasure-tracker`) — Монета / стос монет — 100 монет = +1 життя. [Джерело](<https://en.wikipedia.org/wiki/Captain_Toad:_Treasure_Tracker>)
3. **Zenji** (`connect-rotate/zenji`) — Життя за пороги очок (10k, 30k, 50k…). [Джерело](<https://en.wikipedia.org/wiki/Zenji_(video_game)>)
4. **Chew Man Fu (Be Ball)** (`push-slide/chew-man-fu`) — Діамант — 30 → тренувальна бонус-гра з життями; часом 5 → 1UP. [Джерело](<https://en.wikipedia.org/wiki/Chew_Man_Fu>)
5. **BurgerTime** · **Для першого прототипу** (`grid-platformer/burgertime`) — Пороги додаткових життів — різні в різних портах. [Джерело](<https://en.wikipedia.org/wiki/BurgerTime>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 5. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`multi-round-match` — Матч з раундів до N очок.

## Непевне
—
