---
id: league-boss-promotion
written: template
kind: new
name_ua: "Ліги з босом-ботом"
zone: interface/results
games: 8
coin: bronze
coin_seen: {"bronze": 1}
---
# Ліги з босом-ботом

## Суть
Ліги з босом-ботом. Один описаний варіант — «з bot-arenas (підтвердження)». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| За якою умовою відкривається наступний рівень | з bot-arenas (підтвердження) · Bot-upload, leaderboard-online, league-promotion (бос ліги; розмір мап росте з лігою) · Bot-upload, leaderboard-online, league-promotion — ліги відкривають правила поступово | `program-robots/codingame-great-escape` · `program-robots/codingame-exotec` · `program-robots/codingame-olymbits` |

Для чернетки можна взяти вісь «за якою умовою відкривається наступний рівень».

## Приклади
1. **CodinGame: The Great Escape** (`program-robots/codingame-great-escape`) — Arena-ide (рамка — bot-arenas): умова, редактор, вибір мови, консоль, Play testing / Submit. [Джерело](<https://www.codingame.com/multiplayer/bot-programming/great-escape>)
2. **CodinGame: Exotec (Winter Challenge 2026)** (`program-robots/codingame-exotec`) — Bot-upload, leaderboard-online, league-promotion (бос ліги; розмір мап росте з лігою). [Джерело](<https://github.com/CodinGame/WinterChallenge2026-Exotec>)
3. **CodinGame Summer Challenge 2024: Olymbits** (`program-robots/codingame-olymbits`) — Bot-upload, leaderboard-online, league-promotion — ліги відкривають правила поступово. [Джерело](<https://github.com/CodinGame/SummerChallenge2024Olymbits>)
4. **CodinGame: Cellularena (Winter Challenge 2024)** (`program-robots/codingame-cellularena`) — Bot-upload, leaderboard-online, league-promotion: у нижчих лігах Submit грає лише з босом — перемога best-of-five відкриває наступну лігу і нові органи. [Джерело](<https://github.com/CodinGame/WinterChallenge2024-Cellularena>)
5. **CodinGame: Hypersonic** · **Для першого прототипу** (`program-robots/codingame-hypersonic`) — Bot-upload, leaderboard-online, league-promotion (обійти боса). [Джерело](<https://www.codingame.com/multiplayer/bot-programming/hypersonic>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`boss-fight` — Дай окремому супернику власне правило вибору атаки.

## Непевне
—

## Чернетка картки
```yaml
- league-boss-promotion: "🥉 Ліги з босом-ботом ✍️ — Ліги з босом-ботом."
```
