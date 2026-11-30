---
id: carry-object
written: template
kind: new
name_ua: "Нести один предмет"
zone: entities/interact
games: 12
coin: tin
coin_seen: {"tin": 2, "bronze": 1}
---
# Нести один предмет

## Суть
Нести один предмет. Один описаний варіант — «обʼєкт їде з гравцем, що на ньому стоїть». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що може нести гравець і де залишити | обʼєкт їде з гравцем, що на ньому стоїть · Аліса несе кролика/капелюх на голові · Підняти сусіда й кинути | `thinky/strata-gems-2` · `grid-platformer/rabi-laby` · `roguelike/zhp-unlosing-ranger` |

Для чернетки можна взяти вісь «що може нести гравець і де залишити».

## Приклади
1. **Strata-Gems 2** (`thinky/strata-gems-2`) — Обʼєкт їде з гравцем, що на ньому стоїть. [Джерело](<https://ilsilvano.itch.io/strata-gems-2>)
2. **Rabi Laby (Rabi×Rabi)** (`grid-platformer/rabi-laby`) — Аліса несе кролика/капелюх на голові. [Джерело](<https://ja.wikipedia.org/wiki/%E3%83%A9%E3%83%93%C3%97%E3%83%A9%E3%83%93>)
3. **Z.H.P. Unlosing Ranger VS Darkdeath Evilman** (`roguelike/zhp-unlosing-ranger`) — Кнопки PSP / геймпад: крок по сітці, удар, підняти/кинути, меню предметів і технік; техніки «співаються» заздалегідь, щоб застосувати в потрібний момент. [Джерело](<https://en.wikipedia.org/wiki/Z.H.P._Unlosing_Ranger_VS_Darkdeath_Evilman>)
4. **Dungeon Twister** (`tactics/dungeon-twister`) — Герой несе один предмет або одного пораненого союзника. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_Twister>)
5. **Bagman (Le Bagnard)** · **Для першого прототипу** (`grid-platformer/bagman`) — «Нести предмет» зі штрафом швидкості й здачею в ціль. [Джерело](<https://en.wikipedia.org/wiki/Bagman_(video_game)>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2 · 🥉 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «що може нести гравець і де залишити».

## Сусіди
`carry-one-block` — Нести один блок над головою і класти перед собою.

## Непевне
—

## Чернетка картки
```yaml
- carry-object: "🌳 Нести один предмет ✍️ — Нести один предмет."
```
