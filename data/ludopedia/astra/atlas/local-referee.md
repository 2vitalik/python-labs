---
id: local-referee
written: template
kind: new
name_ua: "Суддя-рушій з запуском ботів"
zone: code/architecture
games: 16
coin: gold
coin_seen: {"gold": 1}
---
# Суддя-рушій з запуском ботів

## Суть
Суддя-рушій з запуском ботів. Один описаний варіант — «з bot-arenas, тут підтвердження». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що запускає наступний крок гри | з bot-arenas, тут підтвердження · Квадратна сітка на весь екран (за скриншотами): земля, камені, самоцвіти, сірі стіни · з bot-arenas | `program-robots/codingame-hypersonic` · `dig-gravity/quarries-of-scred-2` · `program-robots/codingame-olymbits` |

Для чернетки можна взяти вісь «що запускає наступний крок гри».

## Приклади
1. **CodinGame: Hypersonic** (`program-robots/codingame-hypersonic`) — Загальна рамка арен (протокол, ліги, реплеї) — у bot-arenas; тут — правила поля й тіку. [Джерело](<https://www.codingame.com/multiplayer/bot-programming/hypersonic>)
2. **Quarries of Scred 2** (`dig-gravity/quarries-of-scred-2`) — Квадратна сітка на весь екран (за скриншотами): земля, камені, самоцвіти, сірі стіни; усі гравці на одному полі без розділення екрана. [Джерело](<https://darkestkale.itch.io/quarries-of-scred-2>)
3. **CodinGame Summer Challenge 2024: Olymbits** (`program-robots/codingame-olymbits`) — Local-referee: відкритий Java-код судді (CodinGame SDK), конфіг на рівно 3 гравців. [Джерело](<https://github.com/CodinGame/SummerChallenge2024Olymbits>)
4. **Lux AI Challenge** (`program-robots/lux-ai`) — Local-referee: відкритий рушій, стартові набори 7 мов, replay у JSON. [Джерело](<https://github.com/Lux-AI-Challenge/Lux-Design-S1>)
5. **CodinGame: Keep Off the Grass (Fall Challenge 2022)** · **Для першого прототипу** (`program-robots/codingame-keep-off-the-grass`) — Local-referee: відкритий рушій на GitHub (Java), starterAIs/ спільноти. [Джерело](<https://github.com/CodinGame/FallChallenge2022-KeepOffTheGrass>)

## Ціна
Запропонована ціна — 🥇. У файлах ігор — 🥇 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`auto-pathfind-command` — Команда — ціль-клітина, шлях будує рушій.

## Непевне
—

## Чернетка картки
```yaml
- local-referee: "🥇 Суддя-рушій з запуском ботів ✍️ — Суддя-рушій з запуском ботів."
```
