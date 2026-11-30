---
id: recipe-combine
written: template
kind: new
name_ua: "Рецепт суміжністю"
zone: entities/interact
games: 6
coin: tin
coin_seen: {"tin": 2}
---
# Рецепт суміжністю

## Суть
Рецепт суміжністю. Один описаний варіант — «Скласти страву з частин». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які складники потрібні для результату | Рецепт суміжністю · Shop-window: будівлі (Tier I гарантовано оновлюються), предмети, рецепти, кубики · Колода як мета-прогрес забігу: купівля, видалення, злиття копій, приховані рецепти | `build-sim/backpack-battles` · `board-digital/feed-the-scorchpot` · `hidden-deduction/necrosweeper` |

Для чернетки можна взяти вісь «які складники потрібні для результату».

## Приклади
1. **Backpack Battles** (`build-sim/backpack-battles`) — Рецепти суміжністю після бою (злиття A + B → C). [Джерело](<https://store.steampowered.com/app/2427700>)
2. **Feed the Scorchpot** (`board-digital/feed-the-scorchpot`) — Shop-window: будівлі (Tier I гарантовано оновлюються), предмети, рецепти, кубики; рерол рецептів; продаж. [Джерело](<https://store.steampowered.com/app/3966510/Feed_the_Scorchpot/>)
3. **Necrosweeper** (`hidden-deduction/necrosweeper`) — Колода як мета-прогрес забігу: купівля, видалення, злиття копій, приховані рецепти; Legendary-предмети з окремим правилом появи. [Джерело](<https://studio-ahn.itch.io/necrosweeper>)
4. **PlateUp!** (`build-sim/plateup`) — Частини стають стравою за рецептом. [Джерело](<https://store.steampowered.com/app/1599600>)
5. **Automachef** · **Для першого прототипу** (`build-sim/automachef`) — Панель машини: рецепт асемблера, режим швидкості, навчений предмет smart-руки, швидкість конвеєра. [Джерело](<https://store.steampowered.com/app/984800/Automachef/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`item-combine` — Два предмети → один.

## Непевне
—

## Чернетка картки
```yaml
- recipe-combine: "🌳 Рецепт суміжністю ✍️ — Рецепт суміжністю."
```
