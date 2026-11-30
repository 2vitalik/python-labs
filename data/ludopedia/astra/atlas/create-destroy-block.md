---
id: create-destroy-block
written: template
kind: new
name_ua: "Створити/прибрати блок перед собою"
zone: entities/interact
games: 5
coin: tin
coin_seen: {"tin": 3}
---
# Створити/прибрати блок перед собою

## Суть
Створити/прибрати блок перед собою. Один описаний варіант — «магічний камінь (як Solomon's Key)». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан має клітина після взаємодії | Створити/прибрати блок перед собою · магічний камінь (як Solomon's Key) · з лімітом) | `grid-platformer/solomons-key` · `grid-platformer/spherical` · `grid-platformer/troddlers` |

Для чернетки можна взяти вісь «який стан має клітина після взаємодії».

## Приклади
1. **Solomon's Key** (`grid-platformer/solomons-key`) — Головна дія — заклинання: створити помаранчевий блок у порожній клітині перед собою (або навскіс униз) чи прибрати вже наявний. [Джерело](<https://en.wikipedia.org/wiki/Solomon%27s_Key>)
2. **Spherical** (`grid-platformer/spherical`) — Магічний камінь (як Solomon's Key). [Джерело](<https://en.wikipedia.org/wiki/Spherical_(video_game)>)
3. **Troddlers** (`grid-platformer/troddlers`) — Ставити/стерти блок із запасом-тубусом 15 (повтор +create-destroy-block з лімітом). [Джерело](<https://en.wikipedia.org/wiki/Troddlers>)
4. **Kickle Cubicle (迷宮島)** (`grid-platformer/kickle-cubicle`) — Створити/прибрати блок перед собою. [Джерело](<https://en.wikipedia.org/wiki/Kickle_Cubicle>)
5. **Fire 'n Ice** · **Для першого прототипу** (`grid-platformer/fire-n-ice`) — Єдина магія — створити або прибрати крижаний блок у клітині навскіс униз ліворуч чи праворуч. [Джерело](<https://en.wikipedia.org/wiki/Solomon%27s_Key_2>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`carry-one-block` — Нести один блок над головою і класти перед собою.

## Непевне
—

## Чернетка картки
```yaml
- create-destroy-block: "🌳 Створити/прибрати блок перед собою ✍️ — Створити/прибрати блок перед собою."
```
