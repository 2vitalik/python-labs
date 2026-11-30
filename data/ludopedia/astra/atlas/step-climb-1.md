---
id: step-climb-1
written: template
kind: new
name_ua: "Підйом на перешкоду висотою 1"
zone: entities/move
games: 10
coin: wood
coin_seen: {"wood": 2}
---
# Підйом на перешкоду висотою 1

## Суть
Підйом на перешкоду висотою 1. Один описаний варіант — «є з Block Dude, Fire 'n Ice». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що задає довжину переміщення | Підйом на перешкоду висотою 1 · лазіння на 1 · Підйом на уступ в 1 блок замість стрибка: «будуй сходи з блоків» | `grid-platformer/block-dude` · `thinky/two-worlds` · `dig-gravity/full-bore` |

Для чернетки можна взяти вісь «що задає довжину переміщення».

## Приклади
1. **Block Dude** (`grid-platformer/block-dude`) — Порт Playdate/PC: підйом автоматичний при русі в перешкоду висотою 1; X / A — взяти або покласти. [Джерело](<https://joyrider3774.itch.io/blockdude-playdate>)
2. **Two Worlds** (`thinky/two-worlds`) — Лазіння на 1. [Джерело](<https://nebu-soku.itch.io/two-worlds>)
3. **Full Bore** (`dig-gravity/full-bore`) — Підйом на уступ в 1 блок замість стрибка: «будуй сходи з блоків». [Джерело](<https://games.jayisgames.com/review/full-bore.php>)
4. **Ahoist Cratey** (`grid-platformer/ahoist-cratey`) — Піднятися на перешкоду висотою 1 (є з Block Dude, Bonfire Peaks). [Джерело](<https://thinkycollective.itch.io/ahoist-cratey>)
5. **AmaZoo** · **Для першого прототипу** (`grid-platformer/amazoo`) — Вилізти на сходинку висотою 1 (як у Block Dude), тут ще й із вантажем. [Джерело](<https://store.steampowered.com/app/3066360/AmaZoo/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`ladder-climb` — Вгору й униз можна рухатись лише по драбині, а по перекладині — переходити руками над порожнечею, не падаючи (Lode Runner).

## Непевне
—

## Чернетка картки
```yaml
- step-climb-1: "☘️ Підйом на перешкоду висотою 1 ✍️ — Підйом на перешкоду висотою 1."
```
