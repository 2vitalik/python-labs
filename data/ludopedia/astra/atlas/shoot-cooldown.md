---
id: shoot-cooldown
written: template
kind: catalog
name_ua: "Cooldown"
zone: entities/combat
games: 31
coin: tin
coin_seen: {}
---
# Cooldown

## Суть
Cooldown. Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Об’єкт і його поведінка | витрата/перезаряд набоїв · частота атаки · перезарядка | `dig-gravity/downwell` · `tower-lanes/the-battle-cats` · `roguelike/gearhead` |

У картці вже є `cooldown` (Cooldown).

## Приклади
1. **Downwell** (`dig-gravity/downwell`) — Перезаряд набоїв при приземленні + постріл сповільнює падіння: одна кнопка, два режими за станом supported. [Джерело](<https://en.wikipedia.org/wiki/Downwell_(video_game)>)
2. **The Battle Cats** (`tower-lanes/the-battle-cats`) — Real-time: тіки кадрів; атаки мають foreswing/backswing і частоту; knockback триває кадри. [Джерело](<https://en.wikipedia.org/wiki/The_Battle_Cats>)
3. **GearHead (GearHead: Arena)** (`roguelike/gearhead`) — Перезарядка. [Джерело](<https://www.roguebasin.com/index.php/GearHead>)
4. **Mindustry — клітинна логістика й оборона** (`build-sim/mindustry`) — Турелі. [Джерело](<https://mindustrygame.github.io/wiki/>)
5. **Fieldrunners** · **Для першого прототипу** (`tower-lanes/fieldrunners`) — Вежа: радіус, вибір цілі (перший / найближчий / найслабший), cooldown. [Джерело](<https://en.wikipedia.org/wiki/Fieldrunners>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`shoot-modes` — Сімʼя: черга / дріб.

## Непевне
Каталог позначає цю картку як архівну.
