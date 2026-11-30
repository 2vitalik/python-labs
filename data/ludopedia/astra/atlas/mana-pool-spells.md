---
id: mana-pool-spells
written: template
kind: new
name_ua: "Кольори → мана → закляття"
zone: entities/state
games: 13
coin: tin
coin_seen: {"tin": 1}
---
# Кольори → мана → закляття

## Суть
Кольори → мана → закляття. Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який ресурс витрачається й відновлюється | Кольори → мана → закляття · Сувій зникає, вивчене закляття — counter(mana, −cost) · Цикл карти: раз за хід → +1 max мана, +1 гем кольору, карта у випадкове місце колоди, кожна | `falling-match/puzzle-quest` · `tactics/kings-bounty-the-legend` · `tower-lanes/mythgard` |

Для чернетки можна взяти вісь «який ресурс витрачається й відновлюється».

## Приклади
1. **Puzzle Quest: Challenge of the Warlords** (`falling-match/puzzle-quest`) — Камінь мани ×4 кольори — збіг → мана кольору тому, хто склав. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_Quest:_Challenge_of_the_Warlords>)
2. **King's Bounty: The Legend (King's Bounty. Легенда о рыцаре)** (`tactics/kings-bounty-the-legend`) — Сувій зникає, вивчене закляття — counter(mana, −cost). [Джерело](<https://en.wikipedia.org/wiki/King%27s_Bounty:_The_Legend>)
3. **Mythgard** (`tower-lanes/mythgard`) — Цикл карти: раз за хід → +1 max мана, +1 гем кольору, карта у випадкове місце колоди, кожна — раз за гру. [Джерело](<https://www.mythgardhub.com/new-player-guide>)
4. **Teztlotzl** (`dig-gravity/teztlotzl`) — Рука з 4 карт, колода, мана. [Джерело](<https://petri-dish-games.itch.io/teztlotzl>)
5. **Zero Orders Tactics** · **Для першого прототипу** (`tactics/zero-orders-tactics`) — Мана — накопичується з часом; кілька заклять за хід — лише з запасом. [Джерело](<https://store.steampowered.com/app/1877650/Zero_Orders_Tactics/>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`unit-xp-skills` — Сутність отримує досвід за дії — перемоги, зібране, пройдене — і на порогах досвіду переходить на новий рівень з новим умінням, а не лише з більшими числами.

## Непевне
—

## Чернетка картки
```yaml
- mana-pool-spells: "🌳 Кольори → мана → закляття ✍️ — Кольори → мана → закляття."
```
